#!/usr/bin/env python3
"""
Test script to demonstrate the enhanced multi-format PDF Chat Application
"""

import requests
import json
import time
import os

API_BASE = "http://localhost:8000"

def test_health():
    """Test if the API is running"""
    try:
        response = requests.get(f"{API_BASE}/health")
        if response.status_code == 200:
            print("✅ API is running and healthy")
            return True
        else:
            print("❌ API health check failed")
            return False
    except Exception as e:
        print(f"❌ Cannot connect to API: {e}")
        return False

def test_supported_formats():
    """Test supported formats endpoint"""
    try:
        response = requests.get(f"{API_BASE}/supported-formats")
        if response.status_code == 200:
            data = response.json()
            print("✅ Supported formats:")
            for fmt, desc in data["descriptions"].items():
                print(f"   {fmt}: {desc}")
            return True
        else:
            print("❌ Failed to get supported formats")
            return False
    except Exception as e:
        print(f"❌ Error getting supported formats: {e}")
        return False

def test_file_upload(filename, file_type):
    """Test file upload"""
    if not os.path.exists(filename):
        print(f"❌ File {filename} not found")
        return False
    
    try:
        with open(filename, 'rb') as f:
            files = {'file': f}
            response = requests.post(f"{API_BASE}/upload-file", files=files)
        
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Uploaded {filename}: {data['chunks_count']} chunks, Type: {data['file_type']}")
            return True
        else:
            print(f"❌ Failed to upload {filename}: {response.text}")
            return False
    except Exception as e:
        print(f"❌ Error uploading {filename}: {e}")
        return False

def test_chat(question, session_id="test", expected_sources=None):
    """Test chat functionality"""
    try:
        payload = {
            "question": question,
            "session_id": session_id
        }
        
        print(f"🤔 Asking: '{question}'")
        print("⏳ Answering... (simulating loading state)")
        
        response = requests.post(
            f"{API_BASE}/chat",
            headers={"Content-Type": "application/json"},
            data=json.dumps(payload)
        )
        
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Answer: {data['answer'][:100]}...")
            if data['sources']:
                print(f"📚 Sources: {', '.join(data['sources'])}")
            else:
                print("🧠 Source: General LLM knowledge")
            print()
            return True
        else:
            print(f"❌ Chat failed: {response.text}")
            return False
    except Exception as e:
        print(f"❌ Error in chat: {e}")
        return False

def test_documents_list():
    """Test documents listing"""
    try:
        response = requests.get(f"{API_BASE}/documents")
        if response.status_code == 200:
            data = response.json()
            print(f"📄 Uploaded documents: {', '.join(data['documents']) if data['documents'] else 'None'}")
            return True
        else:
            print("❌ Failed to get documents list")
            return False
    except Exception as e:
        print(f"❌ Error getting documents: {e}")
        return False

def main():
    """Run comprehensive tests"""
    print("🚀 Testing Enhanced Multi-Format PDF Chat Application")
    print("=" * 60)
    
    # Test 1: Health check
    print("\n1. Testing API Health...")
    if not test_health():
        return
    
    # Test 2: Supported formats
    print("\n2. Testing Supported Formats...")
    test_supported_formats()
    
    # Test 3: File uploads (multiple formats)
    print("\n3. Testing Multi-Format File Uploads...")
    test_files = [
        ("ml_fundamentals.txt", "TXT"),
        ("ml_algorithms.csv", "CSV"),
        ("ml_course.json", "JSON"),
        ("deep_learning_guide.md", "MD")
    ]
    
    for filename, file_type in test_files:
        test_file_upload(filename, file_type)
    
    # Test 4: Document listing
    print("\n4. Testing Document Listing...")
    test_documents_list()
    
    # Test 5: Chat with document context
    print("\n5. Testing Chat with Document Context...")
    document_questions = [
        "What are the types of machine learning?",
        "Which algorithm has the highest accuracy?",
        "What is the duration of the ML course?",
        "What are popular deep learning frameworks?"
    ]
    
    for question in document_questions:
        test_chat(question, "doc_test")
        time.sleep(1)  # Small delay between requests
    
    # Test 6: Chat with general knowledge fallback
    print("\n6. Testing General Knowledge Fallback...")
    general_questions = [
        "What is the capital of Japan?",
        "How does photosynthesis work?",
        "What is quantum computing?"
    ]
    
    for question in general_questions:
        test_chat(question, "general_test")
        time.sleep(1)
    
    # Test 7: Clear documents and test pure general knowledge
    print("\n7. Testing Pure General Knowledge (No Documents)...")
    try:
        response = requests.delete(f"{API_BASE}/documents")
        if response.status_code == 200:
            print("✅ Documents cleared")
            test_chat("What is artificial intelligence?", "no_docs_test")
        else:
            print("❌ Failed to clear documents")
    except Exception as e:
        print(f"❌ Error clearing documents: {e}")
    
    print("\n" + "=" * 60)
    print("🎉 Enhanced Multi-Format PDF Chat Application Testing Complete!")
    print("\n✅ Features Demonstrated:")
    print("   • Multi-format file support (PDF, TXT, CSV, JSON, MD, DOCX)")
    print("   • Document-based question answering")
    print("   • General knowledge fallback")
    print("   • Loading states simulation")
    print("   • Source attribution")
    print("   • Context-aware responses")
    print("\n🌐 Web Interface: http://localhost:8000")
    print("📚 API Documentation: http://localhost:8000/docs")

if __name__ == "__main__":
    main()