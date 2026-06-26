# QueueStorm Investigator

AI Copilot for Fintech Support Investigation built using **FastAPI** and **Python**.

## Project Overview

QueueStorm Investigator analyzes fintech customer support tickets and automatically:

- Classifies the complaint type.
- Matches the most relevant transaction (if available).
- Verifies available evidence.
- Determines case severity and responsible department.
- Generates an agent summary.
- Recommends the next action.
- Generates a customer-friendly reply.
- Flags high-risk cases for human review.

---

## Project Structure

| File | Purpose |
|------|---------|
| `main.py` | FastAPI application and API endpoints |
| `analyzer.py` | Main investigation workflow |
| `classifier.py` | Rule-based complaint classification |
| `matcher.py` | Finds the most relevant transaction |
| `evidence.py` | Verifies transaction evidence |
| `router.py` | Routes cases to the correct department |
| `response_generator.py` | Generates summaries and customer replies |
| `safety.py` | Human review and safety checks |
| `schemas.py` | Request and response models |

---

## API Endpoints

### GET /health

Checks whether the API is running.

### POST /analyze-ticket

Analyzes a support ticket and returns:

- Complaint category
- Relevant transaction
- Evidence verdict
- Severity
- Department
- Agent summary
- Recommended next action
- Customer reply
- Human review requirement
- Confidence score
- Reason codes

---

## Setup

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
uvicorn main:app --reload
```

Open Swagger UI:

```
http://127.0.0.1:8000/docs
```

---

## AI / Model Usage

This project uses a lightweight **rule-based classifier** to identify complaint types based on customer messages.

No external AI model or API key is required.

---

## Safety Logic

- Detects potentially risky complaints.
- Escalates fraud-related cases for human review.
- Returns confidence scores and reason codes.
- Does not expose sensitive customer information.

---

## Limitations

- Rule-based keyword classification.
- Supports English complaint text.
- No database integration.
- No real payment gateway integration.
- Developed as a hackathon prototype.