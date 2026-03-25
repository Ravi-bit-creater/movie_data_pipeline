import pandas as pd
import os

raw_file_path = "C:\\Users\\Admin\\OneDrive\\Data Engineering\\Projects\\Basic\\movie_data_pipeline\\data\\raw\\movies.csv"
bronze_output_path = "C:\\Users\\Admin\\OneDrive\\Data Engineering\\Projects\\Basic\\movie_data_pipeline\\data\\processed\\movies_bronze.csv"

df = pd.read_csv(raw_file_path)

print("Raw Data has been extracted successfully")

df.to_csv(bronze_output_path, index=False)

print(f"\n Bronze layer created successfully : {bronze_output_path}")