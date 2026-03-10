import streamlit as st
import uuid
from langgraph_backend import chatbot
from langchain_core.messages import HumanMessage

# Unique thread id


# Initialize thread_id
if "thread_id" not in st.session_state:
    st.session_state.thread_id = str(uuid.uuid4())

CONFIG = {
    "configurable": {
        "thread_id": st.session_state.thread_id
    }
}


if "thread_id" not in st.session_state:
    st.session_state.thread_id = str(uuid.uuid4())

CONFIG = {"configurable": {"thread_id": st.session_state.thread_id}}

# Store history
if "message_history" not in st.session_state:
    st.session_state.message_history = []

# Load previous chat
for message in st.session_state.message_history:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

user_input = st.chat_input("Type here")

if user_input:

    # User message
    st.session_state.message_history.append(
        {"role": "user", "content": user_input}
    )

    with st.chat_message("user"):
        st.markdown(user_input)

    # Streaming response
    with st.chat_message("assistant"):

        stream = chatbot.stream(
            {"messages": [HumanMessage(content=user_input)]},
            config=CONFIG,
            stream_mode="messages"
        )

        ai_response = ""

        for message_chunk, metadata in stream:
            if message_chunk.content:
                ai_response += message_chunk.content
                st.write(message_chunk.content)

    # Save AI response
    st.session_state.message_history.append(
        {"role": "assistant", "content": ai_response}
    )