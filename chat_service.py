import requests
import json
from typing import Tuple, List
import os
from dotenv import load_dotenv
from vector_store import VectorStore

load_dotenv()

class ChatService:
    def __init__(self, vector_store: VectorStore):
        self.vector_store = vector_store
        self.ollama_base_url = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
        self.model_name = os.getenv("OLLAMA_MODEL", "llama3.2")
        self.conversation_history = {}  # Store conversation history by session_id
    
    async def get_answer(self, question: str, session_id: str = "default") -> Tuple[str, List[str]]:
        """Get answer from LLM based on document context or general knowledge"""
        try:
            # Search for relevant documents
            search_results = self.vector_store.search(question, k=5)
            
            # Check if we have any documents at all
            if self.vector_store.is_empty():
                # No documents uploaded, use general LLM knowledge
                return await self._get_general_answer(question, session_id), []
            
            # Prepare context from search results
            context_parts = []
            sources = []
            
            for text, source, score in search_results:
                if score > 0.3:  # Filter by relevance threshold
                    context_parts.append(text)
                    if source not in sources:
                        sources.append(source)
            
            # Get conversation history
            history = self.conversation_history.get(session_id, [])
            
            if not context_parts:
                # No relevant context found, but we have documents
                # Try with lower threshold or fall back to general knowledge
                for text, source, score in search_results:
                    if score > 0.1:  # Lower threshold
                        context_parts.append(text)
                        if source not in sources:
                            sources.append(source)
                
                if not context_parts:
                    # Still no relevant context, use general knowledge but mention documents
                    general_answer = await self._get_general_answer(question, session_id)
                    document_list = self.vector_store.get_document_list()
                    enhanced_answer = f"{general_answer}\n\n*Note: I couldn't find specific information about this in your uploaded documents ({', '.join(document_list)}), so this answer is based on my general knowledge.*"
                    return enhanced_answer, []
            
            context = "\n\n".join(context_parts)
            
            # Prepare the prompt with document context
            prompt = self._create_document_prompt(question, context, history)
            
            # Get response from Ollama
            response = await self._query_ollama(prompt)
            
            # Update conversation history
            if session_id not in self.conversation_history:
                self.conversation_history[session_id] = []
            
            self.conversation_history[session_id].append({
                "question": question,
                "answer": response
            })
            
            # Keep only last 5 exchanges to manage memory
            if len(self.conversation_history[session_id]) > 5:
                self.conversation_history[session_id] = self.conversation_history[session_id][-5:]
            
            return response, sources
        
        except Exception as e:
            raise Exception(f"Error generating answer: {str(e)}")
    
    async def _get_general_answer(self, question: str, session_id: str = "default") -> str:
        """Get answer using general LLM knowledge when no relevant documents found"""
        history = self.conversation_history.get(session_id, [])
        prompt = self._create_general_prompt(question, history)
        
        response = await self._query_ollama(prompt)
        
        # Update conversation history
        if session_id not in self.conversation_history:
            self.conversation_history[session_id] = []
        
        self.conversation_history[session_id].append({
            "question": question,
            "answer": response
        })
        
        # Keep only last 5 exchanges to manage memory
        if len(self.conversation_history[session_id]) > 5:
            self.conversation_history[session_id] = self.conversation_history[session_id][-5:]
        
        return response
    
    def _create_document_prompt(self, question: str, context: str, history: List[dict]) -> str:
        """Create a prompt for the LLM with document context"""
        prompt = """You are a helpful AI assistant that answers questions based on the provided document context. 
Use the information from the context to answer questions. If the context doesn't contain sufficient information, you can supplement with your general knowledge but clearly indicate what comes from the documents vs. your general knowledge.

Context from uploaded documents:
{context}

"""
        
        # Add conversation history if available
        if history:
            prompt += "Previous conversation:\n"
            for exchange in history[-3:]:  # Include last 3 exchanges
                prompt += f"Q: {exchange['question']}\nA: {exchange['answer']}\n\n"
        
        prompt += f"Current question: {question}\n\nAnswer based on the context provided, supplementing with general knowledge if needed:"
        
        return prompt.format(context=context)
    
    def _create_general_prompt(self, question: str, history: List[dict]) -> str:
        """Create a prompt for general LLM knowledge"""
        prompt = """You are a helpful AI assistant. Answer the following question using your knowledge and training data.

"""
        
        # Add conversation history if available
        if history:
            prompt += "Previous conversation:\n"
            for exchange in history[-3:]:  # Include last 3 exchanges
                prompt += f"Q: {exchange['question']}\nA: {exchange['answer']}\n\n"
        
        prompt += f"Current question: {question}\n\nPlease provide a helpful and accurate answer:"
        
        return prompt
    
    async def _query_ollama(self, prompt: str) -> str:
        """Query Ollama API"""
        try:
            url = f"{self.ollama_base_url}/api/generate"
            
            payload = {
                "model": self.model_name,
                "prompt": prompt,
                "stream": False,
                "options": {
                    "temperature": 0.7,
                    "top_p": 0.9,
                    "max_tokens": 1000
                }
            }
            
            response = requests.post(url, json=payload, timeout=60)
            response.raise_for_status()
            
            result = response.json()
            return result.get("response", "Sorry, I couldn't generate a response.")
        
        except requests.exceptions.ConnectionError:
            raise Exception("Could not connect to Ollama. Make sure Ollama is running on localhost:11434")
        except requests.exceptions.Timeout:
            raise Exception("Request to Ollama timed out")
        except Exception as e:
            raise Exception(f"Error querying Ollama: {str(e)}")
    
    def clear_history(self, session_id: str = None):
        """Clear conversation history"""
        if session_id:
            self.conversation_history.pop(session_id, None)
        else:
            self.conversation_history.clear()