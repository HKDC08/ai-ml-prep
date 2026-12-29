from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(title="AML PREP API", version="0.1.0")

class TransactionInput(BaseModel):
    tx_id: str = Field(..., min_length=1)
    account_id: str = Field(..., min_length=1)
    amount: float = Field(..., gt=0)
    channel: str =  Field(..., pattern="^(wire|ach|card|crypto)$")

class ScoreResponse(BaseModel):
    tx_id: str
    risk_score: float = Field(..., ge=0.0, le=1.0)
    flagged: bool

@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}

@app.post("/score-tx", response_model=ScoreResponse)
def score_tx(payload: TransactionInput) -> ScoreResponse:
    score = 0.85 if payload.amount >= 10000 else 0.15
    return ScoreResponse(tx_id=payload.tx_id, risk_score=score, flagged=score >= 0.7)
