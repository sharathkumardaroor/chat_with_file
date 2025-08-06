import faiss
import numpy as np
from sentence_transformers import SentenceTransformer
from typing import List, Tuple
import pickle
import os
from dotenv import load_dotenv

load_dotenv()

class VectorStore:
    def __init__(self):
        self.embedding_model_name = os.getenv("EMBEDDING_MODEL", "all-MiniLM-L6-v2")
        self.embedding_model = SentenceTransformer(self.embedding_model_name)
        self.dimension = 384  # Dimension for all-MiniLM-L6-v2
        
        # Initialize FAISS index
        self.index = faiss.IndexFlatIP(self.dimension)  # Inner product for cosine similarity
        self.documents = []  # Store document metadata
        self.document_list = set()  # Track uploaded documents
    
    def add_documents(self, chunks: List[dict], filename: str):
        """Add document chunks to the vector store"""
        texts = [chunk["text"] for chunk in chunks]
        
        # Generate embeddings
        embeddings = self.embedding_model.encode(texts, convert_to_tensor=False)
        embeddings = np.array(embeddings).astype('float32')
        
        # Normalize embeddings for cosine similarity
        faiss.normalize_L2(embeddings)
        
        # Add to FAISS index
        self.index.add(embeddings)
        
        # Store document metadata
        for i, chunk in enumerate(chunks):
            self.documents.append({
                "text": chunk["text"],
                "source": filename,
                "chunk_id": chunk["chunk_id"]
            })
        
        # Track the document
        self.document_list.add(filename)
        
        print(f"Added {len(chunks)} chunks from {filename} to vector store")
    
    def search(self, query: str, k: int = 5) -> List[Tuple[str, str, float]]:
        """Search for similar documents"""
        if self.index.ntotal == 0:
            return []
        
        # Generate query embedding
        query_embedding = self.embedding_model.encode([query], convert_to_tensor=False)
        query_embedding = np.array(query_embedding).astype('float32')
        faiss.normalize_L2(query_embedding)
        
        # Search in FAISS index
        scores, indices = self.index.search(query_embedding, min(k, self.index.ntotal))
        
        results = []
        for score, idx in zip(scores[0], indices[0]):
            if idx < len(self.documents):
                doc = self.documents[idx]
                results.append((doc["text"], doc["source"], float(score)))
        
        return results
    
    def is_empty(self) -> bool:
        """Check if vector store is empty"""
        return self.index.ntotal == 0
    
    def get_document_list(self) -> List[str]:
        """Get list of uploaded documents"""
        return list(self.document_list)
    
    def clear(self):
        """Clear all documents from vector store"""
        self.index = faiss.IndexFlatIP(self.dimension)
        self.documents = []
        self.document_list = set()
        print("Vector store cleared")
    
    def save_index(self, path: str):
        """Save FAISS index and metadata to disk"""
        faiss.write_index(self.index, f"{path}.faiss")
        with open(f"{path}.pkl", "wb") as f:
            pickle.dump({
                "documents": self.documents,
                "document_list": self.document_list
            }, f)
    
    def load_index(self, path: str):
        """Load FAISS index and metadata from disk"""
        if os.path.exists(f"{path}.faiss") and os.path.exists(f"{path}.pkl"):
            self.index = faiss.read_index(f"{path}.faiss")
            with open(f"{path}.pkl", "rb") as f:
                data = pickle.load(f)
                self.documents = data["documents"]
                self.document_list = data["document_list"]
            print(f"Loaded vector store with {len(self.documents)} documents")