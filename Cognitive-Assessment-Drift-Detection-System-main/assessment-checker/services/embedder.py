from sentence_transformers import SentenceTransformer
import numpy as np

_MODEL = None

def get_embedder(model_name: str = "sentence-transformers/all-MiniLM-L6-v2"):
    """
    Returns a singleton SentenceTransformer model.
    all-MiniLM-L6-v2 is fast + good enough for scoring.
    """
    global _MODEL
    if _MODEL is None:
        _MODEL = SentenceTransformer(model_name)
    return _MODEL

def embed_texts(embedder, texts):
    """
    Returns normalized embeddings for cosine similarity.
    """
    emb = embedder.encode(texts, convert_to_numpy=True, normalize_embeddings=True)
    return emb

def cosine_sim(vec_a: np.ndarray, vec_b: np.ndarray) -> float:
    """
    With normalized vectors, cosine similarity is dot product.
    """
    return float(np.dot(vec_a, vec_b))
