from evalbench.metrics import precision_recall_f1, score_example
from evalbench.judge import agreement_with_humans

def test_precision_recall_f1():
    result = precision_recall_f1(["a", "b", "b"], ["a", "b", "c"])
    assert result == {"precision": 2/3, "recall": 2/3, "f1": 2/3}

def test_example_scoring():
    row = {
        "id": "x",
        "reference_answer": "Paris is capital",
        "candidate_answer": "Paris is capital",
        "reference_entities": ["Paris"],
        "candidate_entities": ["Paris"],
    }
    assert score_example(row)["answer_f1"] == 1.0

def test_kappa_perfect_agreement():
    assert agreement_with_humans([1, 2, 3], [1, 2, 3]) == 1.0
