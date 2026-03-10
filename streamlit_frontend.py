import streamlit as st
import uuid
from langgraph_backend import chatbot
from langchain_core.messages import HumanMessage

# Create unique thread id
if "thread_id" not in st.session_state:
    st.session_state.thread_id = str(uuid.uuid4())

CONFIG = {"configurable": {"thread_id": st.session_state.thread_id}}

# Store chat history
if "message_history" not in st.session_state:
    st.session_state.message_history = []

# Load previous messages
for message in st.session_state.message_history:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
user_input = st.chat_input("Type here")

if user_input:

    # Show user message
    st.session_state.message_history.append(
        {"role": "user", "content": user_input}
    )

    with st.chat_message("user"):
        st.markdown(user_input)

    # Invoke chatbot
    response = chatbot.invoke(
        {"messages": [HumanMessage(content=user_input)]},
        config=CONFIG
    )

    ai_message = response["messages"][-1].content

    # Show assistant message
    st.session_state.message_history.append(
        {"role": "assistant", "content": ai_message}
    )

    with st.chat_message("assistant"):
        st.markdown(ai_message)