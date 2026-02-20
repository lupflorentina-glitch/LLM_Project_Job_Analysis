# core/config.py

import os
from dotenv import load_dotenv


def get_api_key() -> str:
    load_dotenv()
    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise RuntimeError("Missing GROQ_API_KEY")

    return api_key