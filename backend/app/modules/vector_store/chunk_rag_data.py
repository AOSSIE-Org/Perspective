"""
chunk_rag_data.py
-----------------
Module for converting processed article data into smaller, structured
chunks suitable for storage and retrieval in a vector database.

The chunking process:
    1. Validates the presence of required top-level fields such as
       cleaned_text, perspective, and facts.
    2. Assigns a unique article ID to all chunks using a hash-based
       generator.
    3. Creates a "counter-perspective" chunk containing the alternative
       viewpoint and its reasoning.
    4. Splits each fact into its own chunk, including metadata like
       verdict, explanation, and source link.

This structure enables more efficient semantic search, targeted
retrieval, and fine-grained analysis.

Functions:
    chunk_rag_data(data: dict) -> list[dict]
        Validates and transforms the input data into a list of
        chunk dictionaries containing text and metadata.
"""


from app.utils.generate_chunk_id import generate_id
from app.logging.logging_config import setup_logger

logger = setup_logger(__name__)


def chunk_rag_data(data):
    try:
        # Validate required top-level fields
        required_fields = ["cleaned_text", "perspective", "facts"]
        for field in required_fields:
            if field not in data:
                raise ValueError(f"Missing required field: {field}")

        if not isinstance(data["facts"], list):
            raise ValueError("Facts must be a list")

        # Validate perspective structure
        perspective_data = data["perspective"]
        if hasattr(perspective_data, "dict"):
            perspective_data = perspective_data.dict()

        if not (
            isinstance(perspective_data, dict)
            and isinstance(perspective_data.get("perspective"), str)
            and isinstance(perspective_data.get("reasoning"), str)
        ):
            raise ValueError("Perspective object missing required fields")

        article_id = generate_id(data["cleaned_text"])
        chunks = []

        # Add counter-perspective chunk
        chunks.append(
            {
                "id": f"{article_id}-perspective",
                "text": perspective_data["perspective"],
                "metadata": {
                    "type": "counter-perspective",
                    "reasoning": perspective_data["reasoning"],
                    "article_id": article_id,
                },
            }
        )

        # Add each fact as a separate chunk
        for i, fact in enumerate(data["facts"]):
            fact_fields = ["original_claim", "verdict", "explanation", "source_link"]
            for field in fact_fields:
                if field not in fact:
                    raise ValueError(
                        f"Missing required fact field: {field} in fact index {i}"
                    )

            chunks.append(
                {
                    "id": f"{article_id}-fact-{i}",
                    "text": fact["original_claim"],
                    "metadata": {
                        "type": "fact",
                        "verdict": fact["verdict"],
                        "explanation": fact["explanation"],
                        "source_link": fact["source_link"],
                        "article_id": article_id,
                    },
                }
            )

        return chunks

    except Exception as e:
        logger.exception(f"Failed to chunk the data: {e}")
        raise
