# app/storygen.py
import random
from typing import List, Optional


# Simple template-based story generator.
# This is intentionally lightweight so the project runs without external APIs.
# You can later replace `generate_story` with a function that calls an LLM.


GENRE_INTROS = {
    "fantasy": ["In a land where the skies shimmered with color", "Beyond the ancient forest stands a hidden kingdom"],
    "sci-fi": ["On a station orbiting a distant planet", "In the neon-lit alleys of the megacity"]
}


MOOD_PHRASES = {
    "happy": ["filled with laughter", "bright and hopeful"],
    "dark": ["shrouded in silence", "heavy with secrets"],
}


CHARACTER_ACTIONS = [
    "found a mysterious map",
    "formed an uneasy alliance",
    "discovered a forgotten secret",
    "faced a difficult choice",
]


def pick_from(dict_like, key, default_pool):
    if key and key.lower() in dict_like:
        return random.choice(dict_like[key.lower()])
    return random.choice(default_pool)




def generate_title(genre: Optional[str], mood: Optional[str], characters: List[str]):
    pieces = []
    if genre:
        pieces.append(genre.title())
    if characters:
        pieces.append(characters[0].title())
    if mood:
        pieces.append(mood.title())
    if not pieces:
        pieces = ["A Short Story"]
    return " - ".join(pieces)




def generate_story(genre: Optional[str], mood: Optional[str], characters: List[str], prompt_extra: Optional[str] = None) -> str:
    """Compose a story using small building blocks.


    This is where you'd normally call an LLM. Keep the interface simple: inputs -> output string.
    """
    intro = pick_from(GENRE_INTROS, genre, ["Once upon a time", "Long ago, in a place much like ours"]) + "."
    mood_phrase = pick_from(MOOD_PHRASES, mood, ["It felt ordinary.", "An odd energy hung in the air."])


    body = []
    # introduce characters
    if characters:
        body.append(f"{names} were at the center of the tale, each with their own hopes and fears.")
    else:
        body.append("A nameless stranger walked into the story.")


    # a few random actions
    actions = random.sample(CHARACTER_ACTIONS, k=min(3, len(CHARACTER_ACTIONS)))
    for a in actions:
        body.append(f"They {a}.")


    # incorporate prompt_extra if provided
    if prompt_extra:
        body.append(prompt_extra)


    # small twist and resolution
    twist = "But the truth they sought was not what they expected."
    resolution = "In the end, they learned that courage changes people more than it changes fate."


    paragraphs = [intro, mood_phrase] + body + [twist, resolution]
    # join into readable paragraphs
    return "\n\n".join(paragraphs)
