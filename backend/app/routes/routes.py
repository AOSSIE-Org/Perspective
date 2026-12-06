"""
routes.py
---------
Defines the FastAPI API routes for the Perspective application, exposing endpoints
for bias detection, article processing, and chat-based querying over stored RAG data.

Endpoints:
    GET /
        Health check endpoint confirming the API is live.

    POST /bias
        Accepts a URL, scrapes and processes the article content, and runs bias detection
        to return a bias score and related insights.

    POST /process
        Accepts a URL, scrapes and processes the article content, then executes the
        LangGraph workflow for sentiment analysis, fact-checking, perspective generation,
        and final result assembly.

    POST /chat
        Accepts a user query, searches stored vector data in Pinecone, and queries an LLM
        to produce a contextual answer.

Core Components:
    - run_scraper_pipeline: Extracts and cleans article text, then identifies keywords.
    - run_langgraph_workflow: Executes the LangGraph pipeline for deep content analysis.
    - check_bias: Scores and analyzes potential bias in article content.
    - search_pinecone: Retrieves relevant RAG data for a given query.
    - ask_llm: Generates a natural language answer using retrieved context.
"""


from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.modules.scraper.safe_fetch import UnsafeURLError, validate_public_url
from app.modules.pipeline import run_scraper_pipeline
from app.modules.pipeline import run_langgraph_workflow
from app.modules.bias_detection.check_bias import check_bias
from app.modules.chat.get_rag_data import search_pinecone
from app.modules.chat.llm_processing import ask_llm
from app.logging.logging_config import setup_logger
from app.utils.generate_chunk_id import generate_id
import asyncio
import json

logger = setup_logger(__name__)

router = APIRouter()


class URlRequest(BaseModel):
    url: str


class ChatQuery(BaseModel):
    message: str
    article_id: str | None = None


@router.get("/")
async def home():
    return {"message": "Perspective API is live!"}


async def require_public_url(url: str) -> None:
    """Reject URLs that are not public http(s) pages before any scraping starts."""
    try:
        await asyncio.to_thread(validate_public_url, url)
    except UnsafeURLError as e:
        raise HTTPException(status_code=400, detail=str(e)) from e


@router.post("/bias")
async def bias_detection(request: URlRequest):
    await require_public_url(request.url)
    content = await asyncio.to_thread(run_scraper_pipeline, (request.url))
    bias_score = await asyncio.to_thread(check_bias, (content))
    logger.info(f"Bias detection result: {bias_score}")
    return bias_score


@router.post("/process")
async def run_pipelines(request: URlRequest):
    await require_public_url(request.url)
    article_text = await asyncio.to_thread(run_scraper_pipeline, (request.url))
    logger.debug(f"Scraper output: {json.dumps(article_text, indent=2, ensure_ascii=False)}")
    data = await asyncio.to_thread(run_langgraph_workflow, (article_text))
    cleaned_text = data.get("cleaned_text")
    if data.get("status") == "success" and cleaned_text:
        return {**data, "article_id": generate_id(cleaned_text)}
    return data


@router.post("/chat")
async def answer_query(request: ChatQuery):
    query = request.message
    results = search_pinecone(query, article_id=request.article_id)
    answer = ask_llm(query, results, require_evidence=request.article_id is not None)
    logger.info(f"Chat answer generated: {answer}")

    return {"answer": answer}
