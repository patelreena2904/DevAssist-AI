import streamlit as st
import sys
import os
sys.path.append(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
)

from core.llm import call_claude

SYSTEM = """You are an expert code debugger.
When given broken code and an error message,
you identify the bug, explain why it occurs,
and provide the fixed code.

Always structure your response as:
## 🐛 Bug Found
[What the bug is]

## 🔍 Why It Happens
[Clear explanation of why this error occurs]

## ✅ Fixed Code
[The corrected code in a code block]

## 💡 What Changed
[Bullet points of exactly what you changed and why]

## 🛡️ Prevention Tip
[How to avoid this bug in future]"""


def debug_code(
    code: str,
    error: str,
    language: str
) -> str:
    prompt = f"""Debug this {language} code.

BROKEN CODE:
```{language}
{code}
```

ERROR MESSAGE:
{error if error else "No error message provided — find the logical bug"}

Find the bug, explain it clearly, and provide the fixed code."""

    return call_claude(prompt, SYSTEM, max_tokens=2000)


def show_debugger():
    st.header("🐛 Code Debugger")
    st.markdown(
        "Paste your broken code and error message. "
        "Get the bug fixed with a clear explanation."
    )

    language = st.selectbox(
        "Programming Language:",
        ["Python", "JavaScript", "SQL",
         "Java", "C++", "TypeScript"],
        key="debug_lang"
    )

    col1, col2 = st.columns(2)

    with col1:
        code = st.text_area(
            "🐛 Paste your broken code:",
            placeholder="""# Example broken code:
def divide(a, b):
    return a / b

result = divide(10, 0)
print(result)""",
            height=250
        )

    with col2:
        error = st.text_area(
            "❌ Paste the error message (optional):",
            placeholder="""Example:
ZeroDivisionError: division by zero
  File "main.py", line 2, in divide
    return a / b""",
            height=250
        )

    col1, col2 = st.columns([1, 4])
    with col1:
        debug_btn = st.button(
            "🔧 Debug",
            type="primary",
            disabled=not code.strip()
        )

    if debug_btn:
        with st.spinner("Finding and fixing the bug..."):
            result = debug_code(code, error, language.lower())

        if "ERROR" in result:
            st.error(result)
        else:
            st.divider()
            st.markdown(result)

            st.download_button(
                "📥 Download Debug Report",
                result,
                file_name="debug_report.txt"
            )

    # common bug examples
    if not code:
        st.divider()
        st.markdown("### 🧪 Try a buggy example:")

        bugs = {
            "Division by Zero": (
                "python",
                "def divide(a, b):\n    return a / b\n\nresult = divide(10, 0)",
                "ZeroDivisionError: division by zero"
            ),
            "Index Error": (
                "python",
                "my_list = [1, 2, 3]\nprint(my_list[5])",
                "IndexError: list index out of range"
            ),
            "Type Error": (
                "python",
                'name = "Reena"\nage = 22\nprint("Name: " + name + " Age: " + age)',
                'TypeError: can only concatenate str (not "int") to str'
            )
        }

        for bug_name, (lang, code_ex, error_ex) in bugs.items():
            if st.button(f"🐛 {bug_name}"):
                st.session_state.bug_code = code_ex
                st.session_state.bug_error = error_ex
                st.rerun()