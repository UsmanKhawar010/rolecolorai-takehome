from dotenv import load_dotenv
import os

load_dotenv()
from groq import Groq

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
from openai import OpenAI
client = OpenAI(api_key=GROQ_API_KEY,base_url="https://api.groq.com/openai/v1")

def get_dominant_role(role_scores: dict) -> str:
    """Returns the RoleColor with the highest score."""
    return max(role_scores, key=role_scores.get)


def get_ai_response(summary: str, dominant_role) -> str:
    prompt = f"""
        You are rewriting a resume summary.
        
        Dominant RoleColor: {dominant_role}
        
        Focus on:
        - reliability
        - system stability
        - maintenance
        - documentation
        - operational excellence
        
        Original summary:
        {summary}
        
        Rewrite the summary in 4–5 lines to reflect this RoleColor.
        
        """
    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a supportive, calm, and non-judgmental assistant. "
                    "Provide clear, professional responses. "
                ),
            },
            {
                "role": "user",
                "content": prompt,
            },
        ],
        temperature=0.2,
        max_tokens=512,
    )

    model_response = response.choices[0].message.content
    return model_response
