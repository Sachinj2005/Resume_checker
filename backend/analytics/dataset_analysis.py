import pandas as pd
import kagglehub
import os

print("\nDownloading / locating dataset...\n")

# -----------------------------
# LOAD DATASET FROM KAGGLEHUB
# -----------------------------

path = kagglehub.dataset_download("rayyankauchali0/resume-dataset")

file_path = os.path.join(path, "resumes_dataset.jsonl")

print("Dataset path:", file_path)

df = pd.read_json(file_path, lines=True)

print("\nDataset Loaded Successfully\n")

# -----------------------------
# BASIC INFO
# -----------------------------

print("Dataset Shape:")
print(df.shape)

print("\nColumns:")
print(df.columns)

print("\nFirst 5 Rows:\n")
print(df.head())

# -----------------------------
# CATEGORY DISTRIBUTION
# -----------------------------

print("\nResume Category Distribution:\n")

print(df["Category"].value_counts())

# -----------------------------
# TEXT LENGTH ANALYSIS
# -----------------------------

df["resume_length"] = df["Text"].astype(str).apply(len)

print("\nAverage Resume Length:", df["resume_length"].mean())
print("Longest Resume Length:", df["resume_length"].max())
print("Shortest Resume Length:", df["resume_length"].min())

# -----------------------------
# MISSING VALUES
# -----------------------------

print("\nMissing Values:\n")

print(df.isnull().sum())