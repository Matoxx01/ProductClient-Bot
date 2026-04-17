import os
import json
import openai
import chromadb
from config import settings

def openai_smart_chunk(text: str, model="gpt-4o-mini") -> list[dict]:
    """
    Usa el LLM para dividir el texto en chunks semánticamente significativos.
    Cada chunk incluye su sección y tipo para mejor retrieval.
    """
    # Assuming text isn't massive logic, handle safely
    if len(text) < 50:
        return [{"text": text, "section": "General", "type": "concepto"}]
        
    prompt = f"""
    Divide el siguiente texto de documentación en chunks semánticos.
    Cada chunk debe ser autocontenido y coherente.
    Responde SOLO con un JSON array con esta estructura:
    [{{\"text\": \"...\", \"section\": \"título de sección\", \"type\": \"concepto|faq|flujo|ejemplo\"}}]

    Texto:
    {text}
    """
    client = openai.OpenAI(api_key=settings.openai_api_key)
    try:
        response = client.chat.completions.create(
            model=model,
            messages=[{"role": "user", "content": prompt}],
            response_format={"type": "json_object"}
        )
        return json.loads(response.choices[0].message.content).get("chunks", [])
    except Exception as e:
        print(f"Error parseando JSON: {e}")
        return []

def get_chroma_collection():
    os.makedirs(settings.vector_db_path, exist_ok=True)
    chroma_client = chromadb.PersistentClient(path=settings.vector_db_path)
    collection = chroma_client.get_or_create_collection(name="productbiss_docs")
    return collection

def calculate_embeddings(text: str):
    client = openai.OpenAI(api_key=settings.openai_api_key)
    return client.embeddings.create(
        input=text,
        model=settings.embedding_model
    ).data[0].embedding

def ingest_file(filepath: str, collection):
    print(f"Ingesting {filepath}...")
    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()

    chunks = openai_smart_chunk(content)
    
    for idx, chunk in enumerate(chunks):
        text = chunk.get("text", "")
        if not text:
            continue
            
        embedding = calculate_embeddings(text)
        chunk_id = f"{filepath}_{idx}"
        
        collection.add(
            documents=[text],
            embeddings=[embedding],
            metadatas=[{
                "source": filepath,
                "section": chunk.get("section", "General"),
                "type": chunk.get("type", "concepto")
            }],
            ids=[chunk_id]
        )
        print(f"  + Added chunk -> {chunk_id}")

def build_index(docs_folder: str = settings.rag_docs_path):
    print("Iniciando indexación de RAG...")
    collection = get_chroma_collection()
    
    for root, dirs, files in os.walk(docs_folder):
        for file in files:
            if file.endswith(".md"):
                filepath = os.path.join(root, file)
                try:
                    ingest_file(filepath, collection)
                except Exception as e:
                    print(f"Fallo al ingestar {filepath}: {e}")

if __name__ == "__main__":
    build_index()
