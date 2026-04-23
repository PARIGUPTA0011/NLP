from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from textblob import TextBlob
from utils import clean

def safe_div(a, b):
    return a / b if b != 0 else 0

def evaluate_answer(ideal, student):

    ideal_clean = clean(ideal)
    student_clean = clean(student)

    vectorizer = TfidfVectorizer()
    tfidf = vectorizer.fit_transform([ideal_clean, student_clean])

    similarity = cosine_similarity(tfidf[0], tfidf[1])[0][0]
    marks = round(similarity * 10, 2)

    ideal_words = set(ideal_clean.split())
    student_words = set(student_clean.split())

    missing = list(ideal_words - student_words)

    grammar_score = safe_div(
        len(TextBlob(student).correct().split()),
        len(student.split())
    )

    length_ratio = safe_div(
        len(student.split()),
        len(ideal.split())
    )

    overlap = safe_div(
        len(student_words.intersection(ideal_words)),
        len(ideal_words)
    )

    if marks > 8:
        grade = "A"
        feedback = "Excellent answer"
    elif marks > 6:
        grade = "B"
        feedback = "Good but missing some points"
    else:
        grade = "C"
        feedback = "Needs improvement"

    return marks, similarity, grammar_score, length_ratio, overlap, missing[:5], grade, feedback