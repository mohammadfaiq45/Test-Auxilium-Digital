from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import List, Optional
from dotenv import load_dotenv
from openai import OpenAI
import os
import json

load_dotenv()
client = OpenAI(api_key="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") 

app = FastAPI(title="LLM Book Recommendation API")


# --- Data Models ---
class Book(BaseModel):
    title: str
    author: Optional[str] = None
    genre: Optional[str] = None
    description: Optional[str] = None


class UserProfile(BaseModel):
    name: Optional[str] = None
    age: Optional[int] = None
    favorite_genres: Optional[List[str]] = None
    interests: Optional[str] = None
    reading_history: Optional[List[Book]] = None


class RecommendRequest(BaseModel):
    model: str
    user_profile: Optional[UserProfile] = None
    catalog: Optional[List[Book]] = None
    k: int = Field(5, ge=1, le=20)


# --- Prompt Builder ---
def build_prompt(data: RecommendRequest):
    profile = data.user_profile

    profile_text = (
        f"Name: {profile.name}\n"
        f"Age: {profile.age}\n"
        f"Favorite Genres: {profile.favorite_genres}\n"
        f"Interests: {profile.interests}\n"
        f"Reading History: {[b.title for b in (profile.reading_history or [])]}"
        if profile else "No profile provided."
    )

    if data.catalog:
        catalog_text = "\n".join([f"{i+1}. {b.title} — {b.author}" for i, b in enumerate(data.catalog)])
    else:
        catalog_text = "NO_CATALOG"

    return f"""
You are a highly skilled Book Recommendation Engine.

User Profile:
{profile_text}

Catalog:
{catalog_text}

Task Rules:
1) Recommend exactly {data.k} books
2) If catalog exists → choose only from that catalog
3) Output must be STRICT JSON only:

{{
  "recommendations": [
    {{
      "title": "string",
      "author": "string",
      "genre": "string",
      "reason": "short justification for match",
      "source": "catalog" or "external"
    }}
  ]
}}
"""


# --- POST Endpoint ---
@app.post("/recommend")
async def recommend(req: RecommendRequest):
    try:
        prompt = build_prompt(req)

        response = client.chat.completions.create(
            model=req.model,
            messages=[
                {"role": "system", "content": "Return only JSON."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7
        )

        content = response.choices[0].message.content.strip()

        # Try to parse JSON
        try:
            result = json.loads(content)
        except Exception:
            # Fallback: attempt to extract JSON part only
            first = content.find("{")
            last = content.rfind("}")
            if first == -1 or last == -1:
                raise ValueError("Invalid JSON from LLM")
            result = json.loads(content[first:last+1])

        return {
            "model_used": req.model,
            "result": result
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/")
async def root():
    return {"status": "API running successfully!"}
