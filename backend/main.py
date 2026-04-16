from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional
from google import genai 
import json
import os
from dotenv import load_dotenv

load_dotenv()

# Initialize the modern Client
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

app = FastAPI(title="DescribeAI Backend", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# ── Models ─────────────────────────────────────────

class GenerateRequest(BaseModel):
    product_name: str
    category: Optional[str] = ""
    features: str
    audience: Optional[str] = ""
    tone: str = "Professional"

class DescriptionVariation(BaseModel):
    tone: str
    description: str

class GenerateResponse(BaseModel):
    variations: list[DescriptionVariation]

# ── Prompt Builder ─────────────────────────────────

def build_prompt(req: GenerateRequest) -> str:
    audience_line = f"Target audience: {req.audience}" if req.audience else ""
    category_line = f"Category: {req.category}" if req.category else ""

    return f"""
You are an expert e-commerce copywriter.
Generate exactly 3 product description variations.

Product: {req.product_name}
{category_line}
Features: {req.features}
{audience_line}
Tone: {req.tone}

Rules:
- Variation 1: {req.tone}
- Variation 2: SEO-Optimised
- Variation 3: Short & Punchy (1–2 sentences)
- Do NOT use bullet points
- Write naturally and persuasively

Return ONLY valid JSON (no text, no explanation):
{{
  "variations": [
    {{"tone": "{req.tone}", "description": "..."}},
    {{"tone": "SEO-Optimised", "description": "..."}},
    {{"tone": "Short & Punchy", "description": "..."}}
  ]
}}
"""

# ── Routes ─────────────────────────────────────────

@app.get("/")
def root():
    return {"status": "running"}

@app.post("/generate", response_model=GenerateResponse)
def generate(req: GenerateRequest):
    if not req.product_name.strip() or not req.features.strip():
        raise HTTPException(status_code=422, detail="Missing required fields")

    prompt = build_prompt(req)

    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )
        raw = response.text.strip()

        # Clean markdown if Gemini wraps JSON
        if raw.startswith("```"):
            raw = raw.split("```")[1]
            if raw.startswith("json"):
                raw = raw[4:]
        raw = raw.strip()

        data = json.loads(raw)
        return GenerateResponse(**data)

    except json.JSONDecodeError as e:
        raise HTTPException(status_code=500, detail=f"JSON parse error: {str(e)}")
    except Exception as e:
        # Catching SDK-specific errors or connection issues
        raise HTTPException(status_code=500, detail=f"AI Service Error: {str(e)}")
    
    