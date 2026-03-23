from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
from fastapi.requests import Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from pydantic import BaseModel
from jose import jwt
from supabase import create_client, Client
from typing import Optional
import os
import logging
from logging.config import dictConfig
from config import settings
from database import supabase_url, supabase_key
from auth import authenticate_user, get_current_user
from routes import User, Todo

# Logging configuration
dictConfig({
    'version': 1,
    'formatters': {
        'default': {
            'format': '[%(asctime)s] %(levelname)s in %(module)s: %(message)s',
        }
    },
    'handlers': {
        'console': {
            'class': 'logging.StreamHandler',
            'stream': 'ext://sys.stdout',
            'formatter': 'default'
        }
    },
    'root': {
        'level': 'DEBUG',
        'handlers': ['console']
    }
})

# Initialize logger
logger = logging.getLogger(__name__)

# Initialize Supabase client
supabase: Client = create_client(supabase_url, supabase_key)

# Initialize FastAPI app
app = FastAPI(
    title=settings.app_name,
    description=settings.description,
    version="1.0.0",
    contact={
        "name": "API Support",
        "email": "support@example.com",
    },
)

# CORS configuration
origins = [
    "http://localhost:8000",
    "https://example.com",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# JWT authentication
security = HTTPBearer()

# Include routes
app.include_router(User.router)
app.include_router(Todo.router)

# Root endpoint
@app.get("/")
async def read_root():
    return {"message": "Welcome to the Todo App API"}

# Health check endpoint
@app.get("/health")
async def read_health():
    return {"status": "ok"}

# Error handler for JWT authentication
@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):
    return JSONResponse(status_code=exc.status_code, content={"error": exc.detail})

# Error handler for internal server errors
@app.exception_handler(Exception)
async def internal_server_error_handler(request: Request, exc: Exception):
    logger.error(f"Internal server error: {exc}")
    return JSONResponse(status_code=500, content={"error": "Internal server error"})

# Startup event handler
@app.on_event("startup")
async def startup_event():
    logger.info("Starting the Todo App API")

# Shutdown event handler
@app.on_event("shutdown")
async def shutdown_event():
    logger.info("Shutting down the Todo App API")