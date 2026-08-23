import os
import json
from google import genai
from google.genai import types
from pydantic import BaseModel, Field

class SocialMediaAnalysis(BaseModel):
    score: int = Field(..., description="Engagement potential score from 1 to 10")
    sentiment: str = Field(..., description="Sentiment of the post (Positive, Neutral, or Negative)")
    strengths: list[str] = Field(..., description="List of key strengths of the draft")
    recommendations: list[str] = Field(..., description="List of actionable recommendations to improve engagement")
    optimized_post: str = Field(..., description="Optimized, ready-to-publish rewrite of the post")

def analyze_post(post_text, api_key=None):
    """
    Analyzes the post text using Gemini LLM (via new google-genai SDK) 
    and returns a structured engagement analysis dictionary.
    """
    api_key = api_key or os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("GEMINI_API_KEY is not set. Please provide a valid Gemini API Key.")

    client = genai.Client(api_key=api_key)
    
    try:
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=f"Please analyze this post draft:\n\n{post_text}",
            config=types.GenerateContentConfig(
                system_instruction=(
                    "You are an expert social media manager and engagement optimizer. "
                    "Analyze the draft post and return structured suggestions matching the requested schema."
                ),
                response_mime_type="application/json",
                response_schema=SocialMediaAnalysis,
            ),
        )
        
        # Parse the JSON response
        result = json.loads(response.text.strip())
        return result
    except Exception as e:
        raise RuntimeError(f"AI analysis failed: {str(e)}")
