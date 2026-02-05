from resume_score import score_resume
from helpers import get_dominant_role, get_ai_response
if __name__ == '__main__':
    with open("sample_resume.txt") as f:
        resume_text = f.read()

    scores = score_resume(resume_text)

    print("RoleColor Scores:")
    for role, score in scores.items():
        print(f"{role}: {score}")
    dominant_role = get_dominant_role(scores)
    print("Dominant role:",dominant_role)

    summary = get_ai_response(summary=resume_text, dominant_role=dominant_role)
    print(summary)
