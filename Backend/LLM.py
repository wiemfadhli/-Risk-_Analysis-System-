import requests

def analyze_with_llm(text):
    prompt = f"""
You are a contract analysis assistant.

Analyze the following text and provide:
1. Short summary
2. Risk level (Low / Medium / High)
3. Key risks
4. Missing important clauses

Text:
{text}
"""

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "llama3",
            "prompt": prompt,
            "stream": False
        }
    )

    return response.json()["response"]