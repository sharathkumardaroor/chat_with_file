#!/usr/bin/env python3
"""
Setup script for PDF Chat Application
"""

import subprocess
import sys
import os

def run_command(command):
    """Run a shell command and return the result"""
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        return True, result.stdout
    except subprocess.CalledProcessError as e:
        return False, e.stderr

def check_ollama():
    """Check if Ollama is installed and running"""
    print("🔍 Checking Ollama installation...")
    
    # Check if ollama command exists
    success, output = run_command("which ollama")
    if not success:
        print("❌ Ollama is not installed. Please install Ollama first:")
        print("   Visit: https://ollama.ai/download")
        return False
    
    print("✅ Ollama is installed")
    
    # Check if Ollama service is running
    success, output = run_command("curl -s http://localhost:11434/api/tags")
    if not success:
        print("❌ Ollama service is not running. Please start Ollama:")
        print("   Run: ollama serve")
        return False
    
    print("✅ Ollama service is running")
    
    # Check if llama3.2 model is available
    success, output = run_command("ollama list | grep llama3.2")
    if not success:
        print("⚠️  llama3.2 model not found. Downloading...")
        print("   This may take a while...")
        success, output = run_command("ollama pull llama3.2")
        if success:
            print("✅ llama3.2 model downloaded successfully")
        else:
            print("❌ Failed to download llama3.2 model")
            return False
    else:
        print("✅ llama3.2 model is available")
    
    return True

def install_dependencies():
    """Install Python dependencies"""
    print("📦 Setting up Python environment...")
    
    # Create virtual environment if it doesn't exist
    if not os.path.exists("venv"):
        print("🔧 Creating virtual environment...")
        success, output = run_command(f"{sys.executable} -m venv venv")
        if not success:
            print("❌ Failed to create virtual environment:")
            print(output)
            return False
        print("✅ Virtual environment created")
    
    # Install dependencies in virtual environment
    print("📦 Installing dependencies in virtual environment...")
    pip_path = "venv/bin/pip" if os.name != 'nt' else "venv\\Scripts\\pip.exe"
    success, output = run_command(f"{pip_path} install -r requirements.txt")
    if success:
        print("✅ Dependencies installed successfully")
        return True
    else:
        print("❌ Failed to install dependencies:")
        print(output)
        return False

def create_directories():
    """Create necessary directories"""
    print("📁 Creating directories...")
    
    directories = ["static", "temp"]
    for directory in directories:
        if not os.path.exists(directory):
            os.makedirs(directory)
            print(f"✅ Created directory: {directory}")
        else:
            print(f"✅ Directory already exists: {directory}")

def main():
    """Main setup function"""
    print("🚀 Setting up PDF Chat Application...")
    print("=" * 50)
    
    # Create directories
    create_directories()
    
    # Install dependencies
    if not install_dependencies():
        print("❌ Setup failed during dependency installation")
        sys.exit(1)
    
    # Check Ollama
    if not check_ollama():
        print("❌ Setup failed during Ollama check")
        print("\n📋 Manual steps needed:")
        print("1. Install Ollama: https://ollama.ai/download")
        print("2. Start Ollama: ollama serve")
        print("3. Pull model: ollama pull llama3.2")
        print("4. Run setup again: python setup.py")
        sys.exit(1)
    
    print("\n" + "=" * 50)
    print("🎉 Setup completed successfully!")
    print("\n📋 Next steps:")
    print("1. Activate virtual environment: source venv/bin/activate")
    print("2. Start the application: python main.py")
    print("   Or use the startup script: ./start.sh")
    print("3. Open your browser: http://localhost:8000")
    print("4. Upload a PDF and start chatting!")
    print("\n💡 Tips:")
    print("- Make sure Ollama is running before starting the app")
    print("- The first query might be slow as models load")
    print("- Use the virtual environment for all operations")
    print("- Check the logs if you encounter any issues")

if __name__ == "__main__":
    main()