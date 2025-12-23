from __future__ import annotations

import re
from typing import List, Dict, Any

from rank_bm25 import BM25Okapi


class SearchEngine:
    def __init__(self, documents: List[Dict[str, Any]]) -> None:
        self.documents = documents
        self.corpus_tokens = [self._tokenize(doc.get("content", "")) for doc in documents]
        self.bm25 = BM25Okapi(self.corpus_tokens)

    def _tokenize(self, text: str) -> List[str]:
        # Simple word tokenizer: lowercase and split on word boundaries
        return re.findall(r"\b\w+\b", text.lower())

    def search(self, query: str, limit: int = 5) -> List[Dict[str, Any]]:
        query = (query or "").strip()
        if not query:
            raise ValueError("Query must not be empty")

        tokens = self._tokenize(query)
        if not tokens:
            raise ValueError("Query must contain at least one searchable token")

        scores = self.bm25.get_scores(tokens)
        ranked_indices = sorted(range(len(scores)), key=lambda i: scores[i], reverse=True)
        results = []

        for idx in ranked_indices[: max(1, limit)]:
            doc = self.documents[idx]
            results.append(
                {
                    "id": doc.get("id"),
                    "title": doc.get("title"),
                    "score": round(float(scores[idx]), 4),
                    "excerpt": self._excerpt(doc.get("content", ""), tokens),
                    "source": doc.get("source"),
                }
            )

        return results

    def _excerpt(self, text: str, tokens: List[str], window: int = 200) -> str:
        lowered = text.lower()
        positions = [lowered.find(t) for t in tokens if lowered.find(t) != -1]
        start = min(positions) if positions else 0
        start = max(0, start - 30)
        return text[start : start + window].strip()

