import requests

OLLAMA_URL = "http://ollama:11434/api/generate"

def ask_granite(question, race_state):

    prompt = f"""
You are an F1 race analyst.

Use ONLY the data provided below.

Do not invent drivers.
Do not use outside knowledge.
If the answer is not present, say "Data not available".

Race State:

{race_state}

Question:
{question}

Answer using only Race State.
"""

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": "granite3.3:2b",
            "prompt": prompt,
            "stream": False
        }
    )

    return response.json()["response"]
