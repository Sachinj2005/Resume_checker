# ResumeAI – AI Resume Screening System

## Project Overview

ResumeAI is a machine learning–based web application that automatically analyzes resumes and classifies them into job categories. The system uses Natural Language Processing (NLP) and machine learning techniques to extract skills, evaluate resumes, and provide insights such as career recommendations and ATS-style matching.

The goal of the project is to simulate an **AI-powered hiring assistant** that helps companies quickly screen large numbers of resumes.

---

## Objectives

- Automatically classify resumes into job roles using Machine Learning.
- Extract important skills from resume text.
- Provide an **ATS-style resume score**.
- Compare resumes with job descriptions to estimate job fit.
- Visualize resume dataset insights using data analytics.

---

## Technologies Used

### Programming

- Python

### Machine Learning

- Scikit-learn
- TF-IDF Vectorization
- Classification Models (Naive Bayes / SVM)

### Data Processing

- Pandas
- Regular Expressions (Text Cleaning)

### Data Visualization

- Matplotlib
- Seaborn

### Backend

- Flask (REST API)

### Frontend

- HTML
- CSS
- JavaScript
- Chart.js (visualization)

### Dataset

- Kaggle Resume Dataset (3500 resumes)

---

## System Architecture

The project consists of three main components:

### 1. Data Analytics Module

Located in the `analytics` folder.

Functions:

- Dataset analysis
- Resume category distribution
- Resume length statistics
- Skill frequency visualization

This module helps understand the dataset before training ML models.

---

### 2. Machine Learning Backend

Located in the `backend` folder.

Main responsibilities:

- Resume text preprocessing
- Resume classification using ML model
- Skill detection
- Resume scoring
- Job description matching
- Career recommendation

The backend is implemented using **Flask API**.

---

### 3. Web Interface (Frontend)

Located in the `frontend` folder.

Features:

- Resume text input
- Job description input
- Resume analysis dashboard
- Skill visualization
- Resume score display
- Prediction charts

The frontend communicates with the backend using **HTTP API requests**.

---

## Workflow of the System

1. User uploads or pastes resume text.
2. The frontend sends the resume to the Flask backend.
3. Backend cleans and processes the text.
4. The ML model predicts possible job categories.
5. Additional analysis is performed:
   - Skill detection
   - Resume score calculation
   - Career recommendations
   - Job description matching

6. Results are returned to the frontend.
7. The frontend displays insights using charts and visual components.

---

## Dataset Details

Source: Kaggle Resume Dataset
Size: 3500 resumes
Format: JSON Lines (`.jsonl`)

Main fields used in the project:

- Category
- Skills
- Experience
- Education
- Resume Text

---

## Key Features

- AI-based resume classification
- Skill extraction from resume text
- Resume scoring system
- ATS-style job matching
- Career path recommendation
- Interactive visualization dashboard
- Data analytics module for dataset insights

---

## Applications

- Automated resume screening
- AI-powered recruitment assistance
- Resume improvement tools
- HR analytics platforms

---

## Future Improvements

- Deep learning models (BERT / Transformers)
- Real-time resume parsing from PDF and DOCX
- Advanced skill extraction using NLP
- Interactive analytics dashboard
- Resume improvement suggestions using AI

---

## Conclusion

ResumeAI demonstrates how machine learning and NLP can be applied to automate the resume screening process. By combining machine learning models, data analytics, and a web interface, the system provides an intelligent tool that helps streamline recruitment workflows.
