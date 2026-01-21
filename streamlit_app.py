import streamlit as st
import sqlite3
import time
from datetime import datetime

# Database setup
DB_FILE = "chat.db"

def init_db():
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL,
            message TEXT NOT NULL,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()

def add_message(username, message):
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute('INSERT INTO messages (username, message) VALUES (?, ?)', (username, message))
    conn.commit()
    conn.close()

def get_messages():
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute('SELECT username, message, timestamp FROM messages ORDER BY id ASC')
    data = c.fetchall()
    conn.close()
    return data

def clear_messages():
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute('DELETE FROM messages')
    conn.commit()
    conn.close()

# Page Config
st.set_page_config(page_title="Streamlit Chat", page_icon="💬", layout="centered")

# Custom CSS for premium look
st.markdown("""
<style>
    .stApp {
        background: linear-gradient(to right, #243949 0%, #517fa4 100%);
        color: white;
    }
    .stTextInput > div > div > input {
        border-radius: 20px;
        border: 1px solid rgba(255, 255, 255, 0.2);
        background-color: rgba(255, 255, 255, 0.1);
        color: white;
    }
    .stButton > button {
        border-radius: 20px;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        padding: 0.5rem 2rem;
        font-weight: 500;
    }
    h1 {
        text-align: center;
        margin-bottom: 2rem;
        text-shadow: 0 2px 4px rgba(0,0,0,0.2);
    }
</style>
""", unsafe_allow_html=True)

# Initialize DB
init_db()

# Session State for Username
if "username" not in st.session_state:
    st.session_state.username = ""

# Login Interface
if not st.session_state.username:
    st.title("Welcome to Streamlit Chat")
    with st.container():
        st.markdown("<div style='background: rgba(255,255,255,0.1); padding: 30px; border-radius: 20px; text-align: center; border: 1px solid rgba(255,255,255,0.2);'>", unsafe_allow_html=True)
        username_input = st.text_input("Enter your name to join:", key="username_input")
        if st.button("Join Chat") and username_input:
            st.session_state.username = username_input
            add_message("System", f"{username_input} has joined the chat.")
            st.rerun()
        st.markdown("</div>", unsafe_allow_html=True)

# Chat Interface
else:
    st.title(f"Global Chat 💬")
    st.caption(f"Logged in as: {st.session_state.username}")
    
    # Logout button
    if st.sidebar.button("Logout"):
        add_message("System", f"{st.session_state.username} has left the chat.")
        st.session_state.username = ""
        st.rerun()

    if st.sidebar.button("Clear All Chats"):
        clear_messages()
        st.rerun()

    # Display Messages
    messages = get_messages()
    
    chat_container = st.container()
    
    with chat_container:
        for username, msg, timestamp in messages:
            if username == st.session_state.username:
                with st.chat_message("user", avatar="👤"):
                    st.write(f"**You**: {msg}")
            else:
                with st.chat_message("assistant", avatar="🧑‍💻"):
                   st.write(f"**{username}**: {msg}")

    # Message Input
    with st.form(key="chat_form", clear_on_submit=True):
        user_input = st.text_input("Type a message...", placeholder="Say hello...", label_visibility="collapsed")
        send_button = st.form_submit_button("Send")
    
    if send_button and user_input:
        add_message(st.session_state.username, user_input)
        st.rerun()

    # Auto-refresh mechanism (Polling)
    # Reruns the script every 2 seconds to fetch new messages
    time.sleep(2)
    st.rerun()
