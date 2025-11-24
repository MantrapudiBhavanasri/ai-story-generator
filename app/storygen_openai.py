# app/storygen_openai.py
import os
from typing import List, Optional
from dotenv import load_dotenv

load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")

# Note: we avoid creating the OpenAI client at import time.
# Instead we create it inside generate_story so the app can still start
# even if httpx or OpenAI is not perfectly installed. This yields
# a clearer runtime error when /generate is called.
def _make_client():
    try:
        from openai import OpenAI
    except Exception as e:
        raise RuntimeError("OpenAI SDK not installed or failed to import. Run `pip install openai`") from e

    if not OPENAI_API_KEY:
        raise RuntimeError("OPENAI_API_KEY not set. Add it to your .env or environment before using OpenAI generation.")
    try:
        return OpenAI(api_key=OPENAI_API_KEY)
    except TypeError as te:
        # The httpx/client compatibility problem often surfaces as a TypeError originating from OpenAI internals.
        msg = (
            "Failed to create OpenAI HTTP client. This usually means the installed 'httpx' library "
            "is incompatible with the installed 'openai' package. Try installing a compatible httpx, e.g.:\n\n"
            "    pip install 'httpx==0.23.3'\n\n"
            "Or reinstall openai and httpx together:\n\n"
            "    pip install --upgrade openai httpx\n\n"
            f"Original error: {te}"
        )
        raise RuntimeError(msg) from te

def build_prompt(genre: Optional[str], mood: Optional[str], characters: List[str], prompt_extra: Optional[str]):
    parts = [
        "Write a short original story with these constraints:",
        "- Length: 300-600 words.",
        "- Use simple but vivid language.",
        f"Genre: {genre or 'any'}.",
        f"Mood: {mood or 'neutral'}.",
        f"Characters: {', '.join(characters) if characters else 'none'}.",
    ]
    if prompt_extra:
        parts.append(f"Extra instruction: {prompt_extra}")
    parts.append("\nBegin the story below:\n")
    return "\n".join(parts)

def generate_story(genre: Optional[str], mood: Optional[str], characters: List[str], prompt_extra: Optional[str]):
    """
    Generates a story using OpenAI. Raises a clear RuntimeError if OpenAI isn't available or httpx is incompatible.
    """
    client = _make_client()  # may raise RuntimeError with helpful instructions
    prompt = build_prompt(genre, mood, characters, prompt_extra)

    # Create completion using the new OpenAI client API
    response = client.chat.completions.create(
        model=OPENAI_MODEL,
        messages=[
            {"role": "system", "content": "You are an assistant that writes high-quality short stories."},
            {"role": "user", "content": prompt}
        ],
        max_tokens=800,
        temperature=0.7
    )

    # response parsing for new SDK
    return response.choices[0].message.content.strip()

def generate_title(genre: Optional[str], mood: Optional[str], characters: List[str]):
    if characters:
        return f"{(genre or 'Story').title()} - {characters[0].title()}"
    return (genre or "Untitled Story").title()
