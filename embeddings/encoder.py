import numpy as np
import os
from functools import lru_cache
from sentence_transformers import SentenceTransformer


@lru_cache(maxsize=1)
def _load_model():
    return SentenceTransformer(os.getenv('EMBED_MODEL'))


def embed_texts(texts: list[str]) -> np.ndarray:
    model = _load_model()
    vecs = model.encode(texts, batch_size=64, show_progress_bar=False, convert_to_numpy=True, normalize_embeddings=True)
    return vecs

