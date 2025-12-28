@echo off
REM LOCAL.LOGIC Deployment Script for Windows

echo 🏛️ LOCAL.LOGIC - Place Reasoning Engine
echo ========================================

REM Check Python version
echo Checking Python version...
python --version

REM Install dependencies
echo Installing dependencies...
pip install -r requirements.txt

REM Test app import
echo Testing app import...
python -c "import app; print('✅ App imports successfully')"

REM Run Streamlit app
echo Starting LOCAL.LOGIC...
echo 🌐 App will be available at: http://localhost:8501
echo 📝 Edit product.md in the sidebar to customize place intelligence
echo 🧠 Enter intents to analyze place-based reasoning
echo.
streamlit run app.py