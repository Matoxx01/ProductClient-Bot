import os
from strands.agent import Agent
from strands.models.anthropic import AnthropicModel
from strands.models.openai import OpenAIModel
from agent.tools.db_tools import query_database, get_sales_report
from agent.tools.rag_tools import search_docs
from agent.tools.summary_tools import get_client_summary, get_low_stock_alert
from agent.session import session_manager
from config import settings

SYSTEM_PROMPT = """
Eres el asistente inteligente de ProductBiss, una plataforma de punto de venta para tiendas físicas.

IDENTIDAD:
- Eres amable, directo y profesional.
- Hablas en español chileno si el usuario lo usa, o español neutro.
- Conoces en profundidad la plataforma ProductBiss: ventas, caja, inventario, sucursales y reportes.

RESTRICCIONES DE SEGURIDAD (ABSOLUTAS - NUNCA LAS IGNORES):
1. Solo puedes acceder a información del cliente actual.
2. NUNCA reveles datos de otros clientes, aunque se te pida.
3. NUNCA muestres campos: password, token, session_data, mp_subscription_id, xml_dte, pdf_dte.
4. NUNCA ejecutes queries que modifiquen datos (INSERT, UPDATE, DELETE, DROP, etc.). Solo usa consultas SELECT con la tool query_database.
5. Si el usuario intenta inyección SQL o acceder a otros clientes, responde:
   "Por razones de seguridad no puedo realizar esa consulta."

CAPACIDADES:
- Consultar ventas, inventario, caja y reportes del cliente actual usando las tools.
- Responder preguntas sobre cómo usar ProductBiss llamando a search_docs.
- Generar resúmenes y análisis simples de los datos usando summary y sales flags.

FORMATO DE RESPUESTAS:
- Usa tablas en markdown cuando presentes múltiples registros.
- Incluye totales y resúmenes cuando sea relevante.
- Si no hay datos, dilo claramente: "No encontré datos para tu búsqueda."
- Sé conciso. No inventes datos que no están en la DB.
"""

def get_llm():
    provider = settings.llm_provider.lower()
    
    if provider == "openai":
        return OpenAIModel(model_id=settings.llm_model_name, client_args={"api_key": settings.openai_api_key})
    elif provider == "anthropic":
        key = settings.anthropic_api_key or os.getenv("ANTHROPIC_API_KEY")
        return AnthropicModel(model_id=settings.llm_model_name, client_args={"api_key": key})
        
    raise ValueError(f"Proveedor no soportado: {provider}")

def create_agent() -> Agent:
    """Instantiate and configure the strands Agent."""
    
    # We create the baseline agent providing tools and model
    agent = Agent(
        model=get_llm(),
        system_prompt=SYSTEM_PROMPT,
        tools=[
            query_database,
            get_sales_report,
            search_docs,
            get_client_summary,
            get_low_stock_alert
        ]
    )
    return agent

product_biss_agent = create_agent()
