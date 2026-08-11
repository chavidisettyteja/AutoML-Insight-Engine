import os

from pathlib import Path

from dotenv import load_dotenv

from groq import Groq


BASE_DIR = Path(__file__).resolve().parents[2]

ENV_FILE = BASE_DIR / ".env"

load_dotenv(ENV_FILE)


api_key = os.getenv("GROQ_API_KEY")


if not api_key:
    raise ValueError(
        f"GROQ_API_KEY not found. "
        f"Expected .env at: {ENV_FILE}"
    )


client = Groq(
    api_key=api_key
)


def ask_llm(prompt):

    response = client.chat.completions.create(

        model="llama-3.3-70b-versatile",

        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],

        temperature=0
    )

    return response.choices[0].message.content