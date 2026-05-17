import streamlit as st
import sys
import os
sys.path.append(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
)

from core.llm import call_claude

SYSTEM = """You are an expert code generator.
When given a description of what code should do,
you write clean, efficient, well-commented code.

Always:
- Write production-quality code
- Add clear comments explaining key parts
- Handle edge cases and errors
- Follow best practices for the language
- Include a brief usage example at the end

Structure your response as:
## 📝 Understanding
[What you understood from the request]

## ✅ Generated Code
[The code in a properly formatted code block]

## 📖 How to Use
[Simple usage example]

## ⚡ Key Points
[Bullet points of important implementation decisions]"""


def generate_code(
    description: str,
    language: str,
    complexity: str
) -> str:
    prompt = f"""Generate {language} code for this requirement:

REQUIREMENT:
{description}

COMPLEXITY LEVEL: {complexity}

Write clean, well-commented, production-quality code."""

    return call_claude(prompt, SYSTEM, max_tokens=2000)


def show_generator():
    st.header("⚡ Code Generator")
    st.markdown(
        "Describe what you want to build. "
        "Get clean, working, commented code instantly."
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        language = st.selectbox(
            "Language:",
            ["Python", "JavaScript", "SQL",
             "Java", "TypeScript", "Bash"]
        )

    with col2:
        complexity = st.selectbox(
            "Complexity:",
            ["Beginner — simple and clear",
             "Intermediate — efficient",
             "Advanced — production ready"]
        )

    with col3:
        style = st.selectbox(
            "Style:",
            ["With comments",
             "Clean minimal",
             "With tests included"]
        )

    # description input
    description = st.text_area(
        "📝 Describe what you want to build:",
        placeholder="""Examples:
- A function that reads a CSV file and returns rows where age > 25
- A class that manages a student database with add, remove, search
- A REST API endpoint that accepts a name and returns a greeting
- A script that downloads a webpage and extracts all links""",
        height=150
    )

    col1, col2 = st.columns([1, 4])
    with col1:
        generate_btn = st.button(
            "⚡ Generate",
            type="primary",
            disabled=not description.strip()
        )

    if generate_btn:
        with st.spinner("Generating your code..."):
            result = generate_code(
                description,
                language,
                f"{complexity} — {style}"
            )

        if "ERROR" in result:
            st.error(result)
        else:
            st.divider()
            st.markdown(result)

            # copy button
            st.download_button(
                "📥 Download Code",
                result,
                file_name=f"generated_code.{language.lower()[:2]}"
            )

    # quick generation examples
    if not description:
        st.divider()
        st.markdown("### 💡 Quick examples:")

        quick = [
            "A Python function that checks if a string is a palindrome",
            "A Python class for a simple calculator with add subtract multiply divide",
            "A SQL query to find the top 5 highest paid employees per department",
            "A Python script that reads a JSON file and prints formatted output",
            "A function that validates an email address using regex"
        ]

        for q in quick:
            if st.button(f"⚡ {q[:50]}...", key=f"quick_{q[:20]}"):
                st.session_state.quick_desc = q
                st.rerun()

        if "quick_desc" in st.session_state:
            st.info(
                f"Selected: {st.session_state.quick_desc}"
            )