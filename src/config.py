"""
Configuration management for the RAG AI Agent
"""
import os
from dotenv import load_dotenv
from typing import Optional

# Load environment variables
load_dotenv()

class Config:
    """Configuration class for the RAG AI Agent"""
    
    # API Keys
    GOOGLE_API_KEY: str = os.getenv("GOOGLE_API_KEY", "")
    PINECONE_API_KEY: str = os.getenv("PINECONE_API_KEY", "")
    
    # Pinecone Configuration
    PINECONE_ENVIRONMENT: str = os.getenv("PINECONE_ENVIRONMENT", "gcp-starter")
    PINECONE_INDEX_NAME: str = os.getenv("PINECONE_INDEX_NAME", "codebasics-rag-index")
    
    # Application Configuration
    APP_TITLE: str = os.getenv("APP_TITLE", "RAG AI Agent - Codebasics Bootcamp Assistant")
    APP_DESCRIPTION: str = os.getenv("APP_DESCRIPTION", "AI-powered assistant for Codebasics Bootcamp information")
    MAX_CHAT_HISTORY: int = int(os.getenv("MAX_CHAT_HISTORY", "10"))
    
    # Document Processing
    CHUNK_SIZE: int = int(os.getenv("CHUNK_SIZE", "1000"))
    CHUNK_OVERLAP: int = int(os.getenv("CHUNK_OVERLAP", "200"))
    EMBEDDING_DIMENSION: int = int(os.getenv("EMBEDDING_DIMENSION", "768"))
    
    # Models
    EMBEDDING_MODEL: str = "models/text-embedding-004"
    CHAT_MODEL: str = "models/gemini-2.0-flash-thinking-exp-01-21"
    
    # File paths
    DATA_DIR: str = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")
    
    @classmethod
    def validate_config(cls) -> bool:
        """Validate that required configuration is present"""
        required_keys = [
            cls.GOOGLE_API_KEY,
            cls.PINECONE_API_KEY,
        ]
        
        missing_keys = [key for key in required_keys if not key]
        
        if missing_keys:
            return False
        return True
    
    @classmethod
    def get_missing_keys(cls) -> list:
        """Get list of missing required configuration keys"""
        missing = []
        
        if not cls.GOOGLE_API_KEY:
            missing.append("GOOGLE_API_KEY")
        if not cls.PINECONE_API_KEY:
            missing.append("PINECONE_API_KEY")
            
        return missing

# Create a global config instance
config = Config()
