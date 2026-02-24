from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "Nexus-RAG API (Local Edition)"
    CHROMA_DB_DIR: str = "./chroma_db"
    EMBEDDING_MODEL: str = "BAAI/bge-small-en-v1.5"
    LLM_MODEL: str = "llama3" # Assuming Ollama is running this model locally
    
    class Config:
        env_file = ".env"

settings = Settings()
