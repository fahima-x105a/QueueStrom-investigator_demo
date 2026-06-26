from fastapi import FastAPI, HTTPException

from schemas import TicketRequest, TicketResponse, HealthResponse
from analyzer import analyze_ticket

app = FastAPI(
    title="QueueStorm Investigator API",
    version="1.0.0",
    description="AI Copilot for Fintech Support Investigation"
)


@app.get("/health", response_model=HealthResponse)
def health():
    return {"status": "ok"}


@app.post("/analyze-ticket", response_model=TicketResponse)
def analyze(ticket: TicketRequest):
    try:
        return analyze_ticket(ticket)
    except ValueError as e:
        raise HTTPException(status_code=422, detail=str(e))
    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Internal server error"
        )