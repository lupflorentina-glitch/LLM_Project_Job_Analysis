# core/ai_client.py

from groq import Groq
import instructor


def create_groq_client(api_key: str):
    return instructor.from_groq(
        Groq(api_key=api_key),
        mode=instructor.Mode.TOOLS
    )