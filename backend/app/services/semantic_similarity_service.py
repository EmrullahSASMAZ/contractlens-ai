from functools import lru_cache

import numpy as np
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity


MODEL_NAME = "paraphrase-multilingual-MiniLM-L12-v2"


@lru_cache(maxsize=1)
def get_embedding_model() -> SentenceTransformer:
    """
    Modeli uygulama içinde sadece bir kez yükler.
    Böylece her request'te model tekrar tekrar yüklenmez.
    """
    return SentenceTransformer(MODEL_NAME)


def normalize_text_for_semantic_analysis(text: str) -> str:
    if not text:
        return ""

    return " ".join(text.strip().split())


def generate_embedding(text: str) -> np.ndarray:
    cleaned_text = normalize_text_for_semantic_analysis(text)

    if not cleaned_text:
        return np.array([])

    model = get_embedding_model()
    embedding = model.encode(cleaned_text)

    return np.array(embedding)


def calculate_semantic_similarity(text_a: str, text_b: str) -> float:
    embedding_a = generate_embedding(text_a)
    embedding_b = generate_embedding(text_b)

    if embedding_a.size == 0 or embedding_b.size == 0:
        return 0.0

    score = cosine_similarity(
        embedding_a.reshape(1, -1),
        embedding_b.reshape(1, -1)
    )[0][0]

    return round(float(score) * 100, 2)