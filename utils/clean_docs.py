import re
import unicodedata
from typing import List

def clean_text(text: str) -> str:
    """
    Clean raw text for vector database ingestion:
    - Normalize unicode
    - Lowercase
    - Remove HTML tags
    - Remove URLs
    - Remove special characters (optional)
    - Collapse multiple spaces/newlines
    """
    if not isinstance(text, str):
        return ""

    # Normalize unicode
    text = unicodedata.normalize("NFKC", text)

    # Lowercase
    text = text.lower()

    # Remove HTML tags
    text = re.sub(r"<[^>]+>", " ", text)

    # Remove URLs
    text = re.sub(r"http[s]?://\S+", " ", text)

    # Remove emails
    text = re.sub(r"\S+@\S+", " ", text)

    # Remove special characters (keep alphanumeric, space, basic punctuation)
    text = re.sub(r"[^a-z0-9\s.,!?;:()\"'-]", " ", text)

    # Collapse multiple spaces/newlines
    text = re.sub(r"\s+", " ", text).strip()

    return text


def clean_documents(docs: List[str]) -> List[str]:
    """Clean a list of text documents"""
    return [clean_text(doc) for doc in docs]

