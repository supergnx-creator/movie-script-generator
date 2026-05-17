# AI Screenplay Generator

A simple web app that generates screenplay drafts from a title, genre, and logline.

## Features
- FastAPI backend with a JSON API endpoint.
- Single-page frontend for screenplay prompt input.
- OpenAI integration when `OPENAI_API_KEY` is configured.
- Local fallback generator when no API key is set.

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app:app --reload
```

Open http://127.0.0.1:8000.

## API

`POST /api/generate`

Example body:

```json
{
  "title": "Neon Vow",
  "genre": "Sci-Fi Thriller",
  "logline": "A memory thief must recover her own stolen past before a citywide blackout erases identity itself.",
  "tone": "gritty and emotional",
  "pages": 4
}
```
