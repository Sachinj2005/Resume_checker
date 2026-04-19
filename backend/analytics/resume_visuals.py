import pandas as pd
import kagglehub
import os
import matplotlib.pyplot as plt
from collections import Counter

print("\nLoading dataset...\n")

# -----------------------------
# LOAD DATASET
# -----------------------------

path = kagglehub.dataset_download("rayyankauchali0/resume-dataset")

file_path = os.path.join(path, "resumes_dataset.jsonl")

df = pd.read_json(file_path, lines=True)

print("Dataset Loaded:", df.shape)

# -----------------------------
# SKILL LIST
# -----------------------------

skills_list = [
"python","machine learning","data science",
"sql","aws","docker","react","java",
"deep learning","nlp","tensorflow"
]

skill_counter = Counter()

# -----------------------------
# COUNT SKILLS
# -----------------------------

for text in df["Text"].astype(str):

    text = text.lower()

    for skill in skills_list:

        if skill in text:

            skill_counter[skill] += 1


# -----------------------------
# PLOT SKILL FREQUENCY
# -----------------------------

skills = list(skill_counter.keys())

counts = list(skill_counter.values())

plt.figure(figsize=(12,6))

plt.bar(skills, counts)

plt.title("Most Common Skills in Resumes")

plt.xlabel("Skill")

plt.ylabel("Frequency")

plt.xticks(rotation=45)

plt.show()