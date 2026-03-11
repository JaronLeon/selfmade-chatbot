@echo off
title Qwen Chatbot Multi-Step Setup

:: STEP 1 - CYAN (Aqua)
color 0B
echo ==============================================
echo    STEP 1: Starting Docker Container...
echo ==============================================
docker run -d -p 11434:11434 --name ollama ollama/ollama
if %errorlevel% neq 0 (
    echo [INFO] Container 'ollama' already exists or Docker is inactive.
)
timeout /t 3 >nul

:: STEP 2 - YELLOW
color 0E
echo.
echo ==============================================
echo    STEP 2: Pulling Qwen 3.5 (2B)...
echo    (Downloading model to Docker container)
echo ==============================================
docker exec ollama ollama pull qwen3.5:2b
echo [SUCCESS] Model pulled successfully.
timeout /t 3 >nul

:: STEP 3 - GREEN
color 0A
echo.
echo ==============================================
echo    STEP 3: Installing Python Dependencies...
echo ==============================================
pip install streamlit ollama streamlit-mic-recorder pyttsx3 pywin32 gTTS
echo [SUCCESS] Libraries installed.
timeout /t 3 >nul

:: FINAL - WHITE/BRIGHT
color 0F
echo.
echo ==============================================
echo    ✨ SETUP COMPLETE! ✨
echo ==============================================
echo.
echo 1. Ensure Docker Desktop is running.
echo 2. Run: streamlit run chatbot.py
echo.
echo Press any key to close this window...
pause >nul
exit
