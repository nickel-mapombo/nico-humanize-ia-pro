"""AI Patterns Schemas"""

from pydantic import BaseModel, Field
from typing import List

class PatternInfo(BaseModel):
    """AI Pattern Information"""
    pattern: str = Field(..., description="Pattern text")
    severity: str = Field(..., description="Severity level")
    category: str = Field(..., description="Pattern category")
    suggestion: str = Field(..., description="How to fix")

class PatternResponse(BaseModel):
    """Response with patterns for a language"""
    language: str = Field(..., description="Language code")
    patterns: List[PatternInfo] = Field(..., description="List of patterns")
    total_count: int = Field(..., description="Total number of patterns")
