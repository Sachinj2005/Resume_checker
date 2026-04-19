import kagglehub
import pandas as pd
import os
import re
import pickle

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score

# ----------------------------
# DOWNLOAD DATASET
# ----------------------------

path = kagglehub.dataset_download("rayyankauchali0/resume-dataset")

file_path = os.path.join(path, "resumes_dataset.jsonl")

df = pd.read_json(file_path, lines=True)

print("Dataset loaded")
print("Columns:", df.columns)

# ----------------------------
# TEXT CLEANING
# ----------------------------

def clean_text(text):

    text = str(text).lower()

    text = re.sub(r'\S+@\S+', ' ', text)

    text = re.sub(r'http\S+', ' ', text)

    text = re.sub(r'[^a-zA-Z\s]', ' ', text)

    text = re.sub(r'\s+', ' ', text)

    return text


df["Text"] = df["Text"].apply(clean_text)

# ----------------------------
# FEATURES AND LABELS
# ----------------------------

X = df["Text"]

y = df["Category"]

# ----------------------------
# TRAIN TEST SPLIT
# ----------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# ----------------------------
# TF-IDF
# ----------------------------

tfidf = TfidfVectorizer(max_features=5000)

X_train_tfidf = tfidf.fit_transform(X_train)

X_test_tfidf = tfidf.transform(X_test)

# ----------------------------
# TRAIN MODEL
# ----------------------------

model = SVC(kernel="linear", probability=True)

model.fit(X_train_tfidf, y_train)

# ----------------------------
# EVALUATION
# ----------------------------

pred = model.predict(X_test_tfidf)

accuracy = accuracy_score(y_test, pred)

print("Model Accuracy:", accuracy)

# ----------------------------
# SAVE MODEL
# ----------------------------

pickle.dump(model, open("model.pkl", "wb"))

pickle.dump(tfidf, open("tfidf.pkl", "wb"))

print("Model saved successfully")

# ----------------------------
# EXTRA METRICS (ADDED ONLY)
# ----------------------------

from sklearn.metrics import precision_score, recall_score, f1_score, classification_report

precision = precision_score(y_test, pred, average="weighted")
recall = recall_score(y_test, pred, average="weighted")
f1 = f1_score(y_test, pred, average="weighted")

print("\n----- MODEL PERFORMANCE METRICS -----")
print("Precision Score:", precision)
print("Recall Score:", recall)
print("F1 Score:", f1)

print("\nClassification Report:\n")
print(classification_report(y_test, pred))