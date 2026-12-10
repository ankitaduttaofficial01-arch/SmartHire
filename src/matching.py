import joblib
import pandas as pd
from pathlib import Path
from sklearn.metrics.pairwise import cosine_similarity

from src.preprocessing import preprocess_text


# Get the project folder
BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_DIR = BASE_DIR / "models"

def load_models():

    # Load TF-IDF vectorizer
    vectorizer = joblib.load(MODEL_DIR / "tfidf_vectorizer.pkl")

    # Load TF-IDF matrix
    tfidf_matrix = joblib.load(MODEL_DIR / "tfidf_matrix.pkl")

    # Load resume details
    resume_data = pd.read_pickle(MODEL_DIR / "resume_data.pkl")

    return vectorizer, tfidf_matrix, resume_data

def rank_resumes(job_description, top_n=5):
    vectorizer, tfidf_matrix, resume_data = load_models()

    # Preprocess job description
    processed_jd = preprocess_text(job_description)

    # Convert job description into TF-IDF vector
    jd_vector = vectorizer.transform([processed_jd])

    # Calculate cosine similarity
    scores = cosine_similarity(jd_vector, tfidf_matrix).flatten()

    # Add similarity scores
    results = resume_data.copy()

    results["similarity_score"] = scores * 100

    results["similarity_score"] = (
    results["similarity_score"].round(2)
    )

    # Rank candidates
    results = results.sort_values(
        by="similarity_score",
        ascending=False
    )

    return results.head(top_n)