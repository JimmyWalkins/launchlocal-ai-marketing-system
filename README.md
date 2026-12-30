# Launch Local AI Marketing Agency Autopilot

Automated AI-powered marketing agency system for local businesses.

## Features
- **Lead Generator Integration**: Import or generate leads from your existing lead gen tools/CSV.
- **Auto Cold Contact & Responder**: Personalized cold outreach via Email (SendGrid/Twilio) and SMS (Twilio). AI-powered auto-responder for replies.
- **AI Asset Preview Agent**: Automatically generates website mockups, ad creative previews, and local SEO reports for potential customers.
- **Paid Customer Autopilot**: Once converted, automatically:
  - Builds and deploys websites (static sites to Vercel/GitHub Pages or custom)
  - Sets up and manages Google Ads and Facebook/Meta Ads campaigns
  - Performs local SEO optimization (GBP updates, citations, keyword tracking)

## Architecture
1. **Lead Ingestion** → CRM-like SQLite/Postgres store
2. **AI Personalization Agent** → Research lead + generate personalized email/SMS + asset previews
3. **Outreach Engine** → Rate-limited sending with compliance (CAN-SPAM, TCPA)
4. **Response Handler** → AI classifies replies and responds or escalates
5. **Conversion Trigger** → On payment (Stripe webhook) → Launch full service automation
6. **Autopilot Workers** → Website builder, Ads API clients, SEO tasks

## Tech Stack
- Python 3.11+
- FastAPI for API/dashboard
- Twilio for SMS/Email
- SendGrid for email
- OpenAI/Anthropic/Grok API for AI agents
- Google Ads API / Meta Ads API
- Vercel for website deploys
- SQLite for local CRM (upgradeable to Postgres)

## Setup
1. Clone repo
2. `pip install -r requirements.txt`
3. Copy `.env.example` to `.env` and fill API keys
4. `python main.py` or `uvicorn app:app`

## Important Legal Notes
- Obtain consent for SMS (TCPA)
- Include unsubscribe in emails (CAN-SPAM)
- Only contact leads you have legitimate interest/permission for
- Ads APIs require proper OAuth and account access

## Next Steps
- Integrate your specific lead generator
- Add Stripe for payments
- Deploy dashboard to Vercel
- Expand AI agents with more tools

Built for Launch Local 661.