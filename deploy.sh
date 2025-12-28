#!/bin/bash

# LOCAL.LOGIC Deployment Script
echo "🏛️ LOCAL.LOGIC - Place Reasoning Engine"
echo "========================================"

# Check Python version
echo "Checking Python version..."
python --version

# Install dependencies
echo "Installing dependencies..."
pip install -r requirements.txt

# Test app import
echo "Testing app import..."
python -c "import app; print('✅ App imports successfully')"

# Run Streamlit app
echo "Starting LOCAL.LOGIC..."
echo "🌐 App will be available at: http://localhost:8501"
echo "📝 Edit product.md in the sidebar to customize place intelligence"
echo "🧠 Enter intents to analyze place-based reasoning"
echo ""
streamlit run app.py