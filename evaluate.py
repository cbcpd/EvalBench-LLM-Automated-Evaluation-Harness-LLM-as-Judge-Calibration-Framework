"""Run the local evaluation pipeline."""
from evalbench.dataset import load_jsonl
from evalbench.metrics import score_example, aggregate_scores
from evalbench.report import write_reports

def main() -> None:
    rows = load_jsonl("data/golden_dataset.jsonl")
    scores = [score_example(row) for row in rows]
    aggregate = aggregate_scores(scores)
    write_reports(scores, aggregate)
    print(f"Evaluated {len(rows)} examples.")
    for name, value in aggregate.items():
        print(f"{name}: {value:.3f}")
    print("Reports written to reports/")

if __name__ == "__main__":
    main()
