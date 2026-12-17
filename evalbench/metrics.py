"""Deterministic lexical and entity-overlap metrics."""
from __future__ import annotations
import re
from collections import Counter
from typing import Iterable

_TOKEN_RE = re.compile(r"\b[\w'-]+\b", re.UNICODE)

def tokenize(text: str) -> list[str]:
    return _TOKEN_RE.findall((text or "").lower())

def precision_recall_f1(predicted: Iterable[str], reference: Iterable[str]) -> dict[str, float]:
    pred, ref = Counter(predicted), Counter(reference)
    overlap = sum((pred & ref).values())
    p = overlap / sum(pred.values()) if pred else (1.0 if not ref else 0.0)
    r = overlap / sum(ref.values()) if ref else (1.0 if not pred else 0.0)
    f1 = 2 * p * r / (p + r) if p + r else 0.0
    return {"precision": p, "recall": r, "f1": f1}

def score_example(row: dict) -> dict:
    answer = precision_recall_f1(
        tokenize(row.get("candidate_answer", "")),
        tokenize(row.get("reference_answer", "")),
    )
    entity = precision_recall_f1(
        row.get("candidate_entities", []),
        row.get("reference_entities", []),
    )
    return {
        "id": row["id"],
        "answer_precision": answer["precision"],
        "answer_recall": answer["recall"],
        "answer_f1": answer["f1"],
        "entity_precision": entity["precision"],
        "entity_recall": entity["recall"],
        "entity_f1": entity["f1"],
    }

def aggregate_scores(scores: list[dict]) -> dict[str, float]:
    if not scores:
        return {}
    keys = [key for key in scores[0] if key != "id"]
    return {key: sum(row[key] for row in scores) / len(scores) for key in keys}
