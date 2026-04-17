from rag.ingest import get_chroma_collection, calculate_embeddings
import posthog
posthog.capture = lambda *args, **kwargs: None


def retrieve_docs(query: str, top_k: int = 3) -> list[dict]:
    """
    Realiza una búsqueda semántica en la base de datos Chroma local.
    """
    try:
        query_embedding = calculate_embeddings(query)
        collection = get_chroma_collection()
        
        results = collection.query(
            query_embeddings=[query_embedding],
            n_results=top_k
        )
        
        docs = []
        if results and results.get("documents") and results["documents"][0]:
            for i, doc in enumerate(results["documents"][0]):
                docs.append({
                    "text": doc,
                    "section": results["metadatas"][0][i].get("section", "General"),
                    "type": results["metadatas"][0][i].get("type", "concepto"),
                    "source": results["metadatas"][0][i].get("source", "")
                })
        return docs
    except Exception as e:
        print(f"Error retrieveing RAG docs: {e}")
        return []
