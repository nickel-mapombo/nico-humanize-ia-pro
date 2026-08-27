"""AI Patterns Endpoints"""

from fastapi import APIRouter, HTTPException
from app.schemas.patterns import PatternResponse
from app.services.pattern_manager import PatternManager
import logging

logger = logging.getLogger(__name__)
router = APIRouter()

pattern_manager = PatternManager()

@router.get("/patterns", response_model=PatternResponse)
async def get_patterns(language: str = "fr"):
    """Get AI patterns for a language
    
    Parameters:
    - language: Language code (fr, en, etc.)
    """
    try:
        result = await pattern_manager.get_patterns(language)
        return result
    except Exception as e:
        logger.error(f"Pattern retrieval error: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/patterns/add")
async def add_pattern(language: str, pattern: str, category: str):
    """Add new AI pattern (admin only)"""
    try:
        result = await pattern_manager.add_pattern(
            language=language,
            pattern=pattern,
            category=category
        )
        return result
    except Exception as e:
        logger.error(f"Pattern addition error: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))
