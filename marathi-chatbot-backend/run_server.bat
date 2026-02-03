@echo off
echo Starting Marathi AI Chatbot Backend...
cd /d "%~dp0"
python -m uvicorn main:app --host 0.0.0.0 --port 5000
pause