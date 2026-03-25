# 🎬 Movie Data Pipeline Project

## 📌 Project Overview
This project demonstrates an end-to-end data engineering pipeline using a movie dataset.

The pipeline follows the ETL process:
- Extract raw data
- Transform and clean data
- Load into PostgreSQL
- Perform analysis using SQL
- Implement basic data warehouse modeling (Fact & Dimension)

---

## 🛠️ Tech Stack
- Python (Pandas)
- PostgreSQL
- SQLAlchemy
- SQL

---

## 🏗️ Project Architecture

### Bronze Layer
- Raw data ingestion
- Stored as-is from CSV

### Silver Layer
- Cleaned and transformed data
- Removed duplicates, handled missing values

### Gold Layer
- Aggregated business-ready data
- Genre-wise insights

---

## ⭐ Data Modeling
- **Dimension Table:** dim_movies
- **Fact Table:** fact_movie_finance

---

## 🔄 Pipeline Steps
1. Extract raw CSV data
2. Create Bronze layer
3. Transform data → Silver layer
4. Aggregate → Gold layer
5. Load data into PostgreSQL
6. Create Fact & Dimension tables
7. Perform SQL analysis

---

## 📊 Key Insights
- Top rated movies
- Most profitable movies
- Revenue by genre and language
- Average ratings by category

---

## 🚀 How to Run
1. Install dependencies:
2. Run pipeline: Run the script files (Extract/Transform/Load)


---

## 📌 Future Improvements
- Add Airflow for scheduling
- Use Spark for large datasets
- Deploy on cloud (AWS/Azure)
- Add dashboard (Power BI/Tableau)