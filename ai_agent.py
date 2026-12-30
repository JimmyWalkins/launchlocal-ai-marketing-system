"""AI Agent for lead research, personalization, and asset preview generation."""
import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def generate_personalized_outreach(lead: dict) -> dict:
    """Generate personalized email and SMS content."""
    prompt = f"""
You are a marketing agency AI for local businesses.
Lead: {lead}
Generate:
1. Personalized cold email subject and body (HTML friendly, include unsubscribe)
2. Short SMS message (<160 chars)
3. Description of website mockup to generate for preview
4. Key local SEO recommendations for their business
Return as JSON.
"""
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        response_format={"type": "json_object"}
    )
    return response.choices[0].message.content

def generate_asset_preview_prompt(lead: dict, asset_type: str = "website") -> str:
    """Return a detailed image generation prompt for mockups."""
    return f"Professional modern website homepage mockup for {lead.get('business', 'local business')} in {lead.get('location', 'their city')}. Clean design, mobile responsive, call-to-action buttons, local photos style. High quality UI screenshot."

# For actual image generation, integrate with your image gen tool or DALL-E / Flux / etc.
# In this system, call your preferred image API and attach to outreach.
