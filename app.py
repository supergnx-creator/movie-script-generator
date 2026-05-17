from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field
from pathlib import Path
import os

app = FastAPI(title="AI Screenplay Generator")

BASE_DIR = Path(__file__).parent
STATIC_DIR = BASE_DIR / "static"
app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")


class ScreenplayRequest(BaseModel):
    title: str = Field(..., min_length=2)
    genre: str = Field(..., min_length=2)
    logline: str = Field(..., min_length=10)
    tone: str = Field(default="cinematic")
    pages: int = Field(default=3, ge=1, le=20)


def _fallback_script(req: ScreenplayRequest) -> str:
    return f"""Title: {req.title}\nGenre: {req.genre}\nTone: {req.tone}\n\nFADE IN:\n\nEXT. OPENING IMAGE - NIGHT\nA moody establishing shot captures the world of \"{req.title}\".\n\nNARRATOR (V.O.)\n{req.logline}\n\nINT. PROTAGONIST'S APARTMENT - LATER\nThe protagonist discovers a choice that can change everything.\n\nPROTAGONIST\nIf I don't do this now, I never will.\n\nMENTOR\nThen write your own ending.\n\nMONTAGE\n- Obstacles rise.\n- Stakes escalate.\n- A hard truth is revealed.\n\nINT. FINAL CONFRONTATION - DAWN\nThe protagonist commits to the ultimate choice.\n\nPROTAGONIST\nThis is who I am.\n\nFADE OUT.\n\nTHE END\n"""


def _generate_with_openai(req: ScreenplayRequest) -> str:
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return _fallback_script(req)

    try:
        from openai import OpenAI

        client = OpenAI(api_key=api_key)
        prompt = (
            "Write a professionally formatted short screenplay excerpt. "
            f"Title: {req.title}. Genre: {req.genre}. Tone: {req.tone}. "
            f"Premise: {req.logline}. Target length: about {req.pages} pages. "
            "Use scene headings, action lines, and dialogue."
        )
        response = client.responses.create(
            model=os.getenv("OPENAI_MODEL", "gpt-4.1-mini"),
            input=prompt,
            temperature=0.8,
        )
        return response.output_text.strip()
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Generation failed: {exc}") from exc


@app.get("/", response_class=HTMLResponse)
def home() -> HTMLResponse:
    html = (STATIC_DIR / "index.html").read_text(encoding="utf-8")
    return HTMLResponse(content=html)


@app.post("/api/generate")
def generate_script(req: ScreenplayRequest):
    script = _generate_with_openai(req)
    return {"screenplay": script}
