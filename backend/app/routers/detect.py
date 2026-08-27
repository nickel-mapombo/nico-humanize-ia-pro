"""AI Detection Endpoints"""

from fastapi import APIRouter, HTTPException
from app.schemas.detect import DetectRequest, DetectResponse
from app.services.detector import DetectorService
import logging

logger = logging.getLogger(__name__)
router = APIRouter()

detector_service = DetectorService()

@router.post("/detect", response_model=DetectResponse)
async def detect_ai_content(request: DetectRequest):
    """Detect AI-generated patterns in text
    
    Parameters:
    - text: Text to analyze
    - language: Language code
    """
    try:
        result = await detector_service.detect(
            text=request.text,
            language=request.language
        )
        return result
    except Exception as e:
        logger.error(f"Detection error: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/detect/multi-tool")
async def detect_multi_tool(text: str):
    """Detect AI content using multiple tools"""
    try:
        result = await detector_service.detect_multi_tool(text)
        return result
    except Exception as e:
        logger.error(f"Multi-tool detection error: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))
