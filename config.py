import os
from typing import Literal, Optional
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    # Database
    db_host: str
    db_port: int = 3306
    db_name: str
    db_user: str
    db_password: str

    # LLM Settings
    openai_api_key: str
    llm_provider: Literal["openai", "anthropic"] = "anthropic"
    llm_model_name: str = "claude-3-5-sonnet-20241022" 
    
    # Anthropic specifically if needed
    anthropic_api_key: Optional[str] = None

    # RAG
    vector_db_path: str = "./rag/vector_db"
    rag_docs_path: str = "./rag_docs"
    embedding_model: str = "text-embedding-3-small"

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

settings = Settings()
