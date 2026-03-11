import streamlit as st
from ollama import Client
from streamlit_mic_recorder import speech_to_text
import pyttsx3
import re
from datetime import datetime

# 1. Connect to Docker container named 'ollama'
client = Client(host='http://localhost:11434')

st.set_page_config(page_title="Qwen Ultimate AI", page_icon="⚙️", layout="wide")

# --- UI Styling ---
st.markdown("""
    <style>
    .stChatMessage { border-radius: 12px; margin-bottom: 10px; }
    .console-box { font-family: 'Courier New'; background: #1e1e1e; color: #00ff00; padding: 10px; border-radius: 5px; height: 300px; overflow-y: auto; white-space: pre-wrap; }
    [data-testid="column"] { display: flex; align-items: center; }
    </style>
    """, unsafe_allow_html=True)

# --- Helper Functions ---
def add_log(msg):
    if "logs" not in st.session_state: st.session_state.logs = []
    st.session_state.logs.append(f"[{datetime.now().strftime('%H:%M:%S')}] {msg}")

def speak_offline(text, gender, speed):
    clean = re.sub(r'[^\x00-\x7F]+', '', text) 
    clean = re.sub(r'[*#_`]', '', clean)         
    try:
        engine = pyttsx3.init()
        voices = engine.getProperty('voices')
        # Updated to ensure female voice is picked if exists
        idx = 1 if gender == "Female" and len(voices) > 1 else 0
        engine.setProperty('voice', voices[idx].id)
        engine.setProperty('rate', speed)
        engine.say(clean)
        engine.runAndWait()
        engine.stop()
    except Exception as e:
        add_log(f"Voice Error: {e}")

# --- Session Initialization ---
if "messages" not in st.session_state: st.session_state.messages = []
if "lock" not in st.session_state: st.session_state.lock = ""
# CHANGED: Updated initialization log for the 'ollama' container
if "logs" not in st.session_state: st.session_state.logs = ["System Initialized. Connected to container: ollama"]

# --- Sidebar ---
with st.sidebar:
    st.title("⚙️ Settings")
    
    st.subheader("🤖 Model Selection")
    try:
        available_models = [m['name'] for m in client.list()['models']]
        selected_model = st.selectbox("Active Model:", available_models, index=0)
    except:
        selected_model = "qwen3.5:2b"
        # CHANGED: Updated error message
        st.error("Could not fetch models from 'ollama' container.")

    with st.expander("🎙️ Voice Controls"):
        v_gender = st.radio("Voice Gender:", ["Male", "Female"], index=0)
        v_speed = st.slider("Speed:", 100, 400, 250)
        if st.button("🛑 Stop Speaking", use_container_width=True):
            try: pyttsx3.init().stop()
            except: pass

    with st.expander("🛠️ Developer CMD"):
        cmd = st.text_input("Ollama Command:")
        if st.button("Run"):
            if "list" in cmd.lower():
                res = client.list()
                add_log(f"Models: {[m['name'] for m in res['models']]}")
            elif "ps" in cmd.lower():
                add_log(f"Active: {client.ps()}")

    st.divider()
    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state.messages = []
        st.session_state.lock = ""
        add_log("Chat Cleared.")
        st.rerun()

# --- Main Layout ---
chat_tab, dev_tab = st.tabs(["💬 Chat", "📜 Logs"])

with chat_tab:
    # CHANGED: Dynamic title based on selection
    st.title(f"🤖 {selected_model}, Your personal AI Assistant!")
    
    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    st.divider()

    # Input Row
    c1, c2, c3 = st.columns([0.7, 0.1, 0.2])
    with c1:
        user_text = st.text_input("Ask something...", key="in_box", label_visibility="collapsed")
    with c2:
        v_text = speech_to_text(language='en', start_prompt="🎤Speak", stop_prompt="⏹️listening...", key='mic')
    with c3:
        read_btn = st.button("🔊 Read")

    # --- Interaction Logic ---
    prompt = v_text if v_text else user_text

    if prompt and prompt != st.session_state.lock:
        st.session_state.lock = prompt
        st.session_state.messages.append({"role": "user", "content": prompt})
        add_log(f"Prompt sent: {prompt[:30]}...")
        
        with st.chat_message("user"):
            st.markdown(prompt)
            
        with st.chat_message("assistant"):
            thinking_msg = st.empty()
            thinking_msg.info(f"🤔 {selected_model} is thinking...")
            
            res_p = st.empty()
            full_res = ""
            
            # Start streaming from Docker Ollama
            response_stream = client.chat(model=selected_model, messages=st.session_state.messages, stream=True)
            
            for chunk in response_stream:
                if len(full_res) > 3:
                    thinking_msg.empty() 
                
                content = chunk['message']['content']
                full_res += content
                res_p.markdown(full_res + "▌")
            
            thinking_msg.empty() # Safety clear
            res_p.markdown(full_res)
        
        st.session_state.messages.append({"role": "assistant", "content": full_res})
        
        if v_text:
            speak_offline(full_res, v_gender, v_speed)
        st.rerun()

    if read_btn and st.session_state.messages:
        speak_offline(st.session_state.messages[-1]["content"], v_gender, v_speed)

with dev_tab:
    st.subheader("System Logs")
    log_content = "\n".join(st.session_state.logs[::-1])
    st.markdown(f'<div class="console-box">{log_content}</div>', unsafe_allow_html=True)
