# Minimal AI Chatbot

A small chatbot built with Streamlit, LangChain, and the Groq API.

## Features

- Chat interface with Streamlit
- Groq-powered responses through LangChain
- Conversation history for the current app session
- **Clear Chat** button to start again

## Technologies

- Python
- Streamlit
- LangChain (`langchain-groq`)
- Groq API

## Project structure

```
minimal-ai-chatbot/
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation

1. Create and activate a virtual environment (optional but recommended).
2. Install the dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Create a Groq API key from the [Groq Console](https://console.groq.com/keys).
4. Set the key as an environment variable. In PowerShell for the current terminal:

   ```powershell
   $env:GROQ_API_KEY="your_groq_api_key"
   ```

   Do not put the key in `app.py` or commit it to GitHub. The `.gitignore` also excludes common local secret files.

## Run the app

```bash
streamlit run app.py
```

## How it works

1. You type a message in the Streamlit chat box.
2. The message and previous chat messages are sent to LangChain.
3. LangChain calls Groq's `openai/gpt-oss-20b` chat model.
4. The response is shown in the browser and saved in Streamlit session state.

For example, type `Explain Python lists simply`, and the chatbot replies in the chat window. Click **Clear Chat** to erase the session history and begin a new conversation.
