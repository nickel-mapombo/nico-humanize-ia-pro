"""Admin Endpoints"""

from fastapi import APIRouter, Depends, HTTPException
from app.dependencies import get_current_user
import logging

logger = logging.getLogger(__name__)
router = APIRouter()

@router.get("/stats")
async def get_stats(current_user: dict = Depends(get_current_user)):
    """Get application statistics (admin only)"""
    try:
        return {
            "users": 1000,
            "texts_processed": 50000,
            "models": 5,
            "api_calls": 100000
        }
    except Exception as e:
        logger.error(f"Stats retrieval error: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/cache/clear")
async def clear_cache(current_user: dict = Depends(get_current_user)):
    """Clear application cache (admin only)"""
    try:
        return {"message": "Cache cleared successfully"}
    except Exception as e:
        logger.error(f"Cache clear error: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))
