import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def evaluate_technical_competency(candidate_answer: str, expected_answer: str) -> dict:
    """
    Evaluates candidate response against expected answer with strict technical relevance checks.
    Zeroes or penalizes off-topic greetings (e.g. 'hello iam sasi kumar') and non-technical input.
    """
    if not candidate_answer or not candidate_answer.strip():
        return {
            "semantic_similarity": 0.0,
            "technical_score": 0.0,
            "feedback": "No answer submitted."
        }

    cand_text = candidate_answer.strip().lower()
    exp_text = expected_answer.strip().lower()

    # Common non-technical greetings or filler phrases
    conversational_phrases = {"hello", "hi", "iam", "i am", "my name is", "testing", "check", "sasi", "kumar", "welcome", "good morning", "good evening"}
    cand_words = set(re.findall(r'\b\w+\b', cand_text))

    # Extract domain technical keywords from expected answer (words >= 4 chars, excluding stop words)
    expected_keywords = set(w for w in re.findall(r'\b\w{4,}\b', exp_text)) - {"that", "with", "this", "from", "they", "them", "have", "been", "will"}
    
    # Calculate matched technical terms
    matched_keywords = cand_words.intersection(expected_keywords)
    
    # Check if answer is purely off-topic greeting or conversational text
    is_purely_conversational = cand_words.issubset(conversational_phrases) or (len(cand_words) <= 6 and len(matched_keywords) == 0)

    if is_purely_conversational or len(matched_keywords) == 0:
        # Check TF-IDF as secondary validation
        try:
            vectorizer = TfidfVectorizer(stop_words='english')
            tfidf_matrix = vectorizer.fit_transform([cand_text, exp_text])
            tfidf_sim = float(cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])[0][0])
        except Exception:
            tfidf_sim = 0.0

        if tfidf_sim < 0.15:
            return {
                "semantic_similarity": round(tfidf_sim, 2),
                "technical_score": 0.0,
                "feedback": "Irrelevant / Non-technical response. Answer does not address the question requirements or contain required technical concepts."
            }

    # Standard relevance evaluation
    keyword_ratio = len(matched_keywords) / max(len(expected_keywords), 1)

    try:
        vectorizer = TfidfVectorizer(stop_words='english')
        tfidf_matrix = vectorizer.fit_transform([cand_text, exp_text])
        tfidf_sim = float(cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])[0][0])
    except Exception:
        tfidf_sim = keyword_ratio

    combined_similarity = round((tfidf_sim * 0.6) + (keyword_ratio * 0.4), 3)
    technical_score = round(min(100.0, max(0.0, combined_similarity * 100.0)), 1)

    if technical_score < 15.0:
        feedback = "Irrelevant or incomplete technical answer. Please provide a structured explanation covering expected core concepts."
    elif technical_score >= 85.0:
        feedback = f"Strong technical response! Covered key concepts ({', '.join(list(matched_keywords)[:4])}). Clear architectural reasoning."
    elif technical_score >= 60.0:
        feedback = f"Good answer covering core concepts ({', '.join(list(matched_keywords)[:3])}). Could provide more implementation details."
    else:
        feedback = "Partial response mentioning some general concepts, but lacks required technical depth."

    return {
        "semantic_similarity": combined_similarity,
        "technical_score": technical_score,
        "feedback": feedback
    }
