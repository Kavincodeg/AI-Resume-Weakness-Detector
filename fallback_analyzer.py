from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import re

def fallback_analysis(resume, job):
    """
    Fallback resume analysis when AI quota is exceeded.
    Uses rule-based NLP + TF-IDF similarity.
    """

    # Convert text to lowercase
    resume_lower = resume.lower()
    job_lower = job.lower()

    # Extract keywords (words with 3+ letters)
    job_words = set(re.findall(r"\b[a-zA-Z]{3,}\b", job_lower))
    resume_words = set(re.findall(r"\b[a-zA-Z]{3,}\b", resume_lower))

    # Find missing skills
    missing_skills = sorted(list(job_words - resume_words))

    # Calculate ATS score using TF-IDF + cosine similarity
    vectorizer = TfidfVectorizer(stop_words="english")
    vectors = vectorizer.fit_transform([resume, job])
    ats_score = cosine_similarity(vectors[0:1], vectors[1:2])[0][0] * 100

    # Return structured output
    return {
        "weak_points": [
            "Resume lacks quantified achievements (numbers, percentages, impact).",
            "Some required skills from the job description are missing.",
            "Resume content is not fully aligned with the job role."
        ],
        "missing_skills": missing_skills[:15],
        "ats_score": round(ats_score, 2),
        "note": "Fallback analysis used due to AI quota limitations."
    }
