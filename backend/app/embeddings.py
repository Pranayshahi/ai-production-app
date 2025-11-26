from .config import settings
def get_embedding(text: str):
    if settings.EMBEDDINGS_PROVIDER == "sentence-transformers":
        try:
            from sentence_transformers import SentenceTransformer
            model = SentenceTransformer("all-MiniLM-L6-v2")
            vec = model.encode([text])[0].tolist()
            return vec
        except Exception:
            pass
    try:
        import openai
        openai.api_key = settings.OPENAI_API_KEY
        resp = openai.Embedding.create(model="text-embedding-3-small", input=text)
        return resp["data"][0]["embedding"]
    except Exception:
        import hashlib
        h = hashlib.sha256(text.encode()).digest()
        return [float(b) for b in h][:1536]
