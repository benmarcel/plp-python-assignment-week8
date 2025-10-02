# --- Part 1 & 2: Data Loading, Cleaning, and Preparation ---

import pandas as pd
import numpy as np
import os 

# Define the absolute path to the metadata CSV file
FILE_PATH = '/home/chima/.cache/kagglehub/datasets/allen-institute-for-ai/CORD-19-research-challenge/versions/111/metadata.csv'

# 1. Data Loading and Basic Exploration

try:
    # Load the file using the absolute path and select only required columns
    df = pd.read_csv(
        FILE_PATH, 
        usecols=['cord_uid', 'title', 'abstract', 'authors', 'journal', 'publish_time', 'source_x']
    )
    print(f"Data Loaded Successfully from: {FILE_PATH}")
except FileNotFoundError:
    print("ERROR: File not found. Double-check the path assigned to FILE_PATH.")
    exit()
except Exception as e:
    # This handles EmptyDataError or other reading issues
    print(f"ERROR during data loading: {e}. Check the file integrity.")
    exit()

print("\n--- Basic Exploration ---")
print(f"DataFrame dimensions: {df.shape[0]} rows, {df.shape[1]} columns")
print("\nFirst 5 rows:")
print(df.head())
print("\nData Types and Non-Null Counts:")
df.info(verbose=False, memory_usage='deep')
print("-" * 50)


# 2. Data Cleaning and Preparation

# Create a cleaned version for modification
df_cleaned = df.copy()

# Identify and drop columns with over 80% missing values
# (This logic is kept for robustness, though unlikely to drop anything here)
null_percentages = df_cleaned.isnull().sum() / len(df_cleaned)
cols_to_drop = null_percentages[null_percentages > 0.80].index.tolist() 
df_cleaned = df_cleaned.drop(columns=cols_to_drop, errors='ignore')

# Handle missing values in key columns with placeholders
df_cleaned['abstract'].fillna('No Abstract Available', inplace=True)
df_cleaned['title'].fillna('No Title Available', inplace=True)
df_cleaned['journal'].fillna('Unknown Journal', inplace=True)
df_cleaned['authors'].fillna('Unknown Author', inplace=True)

# Convert 'publish_time' to datetime format and extract year
df_cleaned['publish_time'] = pd.to_datetime(df_cleaned['publish_time'], errors='coerce', utc=True)
df_cleaned['year'] = df_cleaned['publish_time'].dt.year

# Create new columns: word count
df_cleaned['title_word_count'] = df_cleaned['title'].apply(lambda x: len(str(x).split()))
df_cleaned['abstract_word_count'] = df_cleaned['abstract'].apply(lambda x: len(str(x).split()))

# Final check of the cleaned data
print("\n--- Cleaned Data Summary ---")
print(f"Cleaned DataFrame dimensions: {df_cleaned.shape[0]} rows, {df_cleaned.shape[1]} columns")
print("Missing values in key columns after cleaning:")
print(df_cleaned[['year', 'journal', 'title', 'abstract']].isnull().sum())

# Save the cleaned DataFrame for use in Part 4 (Streamlit)
df_cleaned.to_csv('cleaned_metadata.csv', index=False)
print("Saved 'cleaned_metadata.csv' for Streamlit use.")