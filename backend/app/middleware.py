"""Application Middleware"""

import time
import logging
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

logger = logging.getLogger(__name__)

def setup_middleware(app: FastAPI):
    """Setup custom middleware"""
    
    @app.middleware("http")
    async def log_requests(request: Request, call_next):
        """Log all requests and responses"""
        start_time = time.time()
        
        try:
            response = await call_next(request)
        except Exception as exc:
            logger.error(f"Request error: {str(exc)}")
            return JSONResponse(
                status_code=500,
                content={"detail": "Internal server error"}
            )
        
        process_time = time.time() - start_time
        logger.info(
            f"{request.method} {request.url.path} - "
            f"Status: {response.status_code} - "
            f"Time: {process_time:.3f}s"
        )
        
        response.headers["X-Process-Time"] = str(process_time)
        return response
