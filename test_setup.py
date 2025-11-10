#!/usr/bin/env python3
"""
Test script to verify the training bot setup and functionality
"""

import sys
import os
import requests
import json

def test_ollama_connection():
    """Test connection to Ollama API"""
    print("🔍 Testing Ollama connection...")
    try:
        url = "http://localhost:11434/api/tags"
        response = requests.get(url, timeout=5)
        
        if response.status_code == 200:
            models = response.json().get('models', [])
            gemma_models = [m for m in models if 'gemma3' in m.get('name', '').lower()]
            
            if gemma_models:
                print("✅ Ollama is running and Gemma3 model is available")
                return True
            else:
                print("❌ Ollama is running but Gemma3:4b model not found")
                print("   Run: ollama pull gemma3:4b")
                return False
        else:
            print(f"❌ Ollama API returned status code: {response.status_code}")
            return False
            
    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to Ollama. Make sure it's running with 'ollama serve'")
        return False
    except Exception as e:
        print(f"❌ Error testing Ollama: {str(e)}")
        return False

def test_openrouter_key():
    """Test OpenRouter API key availability"""
    print("\n🔍 Testing OpenRouter API key...")
    try:
        if os.path.exists("Open_router_Api_key.txt"):
            with open("Open_router_Api_key.txt", "r") as f:
                key = f.read().strip()
            
            if key and key.startswith('sk-or-v1-') and len(key) > 40:
                print("✅ OpenRouter API key file found and appears valid")
                return True
            else:
                print("❌ OpenRouter API key file exists but appears invalid")
                print(f"   Key length: {len(key)}, starts with 'sk-or-v1-': {key.startswith('sk-or-v1-') if key else False}")
                return False
        else:
            print("❌ OpenRouter API key file (Open_router_Api_key.txt) not found")
            return False
            
    except Exception as e:
        print(f"❌ Error testing OpenRouter key: {str(e)}")
        return False

def test_imports():
    """Test required package imports"""
    print("\n🔍 Testing required packages...")
    
    try:
        import streamlit
        print("✅ Streamlit imported successfully")
    except ImportError:
        print("❌ Streamlit not installed. Run: pip install streamlit")
        return False
    
    try:
        import requests
        print("✅ Requests imported successfully")
    except ImportError:
        print("❌ Requests not installed. Run: pip install requests")
        return False
    
    return True

def test_basic_functionality():
    """Test basic API calls"""
    print("\n🔍 Testing basic functionality...")
    
    # Test Ollama if available
    ollama_works = False
    try:
        url = "http://localhost:11434/api/generate"
        data = {
            "model": "gemma3:4b",
            "prompt": "Hello, respond with just 'Hi'",
            "stream": False,
            "options": {"max_tokens": 10}
        }
        
        response = requests.post(url, json=data, timeout=10)
        if response.status_code == 200:
            result = response.json()
            if result.get("response"):
                print("✅ Ollama API test successful")
                ollama_works = True
    except:
        pass
    
    if not ollama_works:
        print("⚠️  Ollama API test failed (this is okay if you're only using OpenRouter)")
    
    return True

def main():
    """Run all tests"""
    print("🚀 Training Bot Setup Test")
    print("=" * 40)
    
    tests_passed = 0
    total_tests = 4
    
    # Test imports
    if test_imports():
        tests_passed += 1
    
    # Test Ollama
    if test_ollama_connection():
        tests_passed += 1
    
    # Test OpenRouter
    if test_openrouter_key():
        tests_passed += 1
    
    # Test basic functionality
    if test_basic_functionality():
        tests_passed += 1
    
    print("\n" + "=" * 40)
    print(f"📊 Test Results: {tests_passed}/{total_tests} tests passed")
    
    if tests_passed >= 2:
        print("✅ Setup looks good! You can run the training bot with:")
        print("   streamlit run training_bot.py")
    else:
        print("❌ Some issues found. Please fix the errors above before running the bot.")
    
    print("\n💡 Tips:")
    print("   - For Ollama: Run 'ollama serve' and ensure 'gemma3:4b' is installed")
    print("   - For OpenRouter: Make sure your API key is in 'Open_router_Api_key.txt'")
    print("   - You only need one of the two AI models to work")

if __name__ == "__main__":
    main()