"""Humanization Schemas"""

from pydantic import BaseModel, Field
from typing import Optional, Dict, Any

class HumanizeRequest(BaseModel):
    """Request to humanize text"""
    text: str = Field(..., min_length=10, max_length=50000, description="Text to humanize")
    level: str = Field(default="medium", description="Humanization level: light, medium, aggressive")
    domain: str = Field(default="general", description="Academic domain")
    language: str = Field(default="fr", description="Language: fr, en, etc.")
    options: Optional[Dict[str, Any]] = Field(default=None, description="Additional options")

class HumanizeResponse(BaseModel):
    """Response with humanized text"""
    humanized: str = Field(..., description="Humanized text")
    original: str = Field(..., description="Original text")
    stats: Dict[str, Any] = Field(..., description="Statistics")
    ai_scores: Dict[str, int] = Field(..., description="AI detection scores")
    processing_time: float = Field(..., description="Processing time in seconds")
