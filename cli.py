# cli.py
import typer
from app import storygen_openai
from app.database import SessionLocal
from app import crud

app = typer.Typer(help="CLI for the AI Story Generator")

@app.command()
def gen(
    title: str = typer.Option(None, help="Title for the story"),
    genre: str = typer.Option(None, help="Genre (fantasy, sci-fi, etc.)"),
    mood: str = typer.Option(None, help="Mood (happy, dark, etc.)"),
    characters: str = typer.Option(None, help="Comma-separated characters (e.g. 'Asha,Rohan')"),
    prompt_extra: str = typer.Option(None, help="Extra textual hint to bias the generation"),
    save: bool = typer.Option(True, help="Save the generated story to the DB")
):
    """
    Generate a story using the same storygen module used by the API.
    """
    char_list = [c.strip() for c in characters.split(",")] if characters else []
    content = storygen_openai.generate_story(genre, mood, char_list, prompt_extra)
    generated_title = title or storygen_openai.generate_title(genre, mood, char_list)

    typer.secho("\n--- Story ---\n", fg=typer.colors.GREEN, bold=True)
    typer.secho(f"Title: {generated_title}\n", bold=True)
    typer.echo(content)

    if save:
        db = SessionLocal()
        try:
            saved = crud.create_story(db, title=generated_title, genre=genre or "", mood=mood or "", characters=char_list, content=content)
            typer.secho(f"\nSaved with id {saved.id}", fg=typer.colors.BLUE)
        finally:
            db.close()

if __name__ == "__main__":
    app()
