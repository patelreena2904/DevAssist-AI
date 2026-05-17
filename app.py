import streamlit as st

st.set_page_config(
    page_title="DevAssist AI",
    page_icon="💻",
    layout="wide",
    initial_sidebar_state="expanded"
)

from pages.chat import show_chat
from pages.explainer import show_explainer
from pages.debugger import show_debugger
from pages.generator import show_generator
from pages.file_analyzer import show_file_analyzer


def main():
    with st.sidebar:
        st.markdown("## 💻 DevAssist AI")
        st.markdown("*Your AI coding workspace*")
        st.divider()

        page = st.radio(
            "Choose a tool:",
            [
                "🏠 Home",
                "💬 AI Chat",
                "🔍 Code Explainer",
                "🐛 Code Debugger",
                "⚡ Code Generator",
                "📁 File Analyzer"
            ]
        )

        st.divider()
        # st.markdown("**Powered by Claude AI**")
        st.markdown("**Built by Reena Patel**")

    if page == "🏠 Home":
        show_home()
    elif page == "💬 AI Chat":
        show_chat()
    elif page == "🔍 Code Explainer":
        show_explainer()
    elif page == "🐛 Code Debugger":
        show_debugger()
    elif page == "⚡ Code Generator":
        show_generator()
    elif page == "📁 File Analyzer":
        show_file_analyzer()


def show_home():
    st.title("💻 DevAssist AI")
    st.markdown(
        "### Your AI-powered coding workspace — "
        "completely free."
    )

    st.divider()

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("### 💬 AI Chat")
        st.markdown(
            "Chat with an AI that understands code. "
            "Ask any programming question and get "
            "instant expert answers."
        )

    with col2:
        st.markdown("### 🔍 Code Explainer")
        st.markdown(
            "Paste any code and get a clear plain "
            "English explanation — line by line. "
            "Perfect for learning."
        )

    with col3:
        st.markdown("### 🐛 Code Debugger")
        st.markdown(
            "Paste broken code and error message. "
            "Get the bug identified, explained, "
            "and fixed instantly."
        )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("### ⚡ Code Generator")
        st.markdown(
            "Describe what you want to build. "
            "Get clean, commented, working code "
            "in any programming language."
        )

    with col2:
        st.markdown("### 📁 File Analyzer")
        st.markdown(
            "Upload any Python file and ask "
            "questions about it. Understand "
            "any codebase instantly."
        )

    with col3:
        st.markdown("### 🆓 100% Free")
        st.markdown(
            "No signup. No payment. "
            "Just powerful AI coding tools "
            "whenever you need them."
        )

    st.divider()
    st.info(
        "👈 Select any tool from the sidebar to get started"
    )


if __name__ == "__main__":
    main()