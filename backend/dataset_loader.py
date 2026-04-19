import kagglehub
import pandas as pd
import os

# Download dataset
path = kagglehub.dataset_download("rayyankauchali0/resume-dataset")

print("Dataset path:", path)
print("Files:", os.listdir(path))

# Load JSONL dataset
file_path = os.path.join(path, "resumes_dataset.jsonl")

df = pd.read_json(file_path, lines=True)

# Rename columns
df = df.rename(columns={
    "resume": "Resume",
    "category": "Category"
})

# Check dataset
print(df.head())
print("Columns:", df.columns)
print("Shape:", df.shape)