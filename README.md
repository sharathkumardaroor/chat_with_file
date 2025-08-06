# PDF Chat Application

A powerful chat application that allows you to upload PDF documents and ask questions about their content using local LLM (Ollama Llama3.2) and semantic search with FAISS vector database.

## Features

- 📄 **PDF Upload & Processing**: Upload and process PDF documents
- 🔍 **Semantic Search**: Find relevant content using FAISS vector database
- 🤖 **Local LLM**: Chat using Ollama Llama3.2 model (runs locally)
- 💬 **Conversation History**: Maintains context across questions
- 🌐 **Web Interface**: Clean and intuitive web UI
- 🚀 **FastAPI Backend**: RESTful API with automatic documentation

## Architecture

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Web Frontend  │    │  FastAPI Server │    │  Ollama LLM     │
│   (HTML/JS)     │◄──►│  (Python)       │◄──►│  (Llama3.2)     │
└─────────────────┘    └─────────────────┘    └─────────────────┘
                              │
                              ▼
                       ┌─────────────────┐
                       │  FAISS Vector   │
                       │  Database       │
                       └─────────────────┘
```

## Prerequisites

- Python 3.8+
- Ollama installed and running
- At least 4GB RAM (for Llama3.2 model)

## Quick Start

### 1. Install Ollama

```bash
# Visit https://ollama.ai/download and install Ollama for your OS
# Or on Linux/macOS:
curl -fsSL https://ollama.ai/install.sh | sh
```

### 2. Start Ollama and Pull Model

```bash
# Start Ollama service
ollama serve

# In another terminal, pull the Llama3.2 model
ollama pull llama3.2
```

### 3. Setup the Application

```bash
# Clone or download the project
cd pdfchat

# Run the setup script (installs dependencies and checks Ollama)
python setup.py
```

### 4. Start the Application

```bash
# Start the FastAPI server
python main.py
```

### 5. Open in Browser

Visit `http://localhost:8000` in your web browser.

## Manual Installation

If you prefer to install manually:

```bash
# Install Python dependencies
pip install -r requirements.txt

# Make sure Ollama is running
ollama serve

# Pull the required model
ollama pull llama3.2

# Start the application
python main.py
```

## Usage

1. **Upload PDF**: Drag and drop or select a PDF file to upload
2. **Wait for Processing**: The system will extract text and create embeddings
3. **Ask Questions**: Type questions about the PDF content
4. **Get Answers**: Receive contextual answers with source references

## API Endpoints

The application provides a RESTful API:

- `POST /upload-pdf` - Upload and process a PDF file
- `POST /chat` - Send a question and get an answer
- `GET /documents` - List uploaded documents
- `DELETE /documents` - Clear all documents
- `GET /health` - Health check
- `GET /` - Web interface

### API Documentation

Visit `http://localhost:8000/docs` for interactive API documentation.

## Configuration

Edit the `.env` file to customize settings:

```env
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=llama3.2
EMBEDDING_MODEL=all-MiniLM-L6-v2
CHUNK_SIZE=1000
CHUNK_OVERLAP=200
```

## Project Structure

```
pdfchat/
├── main.py              # FastAPI application entry point
├── pdf_processor.py     # PDF text extraction and chunking
├── vector_store.py      # FAISS vector database operations
├── chat_service.py      # LLM chat service with Ollama
├── requirements.txt     # Python dependencies
├── setup.py            # Setup and installation script
├── .env                # Configuration file
├── static/
│   └── index.html      # Web interface
└── README.md           # This file
```

## How It Works

1. **PDF Processing**: 
   - Extracts text from uploaded PDFs using PyPDF2
   - Splits text into overlapping chunks for better context

2. **Embedding Generation**:
   - Uses sentence-transformers to create embeddings
   - Stores embeddings in FAISS vector database

3. **Semantic Search**:
   - Converts user questions to embeddings
   - Finds most relevant document chunks using cosine similarity

4. **Answer Generation**:
   - Sends relevant context to Ollama Llama3.2
   - Generates contextual answers based on PDF content

## Troubleshooting

### Common Issues

1. **Ollama Connection Error**
   ```
   Could not connect to Ollama. Make sure Ollama is running on localhost:11434
   ```
   **Solution**: Start Ollama with `ollama serve`

2. **Model Not Found**
   ```
   Model llama3.2 not found
   ```
   **Solution**: Pull the model with `ollama pull llama3.2`

3. **Memory Issues**
   - Ensure you have at least 4GB RAM available
   - Close other applications if needed

4. **PDF Processing Errors**
   - Make sure the PDF is not password-protected
   - Try with a different PDF file

### Logs

Check the console output for detailed error messages and debugging information.

## Performance Tips

- **First Query**: The first question might be slower as models load
- **Chunk Size**: Adjust `CHUNK_SIZE` in `.env` for different document types
- **Model Selection**: You can use other Ollama models by changing `OLLAMA_MODEL`

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is open source and available under the MIT License.

## Support

If you encounter issues:

1. Check the troubleshooting section
2. Verify Ollama is running and model is available
3. Check the console logs for error messages
4. Ensure all dependencies are installed correctly

## Future Enhancements

- [ ] Support for multiple file formats (DOCX, TXT, etc.)
- [ ] User authentication and session management
- [ ] Document management (edit, delete individual files)
- [ ] Advanced search filters
- [ ] Export chat history
- [ ] Docker containerization
- [ ] Cloud deployment options