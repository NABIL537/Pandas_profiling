import pandas as pd
from ydata_profiling import ProfileReport

#  Download dataset
df = pd.read_csv("diabetes(1).csv")

# Column names based on your description
columns = [
    "Pregnancies",
    "Glucose",
    "BloodPressure",
    "SkinThickness",
    "Insulin",
    "BMI",
    "DiabetesPedigreeFunction",
    "Age",
    "Outcome"
]

df = pd.read_csv("diabetes(1).csv", names=columns)

# Step 3: Basic data exploration
print("First 5 rows:")
print(df.head(), "\n")

print("General Info:")
print(df.info(), "\n")

print("Missing values per column:")
print(df.isnull().sum(), "\n")

print("Zero values per column:")
print((df == 0).sum(), "\n")

print("Summary statistics:")
print(df.describe(), "\n")

# Step 4: Profiling Report
profile = ProfileReport(df, title="Diabetes Dataset Profiling Report", explorative=True)
profile.to_file("diabetes_profiling_report.html")

print("✅ Report generated: diabetes_profiling_report.html")
