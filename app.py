import streamlit as st
from chatbot import get_chatbot
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(page_title="Chatbot MVP", page_icon="🤖")

st.title("🤖 Local AI Chatbot")

if "chat" not in st.session_state:
    st.session_state.chat = get_chatbot()

if "messages" not in st.session_state:
    st.session_state.messages = []

# Display history
for msg in st.session_state.messages:
    st.chat_message(msg["role"]).write(msg["content"])

# User input
prompt = st.chat_input("Say something...")

if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    st.chat_message("user").write(prompt)

    response = st.session_state.chat.predict(input=prompt)

    st.session_state.messages.append({"role": "assistant", "content": response})
    st.chat_message("assistant").write(response)
