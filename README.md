# selfmade-chatbot
This is a simple tutorial on how to create your own AI chatbot using Ollama and Qwen 3.5 that runs offline on your own gpu! This project will guide you on everything, from installing dependencies all the way to creating an interactable AI. It also features a simple text-to-speech and speech-to-text.

------------------------------
🤖 Qwen 3.5 Ultimate Voice AssistantA ChatGPT-style Offline AI with STT, TTS, and Docker Integration
This project is a fully functional, offline AI Chatbot with a professional UI. It uses Ollama as the model engine, Qwen 3.5 as the brain, and Streamlit for a beautiful, responsive web interface.
------------------------------
🚀 Features

* ChatGPT-Style UI: Clean, linear chat flow with "Thinking..." indicators.
* Voice Mode: Integrated Microphone for Speech-to-Text (STT).
* Instant Response: High-speed Offline Text-to-Speech (TTS) using your system's native voice engine.
* Voice Customization: Toggle between Male/Female voices and adjust Speech Speed via a sidebar.
* Developer Console: Built-in tab for system logs and running raw Ollama CMDs.
* Model Swapper: Dynamically switch between any models installed in your Docker container.

**YOU CAN USE install.bat TO INSTALL ALL DEPENDENCIES. DOCKER AND PYTHON ARE NECESSARY PREREQUISITES**
------------------------------
🛠️ Phase 1: Software Requirements
Before running the code, ensure you have the following installed on your machine:

   1. Python 3.10+: Download Python (Check "Add Python to PATH" during installation).
   2. Docker Desktop: Download Docker.
   3. Ollama: [Download Ollama](https://ollama.com/download).

------------------------------
📦 Phase 2: Setting up the AI Engine (Docker)
We run the AI inside a Docker container named ollama to keep it isolated and high-performance.

   1. Start the Container:
   Open your terminal/CMD and run:
   
   docker run -d -p 11434:11434 --name ollama ollama/ollama
   
   2. Download the Brain (Qwen 3.5):
   Pull the specific 2B model used in this project:
   
   docker exec ollama ollama pull qwen3.5:2b
   
   3. (Optional) Download Llama 3:
   
   docker exec ollama ollama pull llama3
   
   
------------------------------
🐍 Phase 3: Python Dependencies
Navigate to your project folder in CMD and install the required libraries:

pip install streamlit ollama streamlit-mic-recorder pyttsx3 pywin32 gTTS

Note for Windows Users: If you see a ModuleNotFoundError: No module named 'pywintypes', run pip install pywin32 again and restart your terminal to refresh the environment.

------------------------------
🏃 Phase 4: Launching the App
To start the chatbot UI, run the **run.bat** file. Otherwise, open cmd and run:

python -m streamlit run app.py

The app will automatically launch in your browser at http://localhost:8501 (dont worry, this will automatically launch).
------------------------------
⚙️ How to Use

   1. Text Chat: Type in the box and hit Enter. The bot responds with text.
   2. Voice Chat: Click the 🎤 icon. Speak your prompt and click ⏹️. The bot will process your voice and read the answer back to you instantly.
   3. Settings: Click the ⚙️ Settings icon in the sidebar to switch genders or adjust speed.
   4. Logs: Switch to the 📜 Logs tab to see real-time communication with the Docker container.

------------------------------
📁 Project Structure

* app.py: The main Python script.
* README.md: This setup guide.
* .gitignore: Prevents temporary files from being uploaded.

------------------------------
Powered by Ollama & Streamlit
------------------------------


