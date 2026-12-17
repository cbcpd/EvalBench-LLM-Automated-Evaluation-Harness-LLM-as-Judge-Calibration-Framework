"""Judge rubric and human-agreement utilities.

This module intentionally avoids exposing or requesting hidden chain-of-thought.
A production LLM adapter should return a score and a short evidence-based rationale.
"""
from __future__ import annotations
from sklearn.metrics import cohen_kappa_score

RUBRIC = {
    1: "Incorrect or unsupported; does not answer the question.",
    2: "Mostly incorrect; major omissions or unsupported claims.",
    3: "Partially correct; some relevant information but notable gaps.",
    4: "Correct and relevant; minor omissions only.",
    5: "Fully correct, relevant, and supported by the supplied context.",
}

def local_reference_judge(candidate: str, reference: str) -> dict:
    """A transparent exact-match baseline, not an LLM judge."""
    score = 5 if (candidate or "").strip().casefold() == (reference or "").strip().casefold() else 3
    return {"score": score, "rationale": "Local exact-match baseline; replace with a calibrated model judge."}

def agreement_with_humans(human_labels: list[int], judge_labels: list[int]) -> float:
    if len(human_labels) != len(judge_labels):
        raise ValueError("Human and judge label arrays must have equal length.")
    if not human_labels:
        raise ValueError("At least one paired label is required.")
    return float(cohen_kappa_score(human_labels, judge_labels, weights="quadratic"))
