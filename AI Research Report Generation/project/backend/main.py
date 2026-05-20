"""
main.py
-------
FastAPI backend server for the AI Research Report Generator.
Exposes a single endpoint: POST /generate
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
import uvicorn

from ai_engine import generate_report

# App Setup

app = FastAPI(
    title="AI Research Report Generator",
    description="Generate detailed AI-powered research reports using Groq LLM.",
    version="1.0.0",
)

# Allow requests from Streamlit frontend (CORS)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # In production, replace * with your frontend URL
    allow_methods=["*"],
    allow_headers=["*"],
)


# Request & Response Models

class ReportRequest(BaseModel):
    """Schema for the incoming POST /generate request body."""
    topic: str = Field(
        ...,
        min_length=3,
        max_length=300,
        description="The research topic to generate a report about.",
        example="Transformer models in Natural Language Processing",
    )


class ReportResponse(BaseModel):
    """Schema for the JSON response returned to the frontend."""
    success: bool
    topic: str
    report: str
    model: str
    tokens_used: int
    message: str


# Routes

@app.get("/")
def root():
    """Health check endpoint."""
    return {"status": "ok", "message": "AI Research Report Generator API is running."}


@app.get("/health")
def health():
    """Detailed health check."""
    return {"status": "healthy", "version": "1.0.0"}


@app.post("/generate", response_model=ReportResponse)
def generate(request: ReportRequest):
    """
    Generate a detailed research report for the given topic.

    - Receives a research topic from the frontend
    - Sends a structured prompt to the Groq LLM
    - Returns the generated report as JSON
    """
    topic = request.topic.strip()

    if not topic:
        raise HTTPException(status_code=400, detail="Topic cannot be empty.")

    try:
        result = generate_report(topic)

        return ReportResponse(
            success=True,
            topic=result["topic"],
            report=result["report"],
            model=result["model"],
            tokens_used=result["tokens_used"],
            message="Report generated successfully.",
        )

    except ValueError as e:
        # Missing API key or config issue
        raise HTTPException(status_code=500, detail=str(e))

    except Exception as e:
        # Unexpected errors (network issues, API errors, etc.)
        raise HTTPException(
            status_code=500,
            detail=f"Failed to generate report: {str(e)}",
        )


# Entry Point

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
