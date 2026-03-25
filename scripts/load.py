import pandas as pd
from sqlalchemy import create_engine

# Postgres connection details
username = "postgres"
password = "postgres123"
host = "localhost"
port = "5432"
database = "movie_pipeline_db"

# Create connection
engine = create_engine(f"postgresql+psycopg2://{username}:{password}@{host}:{port}/{database}")

# File path
silver_file_path = "C:\\Users\\Admin\\OneDrive\\Data Engineering\\Projects\\Basic\\movie_data_pipeline\\data\\processed\\movies_silver.csv"
gold_file_path = "C:\\Users\\Admin\\OneDrive\\Data Engineering\\Projects\\Basic\\movie_data_pipeline\\data\\processed\\movies_gold.csv"

# Read CSV files
silver_df = pd.read_csv(silver_file_path)
gold_df = pd.read_csv(gold_file_path)

# Load to PostgreSQL
silver_df.to_sql("movies_silver", engine, if_exists="replace", index=False)
gold_df.to_sql("movies_gold", engine, if_exists="replace", index=False)

print("Data loaded successfully into the postgresql database")

# Create dimensional table
dim_movies_df = silver_df[[
    "movie_id",
    "title",
    "genre",
    "language",
    "release_year",
    "duration_minutes"
]].drop_duplicates()

# Create fact table
fact_movies_finance_df = silver_df[[
    "movie_id",
    "rating",
    "budget_million",
    "revenue_million"
]].copy()

fact_movies_finance_df["profit_million"] = (
    fact_movies_finance_df["revenue_million"] - fact_movies_finance_df["budget_million"]
)

# Load to postgreSQL
dim_movies_df.to_sql("dim_movies", engine, if_exists="replace", index=False)
fact_movies_finance_df.to_sql("fact_movies_finance", engine, if_exists="replace", index=False)

print("\n Dimension and Fact table created successfully")