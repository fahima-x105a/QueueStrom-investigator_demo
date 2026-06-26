# QueueStorm Investigator

AI Copilot for Fintech Support Investigation built with FastAPI.

## Features

- Analyze fintech support tickets
- Classify complaint type
- Match relevant transaction
- Generate agent summary
- Recommend next action
- Generate customer reply

## API Endpoints

### GET /health

Returns API health status.

### POST /analyze-ticket

Analyzes a customer support ticket and returns investigation results.

## Setup

```bash
pip install -r requirements.txt
```

## Run

```bash
uvicorn main:app --reload
```

API:

```
http://127.0.0.1:8000/docs
```

## AI / Model Usage

This project uses a simple rule-based classifier to identify complaint categories from customer text. No external LLM is required.

## Safety Logic

- Never exposes sensitive customer information.
- Requires human review for high-risk fraud cases.
- Uses confidence scores and reason codes.
- Returns deterministic responses.

## Limitations

- Rule-based classification only.
- English keyword matching.
- No real payment gateway integration.
- No database persistence.