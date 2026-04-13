# Illustration Agent

An ADK agent that generates branded illustrations for Cymbal Stadiums using Google Gemini.

## Features
- Corporate Memphis illustration style
- Purple and green color palette
- Deployed as A2A Server on Cloud Run

## Setup
1. Install dependencies: `pip install -r requirements.txt`
2. Configure `.env` with your project details
3. Run: `adk run illustration_agent`

## Deploy
```bash
adk deploy cloud_run \
    --project YOUR_PROJECT \
    --region us-central1 \
    --service_name illustration-agent \
    --a2a \
    illustration_agent
```
