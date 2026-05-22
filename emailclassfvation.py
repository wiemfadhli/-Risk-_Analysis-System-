import requests

def classify_email_agent(email_text):

    prompt = f"""
You are an EMAIL AI AGENT.

Your job is to detect only WORK / INTERVIEW / SYSTEM emails.

Categories:
- interview_email
- job_offer_email
- system_notification
- other_work_email

DO NOT classify personal messages.

Email:
{email_text}

Return ONLY one category name.
"""

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "llama3",
            "prompt": prompt,
            "stream": False
        }
    )

    result = response.json()["response"].strip()

    return result