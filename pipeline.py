"""
Bengaluru IT Jobs ETL + ML + PyTorch pipeline.

Locally: scrapes jobs, writes Data/*.csv, and optionally pushes to MySQL (.env).
GitHub Actions: same CSV refresh; MySQL is skipped when MYSQL_PASSWORD is absent.
"""

from __future__ import annotations

import os
import re
import time
from pathlib import Path
from urllib.parse import quote_plus

import numpy as np
import pandas as pd
import torch
import torch.nn.functional as F
from dotenv import load_dotenv
from jobspy import scrape_jobs
from sentence_transformers import SentenceTransformer
from sklearn.cluster import KMeans
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics import classification_report, mean_absolute_error, r2_score, roc_auc_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder
from sqlalchemy import create_engine, text

ROOT = Path(__file__).resolve().parent
DATA_DIR = ROOT / "Data"
DATA_DIR.mkdir(exist_ok=True)

IT_ROLES = [
    "Software Engineer",
    "Full Stack Developer",
    "Data Engineer",
    "Data scientist",
    "Data Analyst",
    "DevOps Engineer",
    "Cloud Engineer",
    "QA Automation Engineer",
    "Cybersecurity Analyst",
    "Project Manager",
    "project Management",
]

QUERY_MAP = {
    "project Management": "Project Manager",
    "Data scientist": "Data Scientist",
}

SKILL_PATTERNS = {
    "Python": r"\bpython\b",
    "SQL": r"\bsql\b",
    "Java": r"\bjava\b(?!script)",
    "JavaScript": r"\b(?:javascript|js)\b",
    "TypeScript": r"\btypescript\b",
    "React": r"\breact(?:\.js)?\b",
    "Node.js": r"\bnode(?:\.js)?\b",
    "AWS": r"\b(?:aws|amazon web services)\b",
    "Azure": r"\bazure\b",
    "GCP": r"\b(?:gcp|google cloud)\b",
    "Docker": r"\bdocker\b",
    "Kubernetes": r"\b(?:kubernetes|k8s)\b",
    "Terraform": r"\bterraform\b",
    "CI/CD": r"\b(?:ci/cd|jenkins|github actions|gitlab ci)\b",
    "Spark": r"\b(?:spark|pyspark)\b",
    "Kafka": r"\bkafka\b",
    "Airflow": r"\bairflow\b",
    "Snowflake": r"\bsnowflake\b",
    "Databricks": r"\bdatabricks\b",
    "Power BI": r"\bpower\s?bi\b",
    "Tableau": r"\btableau\b",
    "Machine Learning": r"\b(?:machine learning|ml)\b",
    "Deep Learning": r"\b(?:deep learning|pytorch|tensorflow)\b",
    "NLP/LLM": r"\b(?:nlp|llm|generative ai|genai|langchain)\b",
    "Pandas": r"\bpandas\b",
    "Scikit-learn": r"\b(?:scikit-learn|sklearn)\b",
    "Git": r"\bgit\b",
    "Linux": r"\blinux\b",
    "Selenium": r"\bselenium\b",
    "Playwright": r"\bplaywright\b",
    "REST API": r"\b(?:rest|restful|api)\b",
    "Microservices": r"\bmicroservices\b",
    "Agile/Scrum": r"\b(?:agile|scrum|jira)\b",
    "Cybersecurity": r"\b(?:siem|soc|owasp|penetration testing|cybersecurity)\b",
}


def normalize_to_lpa(row: pd.Series) -> float:
    if pd.isna(row["min_amount"]) or row.get("currency") != "INR":
        return np.nan
    mid = np.nanmean([row["min_amount"], row["max_amount"]])
    interval = str(row.get("interval", "")).lower()
    if interval == "monthly":
        annual = mid * 12
    elif interval == "hourly":
        annual = mid * 2080
    else:
        annual = mid
    return round(annual / 100000, 2)


def extract_seniority(title: object) -> str:
    t = str(title).lower()
    if re.search(r"\b(intern|fresher|trainee|graduate|junior|jr\.?|entry)\b", t):
        return "Junior"
    if re.search(r"\b(principal|staff|architect|director|vp|head)\b", t):
        return "Staff/Architect"
    if re.search(r"\b(manager|lead|tech lead|team lead)\b", t):
        return "Lead/Manager"
    if re.search(r"\b(senior|sr\.?|iii|3|iv|4)\b", t):
        return "Senior"
    return "Mid-Level"


def extract_work_mode(text: str) -> str:
    if re.search(r"\b(remote|work from home|wfh)\b", text):
        return "Remote"
    if re.search(r"\b(hybrid)\b", text):
        return "Hybrid"
    return "On-site"


