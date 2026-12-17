"""Write machine-readable evaluation reports."""
from __future__ import annotations
import csv
import json
from pathlib import Path

def write_reports(scores: list[dict], aggregate: dict, output_dir: str = "reports") -> None:
    out = Path(output_dir)
    out.mkdir(parents=True, exist_ok=True)
    (out / "summary.json").write_text(json.dumps(aggregate, indent=2), encoding="utf-8")
    if scores:
        with (out / "per_example.csv").open("w", newline="", encoding="utf-8") as handle:
            writer = csv.DictWriter(handle, fieldnames=list(scores[0]))
            writer.writeheader()
            writer.writerows(scores)
