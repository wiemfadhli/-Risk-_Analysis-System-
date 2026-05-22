import requests
import smtplib
from email.mime.text import MIMEText

# Prompt for AI
msg = """
Write a professional email for a software engineer job interview.
Mention Python, Docker, AWS, and Machine Learning experience.
"""

# Generate email using Ollama
response = requests.post(
    "http://localhost:11434/api/generate",
    json={
        "model": "llama3",
        "prompt": msg,
        "stream": False
    }
)

# Extract AI response
email_body = response.json()["response"]

print("Generated Email:\n")
print(email_body)

# Send Email
sender_email = "wiemfadhli1@gmail.com"
receiver_email = "wiem.fadhli@ensi-uma.tn"
app_password = "jpzt yqeb hjyg buof"

message = MIMEText(email_body)
message["Subject"] = "Interview Application"
message["From"] = sender_email
message["To"] = receiver_email

with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
    server.login(sender_email, app_password)
    server.send_message(message)

print("Email sent successfully!")