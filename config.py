"""
Configuration settings for PDF Chat Application
"""

import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    # Ollama settings
    OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
    OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3.2")
    
    # Embedding settings
    EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL", "all-MiniLM-L6-v2")
    EMBEDDING_DIMENSION = 384  # Dimension for all-MiniLM-L6-v2
    
    # Text processing settings
    CHUNK_SIZE = int(os.getenv("CHUNK_SIZE", 1000))
    CHUNK_OVERLAP = int(os.getenv("CHUNK_OVERLAP", 200))
    
    # Search settings
    SEARCH_K = int(os.getenv("SEARCH_K", 5))  # Number of chunks to retrieve
    SIMILARITY_THRESHOLD = float(os.getenv("SIMILARITY_THRESHOLD", 0.3))
    
    # Chat settings
    MAX_CONVERSATION_HISTORY = int(os.getenv("MAX_CONVERSATION_HISTORY", 5))
    
    # API settings
    API_HOST = os.getenv("API_HOST", "0.0.0.0")
    API_PORT = int(os.getenv("API_PORT", 8000))
    
    # File settings
    MAX_FILE_SIZE = int(os.getenv("MAX_FILE_SIZE", 10 * 1024 * 1024))  # 10MB
    ALLOWED_EXTENSIONS = [".pdf", ".txt", ".csv", ".json", ".md", ".docx"]
    
    # Model configurations for different use cases
    MODEL_CONFIGS = {
        "llama3.2": {
            "temperature": 0.7,
            "top_p": 0.9,
            "max_tokens": 1000,
            "description": "Balanced performance and quality"
        },
        "llama3.2:1b": {
            "temperature": 0.6,
            "top_p": 0.8,
            "max_tokens": 800,
            "description": "Faster, smaller model"
        },
        "llama3.2:3b": {
            "temperature": 0.8,
            "top_p": 0.95,
            "max_tokens": 1200,
            "description": "Higher quality responses"
        }
    }
    
    @classmethod
    def get_model_config(cls, model_name: str = None):
        """Get configuration for a specific model"""
        if model_name is None:
            model_name = cls.OLLAMA_MODEL
        
        return cls.MODEL_CONFIGS.get(model_name, cls.MODEL_CONFIGS["llama3.2"])
    
    @classmethod
    def validate_config(cls):
        """Validate configuration settings"""
        errors = []
        
        if cls.CHUNK_SIZE <= 0:
            errors.append("CHUNK_SIZE must be positive")
        
        if cls.CHUNK_OVERLAP >= cls.CHUNK_SIZE:
            errors.append("CHUNK_OVERLAP must be less than CHUNK_SIZE")
        
        if cls.SEARCH_K <= 0:
            errors.append("SEARCH_K must be positive")
        
        if not (0 <= cls.SIMILARITY_THRESHOLD <= 1):
            errors.append("SIMILARITY_THRESHOLD must be between 0 and 1")
        
        return errors