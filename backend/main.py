"""
main.py
-------
Entry point for the Perspective API backend.

This module initializes the FastAPI application, configures middleware, 
and includes API routes for handling article-related operations.

Key Features:
    - Serves as the main entry point for the Perspective backend.
    - Configures CORS middleware to allow cross-origin requests.
    - Includes article processing routes via FastAPI's router.
    - Can be run directly using uvicorn.

Usage:
    $ uv run main.py

Attributes:
    app (FastAPI): The FastAPI application instance.
"""

from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

import os
import uuid

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as StarletteHTTPException

from app.routes.routes import router as article_router
from app.logging.logging_config import setup_logger
from app.config import CORS_ALLOW_ORIGINS, DEFAULT_PORT, SERVER_HOST

# Setup logger
logger = setup_logger(__name__)

fastapi_app = FastAPI(
    title="Perspective API",
    version="1.0.0",
    description="An API to generate alternative perspectives on biased articles",
)


# 1. Handle HTTP exceptions
@fastapi_app.exception_handler(StarletteHTTPException)
async def http_exception_handler(
    request: Request, exc: StarletteHTTPException
):
    trace_id = uuid.uuid4().hex

    return JSONResponse(
        status_code=exc.status_code,
        content={
            "error": str(exc.detail),
            "code": "HTTP_ERROR",
            "trace_id": trace_id,
        },
        headers=exc.headers,
    )


# 2. Handle request validation errors
@fastapi_app.exception_handler(RequestValidationError)
async def validation_exception_handler(
    request: Request, exc: RequestValidationError
):
    trace_id = uuid.uuid4().hex

    logger.warning(
        "Request validation failed. Trace ID: %s, Errors: %s",
        trace_id,
        exc.errors(),
    )

    return JSONResponse(
        status_code=400,
        content={
            "error": "Request validation failed.",
            "code": "VALIDATION_ERROR",
            "trace_id": trace_id,
        },
    )


# 3. Handle unexpected server errors
@fastapi_app.exception_handler(Exception)
async def general_exception_handler(
    request: Request, exc: Exception
):
    trace_id = uuid.uuid4().hex

    logger.exception(
        "Unhandled exception occurred. Trace ID: %s",
        trace_id,
    )

    return JSONResponse(
        status_code=500,
        content={
            "error": "An unexpected internal server error occurred.",
            "code": "INTERNAL_SERVER_ERROR",
            "trace_id": trace_id,
        },
    )


# Include API routes
fastapi_app.include_router(article_router, prefix="/api", tags=["Articles"])

# Wrap the ASGI application so CORS is applied outside ServerErrorMiddleware.
app = CORSMiddleware(
    app=fastapi_app,
    allow_origins=CORS_ALLOW_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


if __name__ == "__main__":
    import uvicorn

    port = int(os.environ.get("PORT", DEFAULT_PORT))
    logger.info(f"Server is running on http://localhost:{port}")
    uvicorn.run(app, host=SERVER_HOST, port=port)
