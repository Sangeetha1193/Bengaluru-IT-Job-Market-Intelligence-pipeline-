-- MySQL dump 10.13  Distrib 8.0.46, for Win64 (x86_64)
--
-- Host: localhost    Database: bengaluru_jobs_db
-- ------------------------------------------------------
-- Server version	8.0.46

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!50503 SET NAMES utf8 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;

--
-- Table structure for table `agg_career_pathways`
--

DROP TABLE IF EXISTS `agg_career_pathways`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `agg_career_pathways` (
  `current_role` text,
  `target_role` text,
  `semantic_similarity` double DEFAULT NULL,
  `current_median_lpa` double DEFAULT NULL,
  `target_median_lpa` double DEFAULT NULL,
  `top_gap_skills` text
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `bridge_job_skills`
--

DROP TABLE IF EXISTS `bridge_job_skills`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `bridge_job_skills` (
  `posting_id` bigint DEFAULT NULL,
  `skill_id` bigint DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `dim_companies`
--

DROP TABLE IF EXISTS `dim_companies`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `dim_companies` (
  `company_id` bigint DEFAULT NULL,
  `company_name` text
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `dim_skills`
--

DROP TABLE IF EXISTS `dim_skills`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `dim_skills` (
  `skill_id` bigint DEFAULT NULL,
  `skill_name` text
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Table structure for table `fact_job_postings`
--

DROP TABLE IF EXISTS `fact_job_postings`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `fact_job_postings` (
  `posting_id` bigint DEFAULT NULL,
  `company_id` bigint DEFAULT NULL,
  `site` text,
  `search_query` text,
  `title` text,
  `seniority` text,
  `work_mode` text,
  `role_cluster` bigint DEFAULT NULL,
  `skill_count` bigint DEFAULT NULL,
  `actual_salary_lpa` double DEFAULT NULL,
  `predicted_salary_lpa` double DEFAULT NULL,
  `date_posted` text,
  `job_url` text
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Temporary view structure for view `vw_role_seniority_summary`
--

DROP TABLE IF EXISTS `vw_role_seniority_summary`;
/*!50001 DROP VIEW IF EXISTS `vw_role_seniority_summary`*/;
SET @saved_cs_client     = @@character_set_client;
/*!50503 SET character_set_client = utf8mb4 */;
/*!50001 CREATE VIEW `vw_role_seniority_summary` AS SELECT 
 1 AS `role`,
 1 AS `seniority`,
 1 AS `work_mode`,
 1 AS `total_jobs`,
 1 AS `avg_skills_required`,
 1 AS `avg_actual_lpa`*/;
SET character_set_client = @saved_cs_client;

--
-- Temporary view structure for view `vw_skill_intelligence`
--

DROP TABLE IF EXISTS `vw_skill_intelligence`;
/*!50001 DROP VIEW IF EXISTS `vw_skill_intelligence`*/;
SET @saved_cs_client     = @@character_set_client;
/*!50503 SET character_set_client = utf8mb4 */;
/*!50001 CREATE VIEW `vw_skill_intelligence` AS SELECT 
 1 AS `skill_name`,
 1 AS `job_count`,
 1 AS `avg_actual_lpa`,
 1 AS `avg_predicted_lpa`*/;
SET character_set_client = @saved_cs_client;

--
-- Final view structure for view `vw_role_seniority_summary`
--

/*!50001 DROP VIEW IF EXISTS `vw_role_seniority_summary`*/;
/*!50001 SET @saved_cs_client          = @@character_set_client */;
/*!50001 SET @saved_cs_results         = @@character_set_results */;
/*!50001 SET @saved_col_connection     = @@collation_connection */;
/*!50001 SET character_set_client      = utf8mb4 */;
/*!50001 SET character_set_results     = utf8mb4 */;
/*!50001 SET collation_connection      = utf8mb4_0900_ai_ci */;
/*!50001 CREATE ALGORITHM=UNDEFINED */
/*!50013 DEFINER=`root`@`localhost` SQL SECURITY DEFINER */
/*!50001 VIEW `vw_role_seniority_summary` AS select `fact_job_postings`.`search_query` AS `role`,`fact_job_postings`.`seniority` AS `seniority`,`fact_job_postings`.`work_mode` AS `work_mode`,count(0) AS `total_jobs`,round(avg(`fact_job_postings`.`skill_count`),1) AS `avg_skills_required`,round(avg(`fact_job_postings`.`actual_salary_lpa`),2) AS `avg_actual_lpa` from `fact_job_postings` group by `fact_job_postings`.`search_query`,`fact_job_postings`.`seniority`,`fact_job_postings`.`work_mode` */;
/*!50001 SET character_set_client      = @saved_cs_client */;
/*!50001 SET character_set_results     = @saved_cs_results */;
/*!50001 SET collation_connection      = @saved_col_connection */;

--
-- Final view structure for view `vw_skill_intelligence`
--

/*!50001 DROP VIEW IF EXISTS `vw_skill_intelligence`*/;
/*!50001 SET @saved_cs_client          = @@character_set_client */;
/*!50001 SET @saved_cs_results         = @@character_set_results */;
/*!50001 SET @saved_col_connection     = @@collation_connection */;
/*!50001 SET character_set_client      = utf8mb4 */;
/*!50001 SET character_set_results     = utf8mb4 */;
/*!50001 SET collation_connection      = utf8mb4_0900_ai_ci */;
/*!50001 CREATE ALGORITHM=UNDEFINED */
/*!50013 DEFINER=`root`@`localhost` SQL SECURITY DEFINER */
/*!50001 VIEW `vw_skill_intelligence` AS select `s`.`skill_name` AS `skill_name`,count(`b`.`posting_id`) AS `job_count`,round(avg(`f`.`actual_salary_lpa`),2) AS `avg_actual_lpa`,round(avg(`f`.`predicted_salary_lpa`),2) AS `avg_predicted_lpa` from ((`bridge_job_skills` `b` join `dim_skills` `s` on((`b`.`skill_id` = `s`.`skill_id`))) join `fact_job_postings` `f` on((`b`.`posting_id` = `f`.`posting_id`))) group by `s`.`skill_name` order by `job_count` desc */;
/*!50001 SET character_set_client      = @saved_cs_client */;
/*!50001 SET character_set_results     = @saved_cs_results */;
/*!50001 SET collation_connection      = @saved_col_connection */;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2026-12-09 14:54:06
