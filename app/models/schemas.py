from pydantic import BaseModel
from typing import List, Optional

class GenerationRequest(BaseModel):
    topic: str
    industry: str
    tone: str
    audience: str
    goal: str
    keywords: List[str] = []
    cta: Optional[str] = ""
    model: Optional[str] = "gemini-2.0-flash"
    temperature: Optional[float] = 0.7
    max_tokens: Optional[int] = 1000

class PlatformResponse(BaseModel):
    linkedin: str
    twitter: str
    instagram: str
    facebook: str
