import os

def get_api_key() -> str:
    """Read the Claude API token from environment variables."""
    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        raise ValueError(
            "ANTHROPIC_API_KEY is not set. "
            "Copy .env.example to .env and set your API token."
        )
    return api_key
