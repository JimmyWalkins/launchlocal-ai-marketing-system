"""Email and SMS outreach with Twilio / SendGrid."""
import os
from twilio.rest import Client
from sendgrid import SendGridAPIClient
from sendgrid.helpers.mail import Mail
from dotenv import load_dotenv

load_dotenv()

def send_sms(to_phone: str, body: str):
    client = Client(os.getenv("TWILIO_ACCOUNT_SID"), os.getenv("TWILIO_AUTH_TOKEN"))
    message = client.messages.create(
        body=body,
        from_=os.getenv("TWILIO_PHONE_NUMBER"),
        to=to_phone
    )
    return message.sid

def send_email(to_email: str, subject: str, html_content: str):
    message = Mail(
        from_email=os.getenv("FROM_EMAIL"),
        to_emails=to_email,
        subject=subject,
        html_content=html_content
    )
    sg = SendGridAPIClient(os.getenv("SENDGRID_API_KEY"))
    response = sg.send(message)
    return response.status_code

def auto_responder(incoming_message: str, lead_context: dict) -> str:
    """AI auto-responder for replies."""
    # Integrate with ai_agent.py
    from ai_agent import client
    prompt = f"Lead context: {lead_context}\nIncoming: {incoming_message}\nGenerate helpful, professional reply that moves toward booking a call or conversion. Keep under 100 words."
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content
