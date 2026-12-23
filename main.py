from typing import Literal
from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI()

class Ticket(BaseModel):
    id: str
    text: str = Field(min_length=1, max_length=5000)
    channel: Literal["chat", "call", "email"]

class TriageResult(BaseModel):
    ticket_id: str
    category: Literal["payment", "safety", "other"]
    urgent: bool

def triage(ticket: Ticket) -> TriageResult:
    # Your code here
    raise NotImplementedError

@app.post("/triage")
def triage_endpoint(ticket: Ticket) -> TriageResult:
    return triage(ticket)