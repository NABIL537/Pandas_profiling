# Step 1: Data Exploration with Pandas
import pandas as pd

# Load dataset

df = pd.read_csv("diabetes(1).csv")
print(df.head())

# Display first rows
print("First 5 rows:")
print(df.head(), "\n")

# General info
print("General Info:")
print(df.info(), "\n")

# Check missing values and zeros
missing_counts = df.isnull().sum()
zero_counts = (df == 0).sum()
print("Missing values per column:")
print(missing_counts, "\n")
print("Zero values per column:")
print(zero_counts, "\n")

# Descriptive statistics
print("Summary statistics:")
print(df.describe(), "\n")

# Step 2: Data Exploration with ydata-profiling
from ydata_profiling import ProfileReport

profile = ProfileReport(df, title="Diabetes Dataset Profiling Report", explorative=True)
profile.to_file("/mnt/data/diabetes_profiling_report.html")

print("✅ Profiling report generated: /mnt/data/diabetes_profiling_report.html")

