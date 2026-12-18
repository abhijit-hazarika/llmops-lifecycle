import time
import logging

from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from threading import Lock

from model import generate_response, MODEL_NAME

from monitoring import (
    log_metrics,
    log_failure,
    log_feedback,
    close_monitoring
)

logger = logging.getLogger(__name__)

@asynccontextmanager
async def lifespan(app: FastAPI):
    yield
    close_monitoring()


app = FastAPI(
    title="LLMOps Mental Health Support Assistant",
    description="Educational AI-powered supportive messaging application",
    version="1.0.0",
    lifespan=lifespan
)

inference_lock = Lock()


class PromptRequest(BaseModel):

    prompt: str = Field(
        min_length=1,
        max_length=2000
    )

    max_new_tokens: int = Field(
        default=150,
        ge=10,
        le=300
    )

    temperature: float = Field(
        default=0.7,
        ge=0.1,
        le=1.5
    )


class FeedbackRequest(BaseModel):

    rating: int = Field(
        ge=1,
        le=5
    )


@app.get("/")
def home():

    return {
        "application": "LLMOps Support Assistant",
        "status": "running",
        "model": MODEL_NAME,
        "swagger": "/docs"
    }


@app.get("/health")
def health_check():

    return {
        "status": "healthy",
        "model": MODEL_NAME
    }


@app.post("/generate")
def generate(request: PromptRequest):

    start_time = time.perf_counter()

    if not request.prompt.strip():
        raise HTTPException(
            status_code=400,
            detail="Prompt cannot be empty"
        )

    try:

        with inference_lock:

            result = generate_response(
                prompt=request.prompt,
                max_new_tokens=request.max_new_tokens,
                temperature=request.temperature
            )

        request_latency = round(
            time.perf_counter() - start_time, 3
        )

    except Exception:

        request_latency = round(
            time.perf_counter() - start_time, 3
        )

        try:
            log_failure(request_latency)
        except Exception:
            logger.warning("Failure metric logging failed")

        raise HTTPException(
            status_code=500,
            detail="Response generation failed"
        )

    try:
        log_metrics(result, request_latency)
    except Exception:
        logger.warning("Monitoring metric logging failed")

    result["request_latency_seconds"] = request_latency

    return result


@app.post("/feedback")
def feedback(request: FeedbackRequest):

    try:
        log_feedback(request.rating)
    except Exception:
        raise HTTPException(
            status_code=503,
            detail="Feedback monitoring unavailable"
        )

    return {
        "status": "success",
        "message": "Feedback recorded",
        "rating": request.rating
    }