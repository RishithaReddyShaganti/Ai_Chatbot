import os

import streamlit as st
from langchain_groq import ChatGroq


st.set_page_config(page_title="Minimal AI Chatbot")
st.title("Minimal AI Chatbot")
st.caption("Powered by Groq, LangChain, and Streamlit")

if "messages" not in st.session_state:
    st.session_state.messages = []

with st.sidebar:
    if st.button("Clear Chat"):
        st.session_state.messages = []
        st.rerun()

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

api_key = os.getenv("GROQ_API_KEY")

if prompt := st.chat_input("Type your message"):
    if not api_key:
        st.error("GROQ_API_KEY is not set. Add it as an environment variable and restart the app.")
    else:
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        llm = ChatGroq(model="openai/gpt-oss-20b", api_key=api_key)
        chat_history = [("system", "You are a helpful assistant.")]
        chat_history += [
            (message["role"], message["content"])
            for message in st.session_state.messages
        ]

        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                response = llm.invoke(chat_history)
            st.markdown(response.content)

        st.session_state.messages.append(
            {"role": "assistant", "content": response.content}
        )
