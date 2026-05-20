"""
ai_engine.py
------------
Handles all communication with the Groq LLM API.
Builds the prompt and returns a structured research report.
"""

import os
from groq import Groq
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


def get_groq_client() -> Groq:
    """Initialize and return a Groq client using the API key from .env"""
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise ValueError("GROQ_API_KEY is not set in the .env file.")
    return Groq(api_key=api_key)


def build_prompt(topic: str) -> str:
    """
    Build a detailed prompt that instructs the LLM to generate
    a structured academic-style research report.
    """
    return f"""You are an expert AI research assistant. Generate a comprehensive, well-structured research report on the following topic:

Topic: {topic}

Your report MUST follow this exact structure:

# Research Report: {topic}

## 1. Executive Summary
(2-3 sentences summarizing the entire report)

## 2. Introduction
(Background and context of the topic — 2 paragraphs)

## 3. Core Concepts & Definitions
(Define key terms and foundational ideas)

## 4. Current State & Key Developments
(Latest trends, breakthroughs, or relevant developments)

## 5. Applications & Use Cases
(Real-world applications with examples)

## 6. Challenges & Limitations
(Known problems, open research questions, or technical barriers)

## 7. Future Directions
(Where this field is heading, emerging opportunities)

## 8. Conclusion
(Final summary and key takeaways)

## 9. References & Further Reading
(List 4-5 credible sources or research papers — format: Author(s), Title, Year)

---
Guidelines:
- Be factual, detailed, and academic in tone
- Use clear and professional language
- Each section should have sufficient depth (3-5 sentences minimum)
- Total report length: approximately 700-1000 words
"""


def generate_report(topic: str) -> dict:
    """
    Main function: sends the prompt to Groq and returns the generated report.

    Returns:
        dict with keys: 'topic', 'report', 'model', 'tokens_used'
    """
    client = get_groq_client()
    model = os.getenv("GROQ_MODEL", "llama3-8b-8192")

    prompt = build_prompt(topic)

    # Call the Groq Chat Completions API
    response = client.chat.completions.create(
        model=model,
        messages=[
            {
                "role": "system",
                "content": "You are an expert research assistant that writes detailed, accurate, and well-structured research reports.",
            },
            {
                "role": "user",
                "content": prompt,
            },
        ],
        temperature=0.7,       # Balanced creativity vs. factuality
        max_tokens=2048,       # Enough for a full report
    )

    report_text = response.choices[0].message.content
    tokens_used = response.usage.total_tokens

    return {
        "topic": topic,
        "report": report_text,
        "model": model,
        "tokens_used": tokens_used,
    }
