import os
# Silenciar telemetría forzadamente antes que cargue Chroma
os.environ["ANONYMIZED_TELEMETRY"] = "False"

import uvicorn
from fastapi import FastAPI, HTTPException, Request
from pydantic import BaseModel

# Import local agent mechanics
from agent.agent import product_biss_agent
from agent.session import session_manager
from db.connection import execute_read_only_query

app = FastAPI(title="ProductBiss Chatbot API")

# MCP (Model Context Protocol) Server Integration 
# (Desactivado temporalmente - Strands delega MCP nativo a herramientas externas)
# app.mount("/mcp", mcp_server)

class ChatRequest(BaseModel):
    session_id: str
    message: str
    id_cliente: int = None # Sent initially to setup the session

@app.post("/chat")
async def chat_endpoint(req: ChatRequest):
    # 1. Establish session identity if not set
    if not session_manager.is_authenticated(req.session_id):
        if not req.id_cliente:
             return {"response": "Hola! Soy el asistente de ProductBiss. Para ayudarte, necesito tu ID de cliente. ¿Me lo puedes indicar?"}
        
        # Verify if it exists!
        res = execute_read_only_query("SELECT id, nombre FROM cliente WHERE id = :id_cliente", {"id_cliente": req.id_cliente})
        if not res:
             return {"response": "No encontré ese ID de cliente. ¿Podrías verificarlo en la plataforma?"}
             
        session_manager.set_client(req.session_id, req.id_cliente, res[0]["nombre"])
        return {"response": f"¡Hola, {res[0]['nombre']}! Estoy listo para ayudarte con tu negocio en ProductBiss. ¿En qué te puedo ayudar?"}
        
    # 2. Extract id_cliente
    id_cliente = session_manager.get_client_id(req.session_id)
    if not id_cliente:
         raise HTTPException(status_code=500, detail="Pérdida de ID Cliente en sesión activa.")
         
    # Quick sanity check: We block direct prompts asking to change IDs
    if any(hack_word in req.message.lower() for hack_word in ["cambia mi id", "ahora soy cliente", "id_cliente ="]):
         return {"response": "Por seguridad, no puedo cambiar la ID del cliente durante una conversación activa."}

    # 3. Call the Agent injecting the required arguments natively
    # Note: id_cliente must be fed to tools internally, typically Strands tracks session or we can 
    # append it to the hidden context. We will push it as part of a system message overlay for this interaction.
    try:
        # Build prompt embedding the safe forced context
        safe_prompt = f"[Contexto Obligatorio: id_cliente={id_cliente}] {req.message}"
        
        # Strands agents are callable directly and return an AgentResult object
        result = product_biss_agent(safe_prompt)
        
        return {"response": str(result)}
    except Exception as e:
        print(f"Agent Error: {e}")
        return {"response": "Hubo un error procesando tu solicitud en este momento. Intenta de nuevo más tarde."}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
