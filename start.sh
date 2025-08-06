#!/bin/bash

# PDF Chat Application Startup Script

echo "🚀 Starting PDF Chat Application"
echo "================================"

# Check if Ollama is running
echo "🔍 Checking Ollama service..."
if ! curl -s http://localhost:11434/api/tags > /dev/null; then
    echo "❌ Ollama is not running!"
    echo "Please start Ollama first:"
    echo "  ollama serve"
    echo ""
    echo "And make sure llama3.2 model is available:"
    echo "  ollama pull llama3.2"
    exit 1
fi

echo "✅ Ollama is running"

# Check if llama3.2 model is available
echo "🔍 Checking llama3.2 model..."
if ! ollama list | grep -q "llama3.2"; then
    echo "⚠️  llama3.2 model not found. Downloading..."
    ollama pull llama3.2
    if [ $? -ne 0 ]; then
        echo "❌ Failed to download llama3.2 model"
        exit 1
    fi
fi

echo "✅ llama3.2 model is available"

# Check if virtual environment exists
if [ -d "venv" ]; then
    echo "🔍 Activating virtual environment..."
    source venv/bin/activate
fi

# Install dependencies if requirements.txt is newer than last install
if [ requirements.txt -nt .last_install ] || [ ! -f .last_install ]; then
    echo "📦 Installing/updating dependencies..."
    pip install -r requirements.txt
    touch .last_install
fi

# Start the application
echo "🌟 Starting PDF Chat Application..."
echo "📱 Web interface will be available at: http://localhost:8000"
echo "📚 API documentation at: http://localhost:8000/docs"
echo ""
echo "Press Ctrl+C to stop the application"
echo "================================"

python main.py