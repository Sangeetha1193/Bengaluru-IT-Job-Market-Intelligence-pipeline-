# Bengaluru IT Job Market Intelligence

An automated data pipeline and Power BI report that tracks IT hiring trends in Bengaluru. Every morning at 6:00 AM IST, a GitHub Actions workflow scrapes job postings from the past 72 hours, cleans and structures the listings, runs clustering and salary models, and updates the CSV tables feeding a 4-page Power BI dashboard.

## What the Data Shows 
* **Coverage:** 1,279 cleaned IT job postings collected across Naukri, Indeed, and Glassdoor, tracking 34 technical skills.
* **Compensation Baseline:** Median disclosed salary is **6.8 LPA** (across 535 postings listing actual pay), with total required skill count acting as the strongest predictor of higher pay.
* **Career Transition Example:** For a **Data Analyst**, **Data Scientist** shows a `0.858` semantic similarity score, with the largest skill gaps in Machine Learning (+72%), Python (+55%), and NLP/LLM (+52%).

## How the Pipeline Works

1. **Data Collection & Cleaning (`pipeline.py`)**
   * Uses `python-jobspy` to pull Bengaluru IT roles posted within the last 72 hours.
   * Deduplicates listings, standardizes seniority and work-mode labels, normalizes INR salaries into LPA, and extracts 34 technical skills via regex matching.

2. **Machine Learning & NLP Layer**
   * **Role Archetypes (TF-IDF + K-Means):** Groups unstructured job descriptions into 6 distinct market clusters (`role_cluster` 0–5).
   * **Salary Benchmarking (Random Forest):** Trained on postings with disclosed pay to estimate `predicted_salary_lpa` across the full dataset (6.49 LPA MAE).
   * **Career Pathways (PyTorch `all-MiniLM-L6-v2`):** Encodes role profiles into embeddings to measure cosine similarity between roles, paired with explicit skill-gap percentages so high text similarity does not hide steep technical gaps.

3. **Data Modeling & Storage (`sql/mysql_schema_and_views.sql`)**
   * Models the cleaned output as a 5-table Star Schema (`dim_companies`, `dim_skills`, `fact_job_postings`, `bridge_job_skills`, and `agg_career_pathways`) plus two analytical SQL views (`vw_skill_intelligence` and `vw_role_seniority_summary`).
   * Writes to local MySQL when `.env` credentials are present and exports the 5 tables to `data/*.csv` for cloud refreshes.

4. **CI/CD Automation & Reporting**
   * `.github/workflows/refresh_jobs.yml` runs the pipeline daily and commits updated CSVs back to `data/`.
   * `Dashboard/Bengaluru_IT_Job_Market_Intelligence.pbix` connects directly to the GitHub Raw CSV URLs so clicking **Refresh** in Power BI Desktop pulls the latest 3-day dataset without local database dependencies.

## Power BI Dashboard (4 Pages)

| Page | Focus | Key Visuals |
| :--- | :--- | :--- |
| **1. Market Overview** | Hiring volume and pay baseline | KPI cards (Total Jobs, Median Actual & Predicted LPA, Remote/Hybrid %), demand by role, work-mode split, Top 10 hiring companies |
| **2. Skill Demand** | Skill frequency vs. compensation | Top 15 demanded skills, 4-quadrant Demand vs. Median LPA scatter plot, Role-by-Skill heatmap matrix |
| **3. Salary & ML Clusters** | Model estimates and role archetypes | Salary disclosure rate, Actual vs. Predicted LPA by seniority, Skill Count vs. Pay trend, interactive K-Means cluster breakdown |
| **4. Career Pathways** | Role transitions and upskilling | Single-select current role slicer, semantic similarity ranking, expected salary jump, ranked skill-gap checklist |

### Dashboard Preview

**1. Market Overview**

![Market Overview](docs/screenshots/01_market_overview.png)

**2. Skill Demand**

![Skill Demand](docs/screenshots/02_skill_demand.png)

**3. Salary & ML Clusters**

![Salary & ML Clusters](docs/screenshots/03_salary_ml_clusters.png)

**4. Career Pathways**

![Career Pathways](docs/screenshots/04_career_pathways.png)



## Repository Structure

```text
├── .github/workflows/
│   └── refresh_jobs.yml              # Daily scheduled GitHub Actions workflow
├── Dashboard/
│   └── Bengaluru_IT_Job_Market_Intelligence.pbix
├── data/
│   ├── agg_career_pathways.csv
│   ├── bridge_job_skills.csv
│   ├── dim_companies.csv
│   ├── dim_skills.csv
│   └── fact_job_postings.csv
├── sql/
│   └── mysql_schema_and_views.sql    # MySQL Star Schema DDL and views
├── pipeline.py                       # End-to-end scrape, clean, ML, and export script
├── requirements.txt                  # Python dependencies (CPU PyTorch build)
└── README.md