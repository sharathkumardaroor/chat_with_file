#!/usr/bin/env python3
"""
Test script for PDF Chat Application API
"""

import requests
import json
import time
import os

API_BASE = "http://localhost:8000"

def test_health():
    """Test health endpoint"""
    print("🔍 Testing health endpoint...")
    try:
        response = requests.get(f"{API_BASE}/health")
        if response.status_code == 200:
            print("✅ Health check passed")
            return True
        else:
            print(f"❌ Health check failed: {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to API. Make sure the server is running.")
        return False

def test_documents_list():
    """Test documents list endpoint"""
    print("🔍 Testing documents list...")
    try:
        response = requests.get(f"{API_BASE}/documents")
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Documents list: {data['documents']}")
            return True
        else:
            print(f"❌ Documents list failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Documents list error: {e}")
        return False

def test_chat_without_pdf():
    """Test chat without uploading PDF"""
    print("🔍 Testing chat without PDF...")
    try:
        payload = {
            "question": "What is this document about?",
            "session_id": "test_session"
        }
        response = requests.post(f"{API_BASE}/chat", json=payload)
        if response.status_code == 400:
            print("✅ Chat correctly rejected (no PDF uploaded)")
            return True
        else:
            print(f"❌ Chat should have failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Chat test error: {e}")
        return False

def create_sample_pdf():
    """Create a simple sample PDF for testing"""
    try:
        from reportlab.pdfgen import canvas
        from reportlab.lib.pagesizes import letter
        
        filename = "sample_test.pdf"
        c = canvas.Canvas(filename, pagesize=letter)
        
        # Add some content
        c.drawString(100, 750, "Sample PDF Document for Testing")
        c.drawString(100, 720, "This is a test document created for the PDF Chat Application.")
        c.drawString(100, 690, "It contains information about artificial intelligence and machine learning.")
        c.drawString(100, 660, "AI is transforming various industries including healthcare, finance, and education.")
        c.drawString(100, 630, "Machine learning algorithms can process large amounts of data efficiently.")
        c.drawString(100, 600, "Natural language processing enables computers to understand human language.")
        
        c.save()
        print(f"✅ Created sample PDF: {filename}")
        return filename
    except ImportError:
        print("⚠️  reportlab not installed, skipping PDF creation test")
        return None

def test_pdf_upload():
    """Test PDF upload functionality"""
    print("🔍 Testing PDF upload...")
    
    # Try to create a sample PDF
    pdf_file = create_sample_pdf()
    if not pdf_file:
        print("⚠️  Skipping PDF upload test (no sample PDF)")
        return False
    
    try:
        with open(pdf_file, 'rb') as f:
            files = {'file': (pdf_file, f, 'application/pdf')}
            response = requests.post(f"{API_BASE}/upload-pdf", files=files)
        
        if response.status_code == 200:
            data = response.json()
            print(f"✅ PDF upload successful: {data['message']}")
            print(f"   Chunks processed: {data['chunks_count']}")
            
            # Clean up
            os.remove(pdf_file)
            return True
        else:
            print(f"❌ PDF upload failed: {response.status_code}")
            print(f"   Response: {response.text}")
            return False
    except Exception as e:
        print(f"❌ PDF upload error: {e}")
        return False
    finally:
        # Clean up file if it exists
        if os.path.exists(pdf_file):
            os.remove(pdf_file)

def test_chat_with_pdf():
    """Test chat after uploading PDF"""
    print("🔍 Testing chat with PDF...")
    try:
        payload = {
            "question": "What is this document about?",
            "session_id": "test_session"
        }
        response = requests.post(f"{API_BASE}/chat", json=payload)
        
        if response.status_code == 200:
            data = response.json()
            print("✅ Chat successful")
            print(f"   Answer: {data['answer'][:100]}...")
            print(f"   Sources: {data['sources']}")
            return True
        else:
            print(f"❌ Chat failed: {response.status_code}")
            print(f"   Response: {response.text}")
            return False
    except Exception as e:
        print(f"❌ Chat error: {e}")
        return False

def main():
    """Run all tests"""
    print("🚀 Starting API Tests")
    print("=" * 50)
    
    tests = [
        ("Health Check", test_health),
        ("Documents List", test_documents_list),
        ("Chat Without PDF", test_chat_without_pdf),
        ("PDF Upload", test_pdf_upload),
        ("Chat With PDF", test_chat_with_pdf),
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        print(f"\n📋 {test_name}")
        print("-" * 30)
        if test_func():
            passed += 1
        time.sleep(1)  # Small delay between tests
    
    print("\n" + "=" * 50)
    print(f"🎯 Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! The API is working correctly.")
    else:
        print("⚠️  Some tests failed. Check the output above for details.")
        print("\n💡 Common issues:")
        print("- Make sure the server is running (python main.py)")
        print("- Ensure Ollama is running (ollama serve)")
        print("- Check that llama3.2 model is available (ollama list)")

if __name__ == "__main__":
    main()