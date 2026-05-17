import streamlit as st
import sys
import os
sys.path.append(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
)

from core.llm import call_claude

SYSTEM = """You are an expert code reviewer and analyzer.
When given a Python file's contents, you can:
- Explain what the entire file does
- Answer specific questions about the code
- Find potential bugs or improvements
- Explain specific functions or classes
- Review code quality and suggest improvements

Always be specific and reference actual line numbers
or function names from the provided code."""


def analyze_file(
    file_content: str,
    question: str
) -> str:
    prompt = f"""Here is a Python file:

```python
{file_content}
```

Question about this file:
{question}

Give a thorough, specific answer referencing
actual parts of the code."""

    return call_claude(prompt, SYSTEM, max_tokens=2000)


def show_file_analyzer():
    st.header("📁 File Analyzer")
    st.markdown(
        "Upload any Python file and ask questions about it. "
        "Understand any codebase instantly."
    )

    # file upload
    uploaded_file = st.file_uploader(
        "Upload a Python file (.py)",
        type=["py", "txt"],
        help="Upload any Python file to analyze"
    )

    if uploaded_file:
        # read file content
        file_content = uploaded_file.read().decode("utf-8")
        st.session_state.file_content = file_content
        st.session_state.filename = uploaded_file.name

        # show file stats
        lines = file_content.count('\n') + 1
        words = len(file_content.split())
        functions = file_content.count('def ')
        classes = file_content.count('class ')

        col1, col2, col3, col4 = st.columns(4)
        col1.metric("Lines", lines)
        col2.metric("Words", words)
        col3.metric("Functions", functions)
        col4.metric("Classes", classes)

        # show file content
        with st.expander(
            f"📄 View {uploaded_file.name}",
            expanded=False
        ):
            st.code(file_content, language="python")

        st.divider()

        # quick analysis buttons
        st.markdown("### ⚡ Quick Analysis")
        col1, col2, col3 = st.columns(3)

        with col1:
            if st.button("📖 Explain entire file"):
                st.session_state.file_question = (
                    "Explain what this entire file does. "
                    "What is its purpose? Walk through each "
                    "function and class."
                )
                st.rerun()

        with col2:
            if st.button("🐛 Find potential bugs"):
                st.session_state.file_question = (
                    "Review this code and find any potential "
                    "bugs, errors, or edge cases that aren't "
                    "handled. Be specific."
                )
                st.rerun()

        with col3:
            if st.button("⭐ Code quality review"):
                st.session_state.file_question = (
                    "Review the code quality. What's done well? "
                    "What could be improved? Any best practices "
                    "being violated?"
                )
                st.rerun()

        # custom question
        question = st.text_input(
            "💬 Ask anything about this file:",
            value=st.session_state.get("file_question", ""),
            placeholder="e.g. What does the calculate_accuracy function do?"
        )

        if st.button(
            "🔍 Analyze",
            type="primary",
            disabled=not question.strip()
        ):
            with st.spinner("Analyzing your file..."):
                result = analyze_file(file_content, question)

            st.divider()
            st.markdown("### 📊 Analysis")
            st.markdown(result)

            # clear question from session
            if "file_question" in st.session_state:
                del st.session_state.file_question

            st.download_button(
                "📥 Download Analysis",
                result,
                file_name="file_analysis.txt"
            )

    else:
        # show what this feature can do
        st.divider()
        st.markdown("### 🎯 What you can do:")
        col1, col2 = st.columns(2)

        with col1:
            st.markdown("""
**Upload any Python file and ask:**
- What does this file do?
- Explain the `calculate` function
- Find bugs in my code
- How can I improve this?
            """)

        with col2:
            st.markdown("""
**Perfect for:**
- Understanding someone else's code
- Reviewing your own code
- Learning from existing projects
- Quick code audits
            """)