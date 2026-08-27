"""Humanization Endpoints"""

from fastapi import APIRouter, HTTPException, BackgroundTasks
from app.schemas.humanize import HumanizeRequest, HumanizeResponse
from app.services.humanizer import HumanizerService
import logging

logger = logging.getLogger(__name__)
router = APIRouter()

humanizer_service = HumanizerService()

@router.post("/humanize", response_model=HumanizeResponse)
async def humanize_text(request: HumanizeRequest, background_tasks: BackgroundTasks):
    """Humanize AI-generated text
    
    Parameters:
    - text: Text to humanize
    - level: light, medium, aggressive
    - domain: Academic domain
    - language: Language code (fr, en, etc.)
    """
    try:
        result = await humanizer_service.humanize(
            text=request.text,
            level=request.level,
            domain=request.domain,
            language=request.language,
            options=request.options
        )
        
        # Log the request in background
        background_tasks.add_task(
            humanizer_service.log_request,
            text=request.text,
            domain=request.domain
        )
        
        return result
    except Exception as e:
        logger.error(f"Humanization error: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/humanize/batch")
async def humanize_batch(texts: list[str]):
    """Humanize multiple texts in batch"""
    try:
        results = await humanizer_service.humanize_batch(texts)
        return {"results": results}
    except Exception as e:
        logger.error(f"Batch humanization error: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))
