import requests
import json
from app.config import Config

def generate_from_llm(prompt: str):
    # Setup Headers untuk Groq
    headers = {
        "Authorization": f"Bearer {Config.LLM_TOKEN}",
        "Content-Type": "application/json"
    }

    # Setup Payload sesuai standar Llama-3.3-70b di Groq
    payload = {
        "model": "llama-3.3-70b-versatile",
        "messages": [
            {
                "role": "system",
                "content": "You are a helpful assistant that outputs only valid JSON."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        "response_format": {"type": "json_object"},
        "temperature": 0.7
    }

    response = requests.post(
        Config.BASE_URL, 
        headers=headers,
        json=payload
    )

    if response.status_code != 200:
        raise Exception(f"Groq API Error: {response.text}")

    return response.json()