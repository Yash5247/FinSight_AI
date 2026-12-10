"""Lexical ranking over stored chunks. This is real sparse retrieval, not a rename of dense search."""

import math
import re
from collections import Counter
from typing import Iterable


_TOKEN = re.compile(r"[a-z0-9]+")


def tokenize(text: str) -> list[str]:
    return _TOKEN.findall(text.lower())


def bm25_rank(
    queries: Iterable[str],
    chunks: list[dict],
    k: int = 8,
    k1: float = 1.5,
    b: float = 0.75,
) -> list[tuple[dict, float]]:
    """Rank chunks with BM25 against one or more query strings."""
    docs = [(chunk, tokenize(str(chunk.get("text", "")))) for chunk in chunks]
    docs = [(chunk, tokens) for chunk, tokens in docs if tokens]
    if not docs:
        return []

    query_tokens: list[str] = []
    for query in queries:
        query_tokens.extend(tokenize(query))
    if not query_tokens:
        return []

    avg_len = sum(len(tokens) for _, tokens in docs) / len(docs)
    doc_freq: Counter[str] = Counter()
    for _, tokens in docs:
        doc_freq.update(set(tokens))
    n_docs = len(docs)

    scored: list[tuple[dict, float]] = []
    for chunk, tokens in docs:
        tf = Counter(tokens)
        score = 0.0
        for term in query_tokens:
            if term not in tf:
                continue
            df = doc_freq[term]
            idf = math.log(1 + (n_docs - df + 0.5) / (df + 0.5))
            freq = tf[term]
            denom = freq + k1 * (1 - b + b * len(tokens) / avg_len)
            score += idf * (freq * (k1 + 1)) / denom
        if score > 0:
            scored.append((chunk, score))

    scored.sort(key=lambda item: item[1], reverse=True)
    return scored[:k]


def reciprocal_rank_fusion(
    ranked_ids: list[list[str]],
    k: int = 60,
) -> dict[str, float]:
    """Fuse several ranked id lists. Higher is better."""
    scores: dict[str, float] = {}
    for ranking in ranked_ids:
        for index, item_id in enumerate(ranking):
            scores[item_id] = scores.get(item_id, 0.0) + 1.0 / (k + index + 1)
    return scores
