# Search Engine Example

Simple FastAPI-based search API powered by BM25 ranking. Ships with a small sample document set and ready-to-run endpoints.

## Setup

1. Create a virtual environment (recommended) and install dependencies:
   - `python -m venv .venv`
   - `.venv\\Scripts\\activate` (PowerShell)
   - `pip install -r requirements.txt`

2. Start the API:
   - `uvicorn app.main:app --reload`

3. Try a query:
   - `curl -X POST "http://127.0.0.1:8000/search" -H "Content-Type: application/json" -d "{\"query\": \"fastapi\"}"`

## Project Layout

- `app/main.py` – FastAPI app with search endpoint.
- `app/search.py` – BM25 search engine wrapper.
- `app/index.py` – Document loading utilities.
- `data/documents.json` – Sample documents to index.
- `requirements.txt` – Python dependencies.

## Notes

- The search endpoint supports a `limit` field to control result count.
- Replace `data/documents.json` with your own corpus to customize results.