def scrape_jobs_frame() -> pd.DataFrame:
    # GitHub Actions IPs are often blocked by LinkedIn/Glassdoor (403/429).
    if os.getenv("GITHUB_ACTIONS"):
        sites = ["naukri", "indeed"]
    else:
        sites = ["naukri", "indeed", "linkedin", "glassdoor"]

    all_jobs = []
    for role in IT_ROLES:
        print(f"Scraping: {role} in Bengaluru...")
        try:
            jobs = scrape_jobs(
                site_name=sites,
                search_term=role,
                location="Bengaluru, Karnataka",
                results_wanted=50,
                hours_old=72,
                country_indeed="India",
                fetch_description=True,
            )
            jobs["search_query"] = role
            all_jobs.append(jobs)
        except Exception as e:
            print(f"Error scraping {role}: {e}")
        time.sleep(5)

    if not all_jobs:
        raise RuntimeError("No jobs scraped from any role/site.")

    df = pd.concat(all_jobs, ignore_index=True)
    if "job_url" in df.columns:
        df = df.drop_duplicates(subset=["job_url"])
    raw_path = ROOT / "bengaluru_it_jobs_raw.csv"
    df.to_csv(raw_path, index=False)
    print(f"Saved {len(df)} unique IT jobs to {raw_path.name}")
    return df


def clean_jobs(df: pd.DataFrame) -> pd.DataFrame:
    print(f"1. DATASET SHAPE: Rows={df.shape[0]} | Columns={df.shape[1]}")
    if "site" in df.columns:
        print("2. JOBS BY PLATFORM")
        print(df["site"].value_counts(dropna=False))
    if "search_query" in df.columns:
        print(df["search_query"].value_counts())

    df = df.copy()
    if "search_query" in df.columns:
        df["search_query"] = df["search_query"].replace(QUERY_MAP)

    if "description" not in df.columns:
        raise RuntimeError("Scraped data has no description column.")

    df = df.dropna(subset=["description"]).copy()
    df["text_combined"] = (
        df["title"].fillna("") + " " + df["description"].fillna("")
    ).str.lower()

    df["salary_lpa"] = df.apply(normalize_to_lpa, axis=1)
    valid_sal = df["salary_lpa"].dropna()
    if len(valid_sal) >= 4:
        q1, q3 = np.percentile(valid_sal, [25, 75])
        iqr = q3 - q1
        lower_bound = max(2.0, q1 - 1.5 * iqr)
        upper_bound = q3 + 1.5 * iqr
        df["salary_lpa_clean"] = df["salary_lpa"].where(
            (df["salary_lpa"] >= lower_bound) & (df["salary_lpa"] <= upper_bound)
        )
    else:
        df["salary_lpa_clean"] = df["salary_lpa"]

    df["seniority"] = df["title"].apply(extract_seniority)
    df["work_mode"] = df["text_combined"].apply(extract_work_mode)

    for skill, pattern in SKILL_PATTERNS.items():
        df[f"skill_{skill}"] = df["text_combined"].str.contains(pattern, regex=True).astype(int)

    skill_cols = [f"skill_{s}" for s in SKILL_PATTERNS]
    df["skill_count"] = df[skill_cols].sum(axis=1)

    cleaned = df.drop(columns=["text_combined"])
    cleaned.to_csv(ROOT / "bengaluru_it_jobs_cleaned.csv", index=False)
    print(f"Cleaned rows saved: {len(cleaned)}")
    print(
        f"Valid clean salaries (LPA): {cleaned['salary_lpa_clean'].notna().sum()} | "
        f"Median: {cleaned['salary_lpa_clean'].median():.1f} LPA"
        if cleaned["salary_lpa_clean"].notna().any()
        else "No valid salaries after cleaning."
    )
    return cleaned


