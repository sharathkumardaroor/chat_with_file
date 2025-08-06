from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
import os
from config import Config
from file_processor import FileProcessor
from chat_service import ChatService
from vector_store import VectorStore
import uvicorn

app = FastAPI(title="PDF Chat Application", version="1.0.0")

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount static files
app.mount("/static", StaticFiles(directory="static"), name="static")

# Initialize services
file_processor = FileProcessor()
vector_store = VectorStore()
chat_service = ChatService(vector_store)

class ChatRequest(BaseModel):
    question: str
    session_id: str = "default"

class ChatResponse(BaseModel):
    answer: str
    sources: list[str]
    session_id: str

@app.post("/upload-file")
async def upload_file(file: UploadFile = File(...)):
    """Upload and process various file types (PDF, TXT, CSV, JSON, MD, DOCX)"""
    file_extension = os.path.splitext(file.filename)[1].lower()
    supported_extensions = file_processor.get_supported_extensions()
    
    if file_extension not in supported_extensions:
        raise HTTPException(
            status_code=400, 
            detail=f"Unsupported file type. Supported formats: {', '.join(supported_extensions)}"
        )
    
    try:
        # Read file content
        content = await file.read()
        
        # Check file size
        if len(content) > Config.MAX_FILE_SIZE:
            raise HTTPException(
                status_code=400, 
                detail=f"File too large. Maximum size: {Config.MAX_FILE_SIZE // (1024*1024)}MB"
            )
        
        # Save uploaded file temporarily
        temp_path = f"temp_{file.filename}"
        with open(temp_path, "wb") as buffer:
            buffer.write(content)
        
        # Process file and extract text chunks
        chunks = file_processor.process_file(temp_path)
        
        # Store chunks in vector database
        vector_store.add_documents(chunks, file.filename)
        
        # Clean up temporary file
        os.remove(temp_path)
        
        return {
            "message": f"File '{file.filename}' processed successfully",
            "chunks_count": len(chunks),
            "filename": file.filename,
            "file_type": file_extension.upper()
        }
    
    except Exception as e:
        # Clean up temporary file if it exists
        if os.path.exists(temp_path):
            os.remove(temp_path)
        raise HTTPException(status_code=500, detail=f"Error processing file: {str(e)}")

@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """Chat with the uploaded documents or get general answers"""
    try:
        answer, sources = await chat_service.get_answer(request.question, request.session_id)
        
        return ChatResponse(
            answer=answer,
            sources=sources,
            session_id=request.session_id
        )
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating response: {str(e)}")

@app.get("/documents")
async def list_documents():
    """List all uploaded documents"""
    return {"documents": vector_store.get_document_list()}

@app.get("/supported-formats")
async def get_supported_formats():
    """Get list of supported file formats"""
    return {
        "supported_formats": file_processor.get_supported_extensions(),
        "descriptions": {
            ".pdf": "Portable Document Format",
            ".txt": "Plain Text",
            ".csv": "Comma Separated Values",
            ".json": "JavaScript Object Notation",
            ".md": "Markdown",
            ".docx": "Microsoft Word Document"
        }
    }

@app.delete("/documents")
async def clear_documents():
    """Clear all uploaded documents"""
    vector_store.clear()
    return {"message": "All documents cleared"}

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "message": "PDF Chat API is running"}

@app.get("/")
async def read_index():
    """Serve the main HTML page"""
    return FileResponse('static/index.html')

if __name__ == "__main__":
    # Validate configuration
    config_errors = Config.validate_config()
    if config_errors:
        print("❌ Configuration errors:")
        for error in config_errors:
            print(f"   - {error}")
        exit(1)
    
    print(f"🚀 Starting PDF Chat Application")
    print(f"📱 Web interface: http://{Config.API_HOST}:{Config.API_PORT}")
    print(f"📚 API docs: http://{Config.API_HOST}:{Config.API_PORT}/docs")
    print(f"🤖 Using model: {Config.OLLAMA_MODEL}")
    
    uvicorn.run(app, host=Config.API_HOST, port=Config.API_PORT)