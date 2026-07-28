# 🎬 Movie Recommendation System

[![Live Demo](https://img.shields.io/badge/Live-Demo-success?style=for-the-badge)](https://movies-recommendation-system-5zxl.onrender.com/)
[![Python](https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-App-red?style=for-the-badge&logo=streamlit)](https://streamlit.io/)
[![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-ML-orange?style=for-the-badge&logo=scikitlearn)](https://scikit-learn.org/)
![NLP](https://img.shields.io/badge/NLP-Content%20Based%20Recommendation-6A1B9A?style=for-the-badge)



A Content-Based Movie Recommendation System built using **Python**, **Scikit-learn**, **NLTK**, and **Streamlit** that recommends movies similar to a selected movie using Natural Language Processing and Cosine Similarity.

---
🚀 **Live Application:** https://movies-recommendation-system-5zxl.onrender.com/ 

---

## 📌 Overview

This project recommends movies based on their content rather than user ratings.

The recommendation engine analyzes movie metadata such as genres, keywords, cast, crew, and overview, converts the textual information into numerical vectors, and calculates similarities using Cosine Similarity.

The final model is deployed as an interactive Streamlit web application.

---

## ✨ Features

- Content-Based Recommendation Engine
- NLP-based Feature Engineering
- Count Vectorization
- Cosine Similarity Search
- Interactive Streamlit UI
- Fast Recommendations using Precomputed Similarity Matrix

---

## 🛠 Tech Stack

- Python
- Streamlit
- Pandas
- NumPy
- Scikit-learn
- NLTK
- Joblib
- Pickle

---

## 📂 Project Structure

```
Movies-Recommendation-System/
│
├── app.py
├── movies.pickle
├── Similarities.joblib
├── requirements.txt
│
├── Development_Phase_Code/
│   ├── movies.ipynb
│   ├── tmdb_5000_movies.csv
│   ├── tmdb_5000_credits.csv
│
└── README.md
```

---

## ⚙️ Machine Learning Pipeline

```
TMDB Dataset
      │
      ▼
Data Cleaning
      │
      ▼
Feature Engineering
      │
      ▼
Merge Text Features
      │
      ▼
Text Preprocessing
      │
      ▼
NLTK Stemming
      │
      ▼
CountVectorizer
      │
      ▼
Cosine Similarity Matrix
      │
      ▼
Streamlit Application
```

---

## 📊 Algorithms Used

- Natural Language Processing
- Bag of Words
- CountVectorizer
- Cosine Similarity
- Content-Based Filtering

---

## 🚀 Installation

Clone the repository

```bash
git clone https://github.com/dhruvg308/Movies-Recommendation-System.git
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the application

```bash
streamlit run app.py
```

---

## 📸 Screenshots

Add screenshots of:

- Home Page
- Recommendation Results
- Streamlit Interface

---

## 📚 Dataset

TMDB 5000 Movie Dataset

Files used:

- tmdb_5000_movies.csv
- tmdb_5000_credits.csv

---

## 📈 Future Improvements

- Movie Posters using TMDB API
- Genre Filters
- Rating Filters
- Search Autocomplete
- Hybrid Recommendation System
- Deep Learning Based Recommendations
- User Authentication
- Personalized Recommendations

---

## 👨‍💻 Author

Dhruv Gupta

GitHub: https://github.com/dhruvg308

LinkedIn: https://linkedin.com/in/dhruvg308
