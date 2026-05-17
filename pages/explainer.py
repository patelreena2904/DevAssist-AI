import streamlit as st
import sys
import os
sys.path.append(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
)

from core.llm import call_claude

SYSTEM = """You are an expert code explainer.
Your job is to explain code in plain English
that even a beginner can understand.

Structure your explanation as:
1. What this code does (1-2 sentences overview)
2. Line by line or block by block breakdown
3. Key concepts used
4. A real world analogy if helpful

Never use unnecessary jargon.
Always be specific about what each part does."""


def explain_code(code: str, language: str) -> str:
    prompt = f"""Explain this {language} code clearly:

```{language}
{code}
```

Give a structured explanation that a beginner
can understand."""

    return call_claude(prompt, SYSTEM, max_tokens=1500)


def show_explainer():
    st.header("🔍 Code Explainer")
    st.markdown(
        "Paste any code and get a clear plain English "
        "explanation — line by line."
    )

    # language selector
    language = st.selectbox(
        "Programming Language:",
        ["Python", "JavaScript", "SQL", "Java",
         "C++", "TypeScript", "Other"]
    )

    # code input
    code = st.text_area(
        "Paste your code here:",
        placeholder="""# Example:
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)""",
        height=250,
        font_family="monospace"
    )

    # detail level
    detail = st.radio(
        "Explanation detail:",
        ["Simple — high level overview",
         "Detailed — line by line breakdown"],
        horizontal=True
    )

    col1, col2 = st.columns([1, 4])
    with col1:
        explain_btn = st.button(
            "🔍 Explain",
            type="primary",
            disabled=not code.strip()
        )

    if explain_btn:
        with st.spinner("Analyzing your code..."):
            if "Simple" in detail:
                system = SYSTEM + "\nKeep explanation brief — 3-5 sentences max."
            else:
                system = SYSTEM

            explanation = explain_code(code, language.lower())

        if "ERROR" in explanation:
            st.error(explanation)
        else:
            st.divider()
            st.markdown("### 📖 Explanation")
            st.markdown(explanation)

            # show original code with highlighting
            with st.expander("📋 Your Code"):
                st.code(code, language=language.lower())

            # download explanation
            st.download_button(
                "📥 Download Explanation",
                explanation,
                file_name="code_explanation.txt"
            )

    # example codes
    if not code:
        st.divider()
        st.markdown("### 📚 Try an example:")

        examples = {
            "Fibonacci (Recursion)": (
                "python",
                """def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

print(fibonacci(10))"""
            ),
            "List Comprehension": (
                "python",
                """numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
evens = [n for n in numbers if n % 2 == 0]
squared_evens = [n**2 for n in evens]
print(squared_evens)"""
            ),
            "SQL Join": (
                "sql",
                """SELECT students.name, grades.score
FROM students
INNER JOIN grades ON students.id = grades.student_id
WHERE grades.score > 80
ORDER BY grades.score DESC;"""
            )
        }

        for name, (lang, code_example) in examples.items():
            if st.button(f"Try: {name}"):
                st.session_state.example_code = code_example
                st.session_state.example_lang = lang
                st.rerun()

        if "example_code" in st.session_state:
            st.code(
                st.session_state.example_code,
                language=st.session_state.example_lang
            )