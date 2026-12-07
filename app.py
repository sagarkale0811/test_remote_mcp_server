
import streamlit as st
import asyncio
from src.agents.assistant import ask_agent

# 1. Page configuration
st.set_page_config(
    page_title="Enterprise AI Assistant",
    page_icon="🤖"
)

# 2. Application title
st.title("🤖 Enterprise AI Assistant")

st.caption("Powered by Groq, LangChain and MCP")

# 3. Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# 4. Display previous messages
for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.write(message["content"])

# 5. Chat input
prompt = st.chat_input("Ask me anything...")

if prompt:

    # Display user message
    with st.chat_message("user"):
        st.write(prompt)

    # Save user message
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    # Get response from Groq agent
    response = asyncio.run(ask_agent(prompt))

    # Display assistant response
    with st.chat_message("assistant"):
        st.write(response)

    # Save assistant message
    st.session_state.messages.append({
        "role": "assistant",
        "content": response
    })
