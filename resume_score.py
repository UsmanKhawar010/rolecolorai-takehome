import sys
sys.path.append("./")
from rolecolor_keywords import ROLECOLOR_KEYWORDS
def score_resume(resume_text: str) -> dict:
    """
    Scores resume text across RoleColors using simple keyword matching.
    Args: resume_text (str): Raw resume text
    Returns: dict: Normalized RoleColor scores (values sum to 1.0)
    """
    text = resume_text.lower()
    raw_scores = {}

    for role, keywords in ROLECOLOR_KEYWORDS.items():
        count = 0
        for keyword in keywords:
            if keyword in text:
                count += 1
        raw_scores[role] = count

    total = sum(raw_scores.values())
    if total == 0: return {role: 0.0 for role in raw_scores}

    # Normalizing scores by dividing to the total count and rounding off to 2 digits
    normalized_scores = {role: round(score / total, 2) for role, score in raw_scores.items()}
    return normalized_scores
