from .config import settings
try:
    import chromadb
    from chromadb.config import Settings
    chroma_client = chromadb.Client(Settings(chroma_db_impl="duckdb+parquet",
                                             persist_directory=settings.CHROMA_PERSIST_DIR))
    collection = chroma_client.get_or_create_collection("docs")
except Exception:
    chroma_client = None
    collection = None
from .embeddings import get_embedding
def add_doc(doc_id: str, text: str):
    emb = get_embedding(text)
    if collection:
        collection.add(documents=[text], ids=[doc_id], embeddings=[emb])
def search(query: str, n_results: int = 3):
    emb = get_embedding(query)
    if collection:
        res = collection.query(query_embeddings=[emb], n_results=n_results)
        docs = []
        for docs_list in res.get("documents", []):
            docs.extend(docs_list)
        return docs[:n_results]
    return []
