import pandas as pd
import kagglehub
import os
import matplotlib.pyplot as plt
import seaborn as sns

print("\nLoading dataset...\n")

# -----------------------------
# LOAD DATASET
# -----------------------------

path = kagglehub.dataset_download("rayyankauchali0/resume-dataset")

file_path = os.path.join(path, "resumes_dataset.jsonl")

df = pd.read_json(file_path, lines=True)

print("Dataset Loaded:", df.shape)

# -----------------------------
# CATEGORY DISTRIBUTION CHART
# -----------------------------

plt.figure(figsize=(12,6))

df["Category"].value_counts().plot(kind="bar")

plt.title("Resume Category Distribution")

plt.xlabel("Category")

plt.ylabel("Number of Resumes")

plt.xticks(rotation=45)

plt.tight_layout()

plt.show()

# -----------------------------
# RESUME LENGTH DISTRIBUTION
# -----------------------------

df["resume_length"] = df["Text"].astype(str).apply(len)

plt.figure(figsize=(10,6))

sns.histplot(df["resume_length"], bins=30)

plt.title("Resume Length Distribution")

plt.xlabel("Characters")

plt.ylabel("Frequency")

plt.show()