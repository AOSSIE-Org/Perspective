"""
llm_processing.py
-----------------
Handles Large Language Model (LLM) interactions for context-based question answering.

This module:
    - Connects to the Groq API using credentials from environment variables.
    - Builds a context string from retrieved documents.
    - Sends user questions along with context to the LLM.
    - Returns generated answers.

Functions:
    build_context(docs: list[dict]) -> str:
        Extracts relevant fields (explanation or reasoning) from document
        metadata and combines them into a single context string.

    ask_llm(question, docs, *, require_evidence=False):
        Builds context and returns the model's answer. When evidence is required,
        an empty context returns a fallback before calling the model.

Environment Variables:
    GROQ_API_KEY (str): API key for authenticating with Groq.
"""


import os
from groq import Groq
from dotenv import load_dotenv
from app.logging.logging_config import setup_logger
from app.config import CHAT_MODEL

logger = setup_logger(__name__)

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))


def _evidence_text(metadata):
    if isinstance(metadata, dict):
        for field in ("explanation", "reasoning"):
            text = metadata.get(field)
            if isinstance(text, str) and text.strip():
                return text
    return ""


def build_context(docs):
    return "\n".join(_evidence_text(doc.get("metadata")) for doc in docs)


def ask_llm(question, docs, *, require_evidence: bool = False):
    context = build_context(docs)
    if require_evidence and not context.strip():
        return "I couldn't find enough evidence to answer about this article."
    logger.debug(f"Generated context for LLM:\n{context}")
    prompt = f"""You are an assistant that answers based on context.

Context:
{context}

Question:
{question}
"""

    response = client.chat.completions.create(
        model=CHAT_MODEL,
        messages=[
            {"role": "system", "content": "Use only the context to answer."},
            {"role": "user", "content": prompt},
        ],
    )
    logger.info("LLM response retrieved successfully.")
    return response.choices[0].message.content
