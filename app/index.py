from __future__ import annotations

import json
from pathlib import Path
from typing import List, Dict, Any


def load_documents(path: Path) -> List[Dict[str, Any]]:
    """
    Load documents from a JSON file.

    Expected format: a list of objects with at least an `id`, `title`, and `content` field.
    """
    if not path.exists():
        raise FileNotFoundError(f"Document file not found: {path}")

    with path.open("r", encoding="utf-8") as f:
        data = json.load(f)

    if not isinstance(data, list):
        raise ValueError("Document file must contain a list of documents")

    normalized = []
    for doc in data:
        if not isinstance(doc, dict):
            continue

        content = str(doc.get("content", "")).strip()
        title = str(doc.get("title", "")).strip() or "Untitled"
        doc_id = str(doc.get("id", "")).strip() or title
        source = str(doc.get("source", "")).strip() or None

        if not content:
            continue

        normalized.append(
            {
                "id": doc_id,
                "title": title,
                "content": content,
                "source": source,
            }
        )

    if not normalized:
        raise ValueError("No valid documents found to index")

    return normalized

