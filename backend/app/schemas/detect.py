"""AI Detection Schemas"""

from pydantic import BaseModel, Field
from typing import Dict, List, Any

class DetectRequest(BaseModel):
    """Request to detect AI patterns"""
    text: str = Field(..., min_length=10, description="Text to analyze")
    language: str = Field(default="fr", description="Language")

class PatternInfo(BaseModel):
    """Information about detected pattern"""
    text: str = Field(..., description="Pattern text")
    severity: str = Field(..., description="Severity: low, medium, high")
    suggestions: List[str] = Field(default=[], description="Suggestions to fix")

class DetectResponse(BaseModel):
    """Response with detection results"""
    patterns: List[PatternInfo] = Field(..., description="Detected patterns")
    ai_score: float = Field(..., description="Overall AI detection score 0-100")
    is_ai_generated: bool = Field(..., description="Whether text is likely AI-generated")
