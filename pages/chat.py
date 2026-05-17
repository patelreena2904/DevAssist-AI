import streamlit as st
import sys
import os
import anthropic
sys.path.append(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
)

from dotenv import load_dotenv
load_dotenv()

MODEL = "claude-haiku-4-5-20251001"
client = anthropic.Anthropic()

SYSTEM = """You are DevAssist AI — an expert coding assistant.
You help developers with:
- Explaining code in plain English
- Debugging errors and fixing bugs
- Writing clean, efficient code
- Answering programming questions

Always format code with proper markdown code blocks.
Be concise but thorough. Use examples when helpful.
When showing code, always specify the language.
Example: ```python, ```javascript, ```sql"""


def show_chat():
    st.header("💬 AI Coding Chat")
    st.markdown(
        "Chat with your AI coding assistant. "
        "Ask anything about code."
    )

    # initialize chat history
    if "chat_messages" not in st.session_state:
        st.session_state.chat_messages = []

    # display chat history
    for message in st.session_state.chat_messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # chat input
    if prompt := st.chat_input(
        "Ask anything about code... "
        "e.g. 'What is a decorator in Python?'"
    ):
        # display user message
        with st.chat_message("user"):
            st.markdown(prompt)

        # add to history
        st.session_state.chat_messages.append({
            "role": "user",
            "content": prompt
        })

        # build full conversation for context
        messages_for_api = [
            {
                "role": m["role"],
                "content": m["content"]
            }
            for m in st.session_state.chat_messages
        ]

        # stream response
        with st.chat_message("assistant"):
            response_placeholder = st.empty()
            full_response = ""

            try:
                with client.messages.stream(
                    model=MODEL,
                    max_tokens=2048,
                    temperature=0.3,
                    system=SYSTEM,
                    messages=messages_for_api
                ) as stream:
                    for text in stream.text_stream:
                        full_response += text
                        response_placeholder.markdown(
                            full_response + "▌"
                        )

                response_placeholder.markdown(full_response)

            except Exception as e:
                full_response = f"Error: {e}"
                response_placeholder.error(full_response)

        # add assistant response to history
        st.session_state.chat_messages.append({
            "role": "assistant",
            "content": full_response
        })

    # clear chat button
    if st.session_state.chat_messages:
        if st.button("🗑️ Clear Chat"):
            st.session_state.chat_messages = []
            st.rerun()

    # example prompts
    if not st.session_state.chat_messages:
        st.markdown("### 💡 Try these:")
        examples = [
            "Explain what a Python decorator is",
            "What is the difference between list and tuple?",
            "How does async/await work in Python?",
            "What is Big O notation?",
            "Explain REST API in simple terms"
        ]
        for example in examples:
            if st.button(example, key=f"ex_{example}"):
                st.session_state.chat_messages.append({
                    "role": "user",
                    "content": example
                })
                st.rerun()