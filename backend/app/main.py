"""FastAPI Application Factory"""

import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.gzip import GZipMiddleware
from fastapi.middleware.trustedhost import TrustedHostMiddleware
from fastapi.responses import JSONResponse

from app.config import settings
from app.middleware import setup_middleware
from app.routers import health, humanize, detect, patterns, admin
from app.database import init_db
from app.ml.model_manager import ModelManager

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Global model manager
model_manager: ModelManager | None = None

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Manage application lifecycle"""
    global model_manager
    
    # Startup
    logger.info("Initializing application...")
    await init_db()
    model_manager = ModelManager()
    await model_manager.load_models()
    logger.info("Application initialized successfully")
    
    yield
    
    # Shutdown
    logger.info("Shutting down application...")
    if model_manager:
        await model_manager.cleanup()
    logger.info("Application shutdown complete")

def create_app() -> FastAPI:
    """Create and configure FastAPI application"""
    
    app = FastAPI(
        title="Nico Humanize.IA Pro",
        description="Plateforme avancée d'humanisation de texte IA",
        version="2.0.0",
        docs_url="/docs" if settings.FASTAPI_DEBUG else None,
        redoc_url="/redoc" if settings.FASTAPI_DEBUG else None,
        openapi_url="/openapi.json" if settings.FASTAPI_DEBUG else None,
        lifespan=lifespan
    )

    # Setup middleware
    setup_middleware(app)
    
    # Add middleware
    app.add_middleware(GZipMiddleware, minimum_size=1000)
    app.add_middleware(
        TrustedHostMiddleware,
        allowed_hosts=settings.CORS_ORIGINS
    )
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.CORS_ORIGINS,
        allow_credentials=settings.CORS_CREDENTIALS,
        allow_methods=settings.CORS_METHODS,
        allow_headers=settings.CORS_HEADERS,
    )

    # Include routers
    app.include_router(health.router, tags=["Health"])
    app.include_router(humanize.router, prefix="/api/v2", tags=["Humanization"])
    app.include_router(detect.router, prefix="/api/v2", tags=["Detection"])
    app.include_router(patterns.router, prefix="/api/v2", tags=["Patterns"])
    app.include_router(admin.router, prefix="/api/v2/admin", tags=["Admin"])

    # Global exception handler
    @app.exception_handler(Exception)
    async def global_exception_handler(request, exc):
        logger.error(f"Unhandled exception: {str(exc)}")
        return JSONResponse(
            status_code=500,
            content={"detail": "Internal server error"},
        )

    return app

# Create application instance
app = create_app()

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
