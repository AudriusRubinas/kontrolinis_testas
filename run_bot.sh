#!/bin/bash

# Training Bot Runner Script
# This script helps you start the training routine chatbot

echo "🚀 Starting Training Routine Chatbot..."
echo "========================================"

# Check if virtual environment exists and activate it
if [ -d ".venv" ]; then
    echo "📦 Activating virtual environment..."
    source .venv/bin/activate
fi

# Check if required packages are installed
echo "🔍 Checking dependencies..."
python -c "import streamlit, requests" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "❌ Missing dependencies. Installing..."
    pip install -r requirements.txt
fi

# Run the test script first
echo "🧪 Running setup tests..."
python test_setup.py

echo ""
echo "🌐 Starting Streamlit application..."
echo "The app will open in your default web browser."
echo "If it doesn't open automatically, go to: http://localhost:8501"
echo ""
echo "To stop the application, press Ctrl+C in this terminal."
echo ""

# Start the Streamlit app
streamlit run training_bot.py