# EvalBench-LLM: Automated Evaluation Harness & LLM-as-Judge Calibration Framework

A modular Python evaluation framework for measuring the quality, reliability, and regression risk of LLM-powered question-answering and information-extraction systems.

> **Project status:** Portfolio-ready starter implementation. The sample dataset and deterministic metrics run locally. Ragas, DeepEval, and a live LLM judge are optional integrations and require provider configuration.

## Highlights

- Golden dataset format for Q&A and structured extraction tasks.
- Exact-match entity/triple scoring plus token-level precision, recall, and F1.
- Optional Ragas and DeepEval metric adapters.
- LLM-as-judge interface with a transparent rubric and human-label agreement analysis.
- Pytest regression tests and JSON/CSV evaluation reports.
- Reproducible configuration and versioned experiment outputs.

## Architecture

```text
Golden Dataset (JSONL)
        |
        v
Dataset Loader ---> Candidate model outputs
        |                    |
        v                    v
  Metric Engine <------ Normalized records
        |
        +----> Custom metrics (Precision / Recall / F1)
        +----> Optional Ragas / DeepEval adapters
        +----> Judge rubric + human agreement (Cohen's Kappa)
        |
        v
 Evaluation Report (JSON + CSV)
        |
        v
 Pytest regression checks
```

## Repository structure

```text
EvalBench-LLM/
├── data/
│   └── golden_dataset.jsonl
├── evalbench/
│   ├── __init__.py
│   ├── dataset.py
│   ├── metrics.py
│   ├── judge.py
│   └── report.py
├── tests/
│   └── test_metrics.py
├── evaluate.py
├── requirements.txt
└── README.md
```

## Quick start

### 1. Create an environment

```bash
python -m venv .venv
# macOS / Linux
source .venv/bin/activate
# Windows PowerShell
.venv\Scripts\Activate.ps1
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the evaluation

```bash
python evaluate.py
```

The command reads `data/golden_dataset.jsonl`, calculates deterministic answer and entity metrics, and writes reports to `reports/`.

### 4. Run tests

```bash
pytest -q
```

## Golden dataset schema

Each JSONL row represents one evaluation example:

```json
{
  "id": "qa-001",
  "task_type": "qa",
  "question": "What is the capital of France?",
  "context": "France is a country in Europe. Its capital is Paris.",
  "reference_answer": "Paris",
  "candidate_answer": "Paris",
  "reference_entities": ["Paris", "France"],
  "candidate_entities": ["Paris", "France"],
  "reference_citations": ["France is a country in Europe. Its capital is Paris."],
  "candidate_citations": ["France is a country in Europe. Its capital is Paris."]
}
```

For a real benchmark, keep the reference answer, entities, and citations independently reviewed. Avoid generating the ground truth from the same model being evaluated.

## Metrics

| Metric | What it measures | Implementation |
|---|---|---|
| Precision | Fraction of predicted tokens/entities that are correct | Custom token/entity scorer |
| Recall | Fraction of reference tokens/entities recovered | Custom token/entity scorer |
| F1 | Harmonic mean of precision and recall | Custom scorer |
| Faithfulness | Whether claims are supported by retrieved context | Optional Ragas / judge adapter |
| Answer relevancy | Whether the answer addresses the question | Optional Ragas / judge adapter |
| Context recall | Whether relevant reference information appears in context | Optional Ragas adapter |
| Cohen's Kappa | Agreement between human labels and judge labels | scikit-learn |

The built-in token metrics are simple lexical-overlap baselines, not semantic metrics. Use them alongside human review and model-based metrics rather than treating them as a complete measure of answer quality.

## LLM-as-judge calibration

`evalbench/judge.py` defines a rubric-based judge interface and a local placeholder scorer. For a production implementation:

1. Use a fixed rubric with anchored score definitions.
2. Provide the judge with the question, retrieved context, candidate answer, and reference answer when appropriate.
3. Ask for structured JSON output (score, rationale, failure labels).
4. Double-label a representative subset with human reviewers.
5. Compare judge labels with human labels using Cohen's Kappa.
6. Audit position, verbosity, and self-preference bias with swapped answer order and concise/verbose controlled examples.

**Important:** The starter project does not execute hidden chain-of-thought. The judge should return a concise, evidence-based rationale rather than private reasoning traces.

## Optional Ragas and DeepEval

Install the optional evaluation packages:

```bash
pip install ragas deepeval
```

The project keeps these integrations optional because their APIs and required model/provider configuration can vary by version. Add provider-specific adapters in `evalbench/` and pin tested versions in `requirements.txt` before using them in CI.

## Regression testing

Add stable thresholds after establishing a baseline on a representative dataset. Example checks:

- F1 must not fall below the accepted baseline.
- Faithfulness must not regress beyond an agreed tolerance.
- Structured entity output must preserve required fields.
- Prompt/model changes must be evaluated against the same dataset and configuration.

Do not set arbitrary quality thresholds before measuring a trustworthy baseline.

## Reproducibility checklist

- Version the dataset and evaluation rubric.
- Record model name, model version, prompt version, decoding settings, and timestamp.
- Keep train/development/test examples separate where applicable.
- Use the same evaluation subset when comparing model versions.
- Review low-confidence and disagreement cases manually.
- Track cost and latency separately from quality.

## Extending the project

- Add a provider adapter for the model under evaluation.
- Add schema validation for extraction outputs with Pydantic.
- Add bootstrap confidence intervals for metric estimates.
- Add CI workflow to run `pytest` and compare reports on pull requests.
- Add a dashboard for model/version comparison.

## License

Choose a license before publishing this repository (for example, MIT) and add its full text as `LICENSE`.
