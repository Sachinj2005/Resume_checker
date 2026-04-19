from flask import Flask, request, jsonify
from flask_cors import CORS
import pickle
import re
from datetime import datetime
from analysis_engine import analyze_resume

app = Flask(__name__)
CORS(app)

# -----------------------------
# LOAD MODEL
# -----------------------------

model = pickle.load(open("model.pkl", "rb"))
tfidf = pickle.load(open("tfidf.pkl", "rb"))

# -----------------------------
# CLEAN TEXT
# -----------------------------

def clean_text(text):

    text = text.lower()

    text = re.sub(r'\S+@\S+', ' ', text)
    text = re.sub(r'http\S+', ' ', text)
    text = re.sub(r'[^a-zA-Z\s]', ' ', text)

    text = re.sub(r'\s+', ' ', text)

    return text


# -----------------------------
# HOME ROUTE
# -----------------------------

@app.route("/")
def home():

    return jsonify({
        "status": "ResumeAI backend running",
        "time": str(datetime.now())
    })


# -----------------------------
# ANALYZE ROUTE
# -----------------------------

@app.route("/analyze", methods=["POST"])
def analyze():

    try:

        data = request.get_json()

        resume_text = data.get("resume", "")

        job_description = data.get("job_description", "")

        cleaned = clean_text(resume_text)

        # limit size to keep it fast
        cleaned = cleaned[:5000]

        # -------------------------
        # ML PREDICTION
        # -------------------------

        vector = tfidf.transform([cleaned])

        probs = model.predict_proba(vector)[0]

        classes = model.classes_

        results = list(zip(classes, probs))

        results = sorted(results, key=lambda x: x[1], reverse=True)

        predictions = []

        for role, prob in results[:3]:

            predictions.append({
                "role": role,
                "score": round(prob * 100, 2)
            })

        # -------------------------
        # EXTRA ANALYSIS
        # -------------------------

        analysis = analyze_resume(cleaned, job_description)

        response = {

            "predictions": predictions,
            "skills": analysis["skills"],
            "keywords": analysis["keywords"],
            "score": analysis["score"],
            "suggestions": analysis["suggestions"],
            "career_paths": analysis["careers"],
            "job_match": analysis["job_match"],
            "improvements": analysis["improvements"]

        }

        return jsonify(response)

    except Exception as e:

        return jsonify({"error": str(e)})


# -----------------------------
# RUN SERVER
# -----------------------------

if __name__ == "__main__":

    print("Starting ResumeAI server...")

    app.run(debug=True)