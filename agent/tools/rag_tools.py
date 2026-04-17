from strands.tools import tool
from rag.retriever import retrieve_docs

@tool
def search_docs(query: str) -> str:
    """
    Descripción: Busca en la base vectorial de documentación de ProductBiss.
    Úsala para responder preguntas sobre flujos, tutoriales, cómo se abren las cajas, ingreso de inventarios, etc.
    
    Args:
        query: La pregunta semántica sobre cómo usar algo en el sistema.
    """
    docs = retrieve_docs(query, top_k=3)
    if not docs:
        return "No hemos encontrado documentación relacionada con tu pregunta en el manual de usuario."
    
    context = ""
    for idx, doc in enumerate(docs):
        context += f"--- Documento {idx+1} [Sección: {doc.get('section', 'General')}] ---\n{doc.get('text', '')}\n\n"
        
    return context
