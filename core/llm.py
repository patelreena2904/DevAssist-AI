import anthropic
from dotenv import load_dotenv

load_dotenv()

# haiku for cost efficiency
MODEL = "claude-haiku-4-5-20251001"

client = anthropic.Anthropic()


def call_claude(
    prompt: str,
    system: str,
    max_tokens: int = 2048,
    temperature: float = 0.3
) -> str:
    """
    Central function for all Claude API calls.
    Temperature 0.3 — low enough for accurate
    code output, slight variation for explanations.
    """
    try:
        message = client.messages.create(
            model=MODEL,
            max_tokens=max_tokens,
            temperature=temperature,
            system=system,
            messages=[
                {"role": "user", "content": prompt}
            ]
        )
        return message.content[0].text

    except anthropic.RateLimitError:
        return "ERROR: Rate limited. Please wait a moment."
    except anthropic.APIConnectionError:
        return "ERROR: Connection failed. Check internet."
    except anthropic.AuthenticationError:
        return "ERROR: Invalid API key. Check .env file."
    except Exception as e:
        return f"ERROR: {e}"


def call_claude_streaming(
    prompt: str,
    system: str,
    max_tokens: int = 2048
):
    """
    Streaming version for chat interface.
    Returns stream object for real-time display.
    """
    return client.messages.stream(
        model=MODEL,
        max_tokens=max_tokens,
        temperature=0.3,
        system=system,
        messages=[
            {"role": "user", "content": prompt}
        ]
    )