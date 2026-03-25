import pandas as pd

bronze_input_path = "C:\\Users\\Admin\\OneDrive\\Data Engineering\\Projects\\Basic\\movie_data_pipeline\\data\\processed\\movies_bronze.csv"
silver_output_path = "C:\\Users\\Admin\\OneDrive\\Data Engineering\\Projects\\Basic\\movie_data_pipeline\\data\\processed\\movies_silver.csv"

df = pd.read_csv(bronze_input_path)

print("Before Cleaning")
print(df.info())
print("\n Shape before cleaning: ", df.shape)

# 1. Remove duplicate rows
df = df.drop_duplicates()

# 2. Hanlde missing values
df = df.dropna(subset = ["movie_id", "title", "genre", "release_year", "rating"])

# 3. Fix datatypes
df["movie_id"] = df["movie_id"].astype(int)
df["release_year"] = df["release_year"].astype(int)
df["duration_minutes"] = df["duration_minutes"].astype(int)
df["budget_million"] = df["budget_million"].astype(float)
df["revenue_million"] = df["revenue_million"].astype(float)
df["rating"] = df["rating"].astype(float)

# Standardize text columns
df["title"] = df["title"].str.strip()
df["genre"] = df["genre"].str.strip()
df["language"] = df["language"].str.strip()

# Save to silver layer
df.to_csv(silver_output_path, index=False)

print("After Cleaning")
print(df.info())
print("\n Shape after cleaning: ", df.shape)
print("\n Silver layer created successfully: ", silver_output_path)

gold_output_path = "C:\\Users\\Admin\\OneDrive\\Data Engineering\\Projects\\Basic\\movie_data_pipeline\\data\\processed\\movies_gold.csv"

gold_df = (
    df.groupby("genre", as_index=False)
    .agg(
        movie_count = ("movie_id", "count"),
        avg_rating = ("rating", "mean"),
        avg_revenue_million = ("revenue_million", "mean")
    )
)

gold_df["avg_rating"] = gold_df["avg_rating"].round(2)
gold_df["avg_revenue_million"] = gold_df["avg_revenue_million"].round(2)

# Save gold layer
gold_df.to_csv(gold_output_path, index=False)

print("\n Gold layer preview")
print(gold_df)
print(f"\n Gold layer created successfully: ", gold_output_path)