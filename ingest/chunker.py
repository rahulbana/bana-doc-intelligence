from typing import List, Dict, Any
from core.types import DocChunk
import uuid


def simple_overlap_chunks(pages: List[Dict[str, Any]], doc_id: str, chunk_size: int = 800, overlap: int = 150) -> List[DocChunk]:
    chunks: List[DocChunk] = []
    for page in pages:
        text = page.get("text") or ""
        embedding = page.get("embed")
        meta = {**page.get("metadata", {}), "page": page.get("page")}
        if not text:
            continue
        start = 0
        while start < len(text):
            end = min(start + chunk_size, len(text))
            chunk_text = text[start:end]
            chunk_id = str(uuid.uuid4())
            chunks.append(DocChunk(doc_id=doc_id, chunk_id=chunk_id, text=chunk_text, metadata=meta, embed=embedding))
            if end == len(text):
                break
            start = end - overlap
    return chunks