def add_role_clusters(df: pd.DataFrame) -> pd.DataFrame:
    n = len(df)
    if n == 0:
        raise RuntimeError("No rows available for clustering.")

    min_df = 1 if n < 10 else min(5, max(1, n // 20))
    tfidf = TfidfVectorizer(
        max_features=1000,
        stop_words="english",
        ngram_range=(1, 2),
        min_df=min_df,
    )
    X_text = tfidf.fit_transform(df["description"].fillna(""))
    k = min(6, max(2, n // 10)) if n < 30 else 6
    kmeans = KMeans(n_clusters=k, random_state=42, n_init=10)
    df = df.copy()
    df["role_cluster"] = kmeans.fit_predict(X_text)

    print("DISCOVERED ROLE CLUSTERS")
    terms = tfidf.get_feature_names_out()
    order_centroids = kmeans.cluster_centers_.argsort()[:, ::-1]
    for i in range(k):
        top_words = [terms[ind] for ind in order_centroids[i, :8]]
        count = (df["role_cluster"] == i).sum()
        print(f"Cluster {i} ({count} jobs): {', '.join(top_words)}")
    return df


def train_salary_models(df: pd.DataFrame) -> pd.DataFrame:
    skill_cols = [c for c in df.columns if c.startswith("skill_") and c != "skill_count"]
    if "skill_count" not in df.columns:
        df = df.copy()
        df["skill_count"] = df[skill_cols].sum(axis=1)

    target_col = "salary_lpa_clean" if "salary_lpa_clean" in df.columns else "salary_lpa"
    sal_df = df.dropna(subset=[target_col]).copy()
    if len(sal_df) < 10:
        print("Not enough salary rows for ML; filling predicted_salary_lpa with median/NaN.")
        df = df.copy()
        df["predicted_salary_lpa"] = (
            round(sal_df[target_col].median(), 2) if len(sal_df) else np.nan
        )
        df.to_csv(ROOT / "bengaluru_it_jobs_ml.csv", index=False)
        return df

    cat_cols = ["seniority", "work_mode", "role_cluster"]
    num_cols = ["skill_count"] + skill_cols
    X = sal_df[cat_cols + num_cols]
    y = sal_df[target_col]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )
    preprocessor = ColumnTransformer(
        transformers=[
            ("cat", OneHotEncoder(handle_unknown="ignore"), cat_cols),
            ("num", "passthrough", num_cols),
        ]
    )
    model = Pipeline(
        steps=[
            ("preprocessor", preprocessor),
            (
                "regressor",
                RandomForestRegressor(
                    n_estimators=200, max_depth=10, random_state=42
                ),
            ),
        ]
    )
    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)
    print(f"Test MAE: {mean_absolute_error(y_test, y_pred):.2f} LPA")
    print(f"Test R²:  {r2_score(y_test, y_pred):.3f}")

    ohe_names = list(
        model.named_steps["preprocessor"]
        .named_transformers_["cat"]
        .get_feature_names_out(cat_cols)
    )
    feature_names = ohe_names + num_cols
    importances = model.named_steps["regressor"].feature_importances_
    feat_imp = pd.Series(importances, index=feature_names).sort_values(ascending=False)
    print("=== TOP 10 SALARY DRIVERS ===")
    print(feat_imp.head(10).round(4))

    df = df.copy()
    df["predicted_salary_lpa"] = np.round(model.predict(df[cat_cols + num_cols]), 2)
    df.to_csv(ROOT / "bengaluru_it_jobs_ml.csv", index=False)
    print("Saved bengaluru_it_jobs_ml.csv successfully.")

    # Optional classification diagnostics
    median_sal = sal_df[target_col].median()
    y_cls = (sal_df[target_col] > median_sal).astype(int)
    if y_cls.nunique() > 1:
        X_train_c, X_test_c, y_train_c, y_test_c = train_test_split(
            X, y_cls, test_size=0.2, random_state=42, stratify=y_cls
        )
        clf = Pipeline(
            steps=[
                ("preprocessor", preprocessor),
                (
                    "classifier",
                    RandomForestClassifier(
                        n_estimators=200,
                        max_depth=6,
                        min_samples_leaf=5,
                        random_state=42,
                    ),
                ),
            ]
        )
        clf.fit(X_train_c, y_train_c)
        y_pred_c = clf.predict(X_test_c)
        y_prob_c = clf.predict_proba(X_test_c)[:, 1]
        print(f"Threshold: > {median_sal:.1f} LPA")
        print(f"Test ROC-AUC: {roc_auc_score(y_test_c, y_prob_c):.3f}")
        print(
            classification_report(
                y_test_c, y_pred_c, target_names=["Below Median", "Above Median"]
            )
        )
    return df


def build_career_pathways(df: pd.DataFrame) -> pd.DataFrame:
    # Embeddings are positional (0..n-1); reset so label indexes match tensor rows.
    df = df.reset_index(drop=True)

    device = "cuda" if torch.cuda.is_available() else "cpu"
    print(f"Running PyTorch on: {device}")

    texts = (
        df["title"].fillna("") + " | " + df["description"].fillna("").str[:1000]
    ).tolist()
    st_model = SentenceTransformer("all-MiniLM-L6-v2", device=device)
    embeddings = st_model.encode(
        texts,
        batch_size=64,
        show_progress_bar=True,
        convert_to_tensor=True,
    )
    print(f"Embeddings Tensor Shape: {embeddings.shape}")
    torch.save(embeddings.cpu(), ROOT / "job_embeddings.pt")

    roles = sorted(df["search_query"].dropna().unique())
    role_centroids = []
    for role in roles:
        idx = df.index[df["search_query"] == role].tolist()
        role_centroids.append(embeddings[idx].mean(dim=0))

    centroid_matrix = torch.stack(role_centroids)
    centroid_norm = F.normalize(centroid_matrix, p=2, dim=1)
    sim_matrix = torch.matmul(centroid_norm, centroid_norm.T).cpu().numpy()
    sim_df = pd.DataFrame(sim_matrix, index=roles, columns=roles).round(3)
    print("=== PYTORCH SEMANTIC ROLE SIMILARITY MATRIX ===")
    print(sim_df)

    skill_cols = [c for c in df.columns if c.startswith("skill_") and c != "skill_count"]
    sal_col = "salary_lpa_clean" if "salary_lpa_clean" in df.columns else "salary_lpa"
    pathways = []
    for current_role in roles:
        curr_df = df[df["search_query"] == current_role]
        curr_skills = curr_df[skill_cols].mean()
        curr_sal = curr_df[sal_col].median()
        for target_role in roles:
            if current_role == target_role:
                continue
            targ_df = df[df["search_query"] == target_role]
            targ_skills = targ_df[skill_cols].mean()
            targ_sal = targ_df[sal_col].median()
            skill_gap = (targ_skills - curr_skills).sort_values(ascending=False)
            top_gaps = [
                f"{s.replace('skill_', '')} (+{v * 100:.0f}%)"
                for s, v in skill_gap.head(5).items()
                if v > 0.05
            ]
            pathways.append(
                {
                    "current_role": current_role,
                    "target_role": target_role,
                    "semantic_similarity": sim_df.loc[current_role, target_role],
                    "current_median_lpa": round(curr_sal, 2) if pd.notna(curr_sal) else None,
                    "target_median_lpa": round(targ_sal, 2) if pd.notna(targ_sal) else None,
                    "top_gap_skills": ", ".join(top_gaps) if top_gaps else "Minimal skill gap",
                }
            )

    pathways_df = pd.DataFrame(pathways).sort_values(
        by=["current_role", "semantic_similarity"], ascending=[True, False]
    )
    pathways_df.to_csv(ROOT / "bengaluru_career_pathways.csv", index=False)
    print("Saved bengaluru_career_pathways.csv successfully.")
    return pathways_df


def build_star_schema(
    jobs_df: pd.DataFrame, pathways_df: pd.DataFrame
) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    dim_companies = (
        jobs_df[["company"]]
        .dropna()
        .drop_duplicates()
        .rename(columns={"company": "company_name"})
        .reset_index(drop=True)
    )
    dim_companies["company_id"] = dim_companies.index + 1
    dim_companies = dim_companies[["company_id", "company_name"]]

    skill_cols = [c for c in jobs_df.columns if c.startswith("skill_") and c != "skill_count"]
    dim_skills = pd.DataFrame(
        {
            "skill_id": range(1, len(skill_cols) + 1),
            "skill_name": [c.replace("skill_", "") for c in skill_cols],
        }
    )

    jobs_df = jobs_df.reset_index(drop=True).copy()
    jobs_df["posting_id"] = jobs_df.index + 1
    jobs_df = jobs_df.merge(
        dim_companies, left_on="company", right_on="company_name", how="left"
    )

    sal_col = "salary_lpa_clean" if "salary_lpa_clean" in jobs_df.columns else "salary_lpa"
    fact_job_postings = jobs_df[
        [
            "posting_id",
            "company_id",
            "site",
            "search_query",
            "title",
            "seniority",
            "work_mode",
            "role_cluster",
            "skill_count",
            sal_col,
            "predicted_salary_lpa",
            "date_posted",
            "job_url",
        ]
    ].rename(columns={sal_col: "actual_salary_lpa"})

    skill_name_to_id = dict(zip(dim_skills["skill_name"], dim_skills["skill_id"]))
    bridge_rows = []
    for _, row in jobs_df.iterrows():
        pid = row["posting_id"]
        for col in skill_cols:
            if row[col] == 1:
                bridge_rows.append(
                    {
                        "posting_id": pid,
                        "skill_id": skill_name_to_id[col.replace("skill_", "")],
                    }
                )
    bridge_job_skills = pd.DataFrame(bridge_rows)

    return dim_companies, dim_skills, fact_job_postings, bridge_job_skills, pathways_df


def export_data_csvs(
    dim_companies: pd.DataFrame,
    dim_skills: pd.DataFrame,
    fact_job_postings: pd.DataFrame,
    bridge_job_skills: pd.DataFrame,
    pathways_df: pd.DataFrame,
) -> None:
    dim_companies.to_csv(DATA_DIR / "dim_companies.csv", index=False)
    dim_skills.to_csv(DATA_DIR / "dim_skills.csv", index=False)
    fact_job_postings.to_csv(DATA_DIR / "fact_job_postings.csv", index=False)
    bridge_job_skills.to_csv(DATA_DIR / "bridge_job_skills.csv", index=False)
    pathways_df.to_csv(DATA_DIR / "agg_career_pathways.csv", index=False)
    print(f"Exported 5 CSVs to {DATA_DIR}/")


def push_mysql_if_configured(
    dim_companies: pd.DataFrame,
    dim_skills: pd.DataFrame,
    fact_job_postings: pd.DataFrame,
    bridge_job_skills: pd.DataFrame,
    pathways_df: pd.DataFrame,
) -> None:
    load_dotenv()
    db_pass = os.getenv("MYSQL_PASSWORD")
    if not db_pass:
        print("No local MYSQL_PASSWORD found; skipping MySQL push (CSV export only).")
        return

    db_user = os.getenv("MYSQL_USER", "root")
    db_host = os.getenv("MYSQL_HOST", "127.0.0.1")
    db_port = os.getenv("MYSQL_PORT", "3306")
    db_name = os.getenv("MYSQL_DB", "bengaluru_jobs_db")
    engine = create_engine(
        f"mysql+pymysql://{db_user}:{quote_plus(db_pass)}@{db_host}:{db_port}/{db_name}?charset=utf8mb4"
    )

    with engine.connect() as conn:
        print("Connected to MySQL:", conn.execute(text("SELECT DATABASE()")).fetchone()[0])

    dim_companies.to_sql("dim_companies", engine, if_exists="replace", index=False)
    dim_skills.to_sql("dim_skills", engine, if_exists="replace", index=False)
    fact_job_postings.to_sql("fact_job_postings", engine, if_exists="replace", index=False)
    bridge_job_skills.to_sql("bridge_job_skills", engine, if_exists="replace", index=False)
    pathways_df.to_sql("agg_career_pathways", engine, if_exists="replace", index=False)
    print("Pushed updated tables to local MySQL.")

    view_1 = """
    CREATE OR REPLACE VIEW vw_skill_intelligence AS
    SELECT
        s.skill_name,
        COUNT(b.posting_id) AS job_count,
        ROUND(AVG(f.actual_salary_lpa), 2) AS avg_actual_lpa,
        ROUND(AVG(f.predicted_salary_lpa), 2) AS avg_predicted_lpa
    FROM bridge_job_skills b
    JOIN dim_skills s ON b.skill_id = s.skill_id
    JOIN fact_job_postings f ON b.posting_id = f.posting_id
    GROUP BY s.skill_name
    ORDER BY job_count DESC;
    """
    view_2 = """
    CREATE OR REPLACE VIEW vw_role_seniority_summary AS
    SELECT
        search_query AS role,
        seniority,
        work_mode,
        COUNT(*) AS total_jobs,
        ROUND(AVG(skill_count), 1) AS avg_skills_required,
        ROUND(AVG(actual_salary_lpa), 2) AS avg_actual_lpa
    FROM fact_job_postings
    GROUP BY search_query, seniority, work_mode;
    """
    with engine.begin() as conn:
        conn.execute(text(view_1))
        conn.execute(text(view_2))
    print("MySQL Views created successfully!")


def main() -> None:
    print("=== 1/5 Scrape ===")
    raw_df = scrape_jobs_frame()

    print("=== 2/5 Clean & feature engineer ===")
    clean_df = clean_jobs(raw_df)

    print("=== 3/5 Cluster roles ===")
    clustered_df = add_role_clusters(clean_df)

    print("=== 4/5 Salary ML + career pathways ===")
    ml_df = train_salary_models(clustered_df)
    pathways_df = build_career_pathways(ml_df)

    print("=== 5/5 Star schema CSV export (+ optional MySQL) ===")
    (
        dim_companies,
        dim_skills,
        fact_job_postings,
        bridge_job_skills,
        pathways_out,
    ) = build_star_schema(ml_df, pathways_df)
    export_data_csvs(
        dim_companies,
        dim_skills,
        fact_job_postings,
        bridge_job_skills,
        pathways_out,
    )
    push_mysql_if_configured(
        dim_companies,
        dim_skills,
        fact_job_postings,
        bridge_job_skills,
        pathways_out,
    )
    print("Pipeline complete.")


if __name__ == "__main__":
    main()
