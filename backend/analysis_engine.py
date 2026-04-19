from skill_database import SKILLS, CAREER_PATHS


# -----------------------------
# SKILL DETECTION
# -----------------------------

def detect_skills(text):

    words = set(text.split())

    found = [skill for skill in SKILLS if skill in words]

    return found


# -----------------------------
# KEYWORD EXTRACTION
# -----------------------------

def extract_keywords(text):

    words = text.split()

    keywords = []

    for word in words:

        if len(word) > 6:

            keywords.append(word)

    return list(set(keywords[:15]))


# -----------------------------
# RESUME SCORE
# -----------------------------

def calculate_score(skills):

    score = len(skills) * 10

    if score > 100:
        score = 100

    return score


# -----------------------------
# SUGGESTIONS
# -----------------------------

def generate_suggestions(skills):

    suggestions = []

    if "python" not in skills:
        suggestions.append("Add Python projects")

    if "machine" not in skills:
        suggestions.append("Include machine learning experience")

    if "sql" not in skills:
        suggestions.append("Mention database skills")

    if "aws" not in skills:
        suggestions.append("Cloud skills improve hiring chances")

    return suggestions


# -----------------------------
# CAREER RECOMMENDATION
# -----------------------------

def recommend_careers(skills):

    careers = []

    if "machine" in skills:
        careers += CAREER_PATHS["data science"]

    if "react" in skills:
        careers += CAREER_PATHS["web"]

    if "aws" in skills:
        careers += CAREER_PATHS["cloud"]

    return list(set(careers))


# -----------------------------
# JOB MATCH
# -----------------------------

def job_match(resume, job_description):

    if not job_description:
        return None

    resume_words = set(resume.split())

    jd_words = set(job_description.split())

    matched = resume_words.intersection(jd_words)

    score = len(matched) / (len(jd_words) + 1)

    match_score = round(score * 100, 2)

    missing = jd_words - resume_words

    return {

        "match_score": match_score,
        "matched_keywords": list(matched)[:10],
        "missing_keywords": list(missing)[:10]

    }


# -----------------------------
# IMPROVEMENT ENGINE
# -----------------------------

def improvement_engine(text):

    improvements = []

    if "responsible for" in text:
        improvements.append(
            "Use stronger verbs like developed, designed, implemented"
        )

    if "worked on" in text:
        improvements.append(
            "Replace 'worked on' with built, engineered, created"
        )

    if "helped" in text:
        improvements.append(
            "Use stronger verbs like led or executed"
        )

    return improvements


# -----------------------------
# MAIN ANALYSIS
# -----------------------------

def analyze_resume(text, job_description=None):

    skills = detect_skills(text)

    keywords = extract_keywords(text)

    score = calculate_score(skills)

    suggestions = generate_suggestions(skills)

    careers = recommend_careers(skills)

    improvements = improvement_engine(text)

    jd_match = job_match(text, job_description)

    return {

        "skills": skills,
        "keywords": keywords,
        "score": score,
        "suggestions": suggestions,
        "careers": careers,
        "job_match": jd_match,
        "improvements": improvements

    }