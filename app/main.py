"""
FastAPI application entry point.

- Init FastAPI app
- Create db tables on startup
- Configures middleware and exception handlers
- Register API routes

"""

import logging
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database import engine, Base
from app.models import Summary


# Logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)


#Lifespan Context Manager (statrup/shutdown events)
@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Manage app lifecycle events.
    
    Startup:
    1.On startup, create database tables if they don't exist.
    2. Logs successful startup.

    Shutdown:
    1. Clean up resources if needed.

    """

    # Startup
    logger.info("Starting up the FastAPI application...")
    try:
        Base.metadata.create_all(bind=engine)
        logger.info("Database tables created successfully.")
    except Exception as e:
        logger.error(f"Error creating database tables: {e}")
        raise
    yield
    # Shutdown
    logger.info("Shutting down the FastAPI application...")

# FastAPI App Instance
app = FastAPI(
    title="LLM Text Summarization API",
    description="API for generating structured text summaries using LLMs.",
    version="1.0.0",
    lifespan=lifespan,
    docs_url="/docs",
    redoc_url="/redoc"
)


# Middleware Config

# CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Adjust as needed for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Health Check Endpoint
@app.get("/health", tags=["System"])
async def health_check():
    """
    Health check endpoint to verify that the API is running.
    """
    return {"status": "ok"} 

# Root endpoint
@app.get("/", tags=["System"])
async def root():
    """
    API root with basic info
    """

    return {
        "message": "LLM Text Summarization API",
        "docs": "/docs",
        "health": "/health"
    }

# Route Reg

#ImportantL Import and incl routes 
#from app.routers import summarize
# app.include_router(summarize.router)