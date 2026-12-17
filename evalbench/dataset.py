"""Load and validate JSONL evaluation examples."""
from __future__ import annotations
import json
from pathlib import Path
from typing import Any

def load_jsonl(path: str | Path) -> list[dict[str, Any]]:
    rows = []
    with Path(path).open(encoding="utf-8") as handle:
        for line_number, line in enumerate(handle, start=1):
            if not line.strip():
                continue
            try:
                row = json.loads(line)
            except json.JSONDecodeError as exc:
                raise ValueError(f"Invalid JSON on line {line_number}: {exc}") from exc
            required = {"id", "reference_answer", "candidate_answer"}
            missing = required - row.keys()
            if missing:
                raise ValueError(f"Line {line_number} is missing fields: {sorted(missing)}")
            rows.append(row)
    return rows
