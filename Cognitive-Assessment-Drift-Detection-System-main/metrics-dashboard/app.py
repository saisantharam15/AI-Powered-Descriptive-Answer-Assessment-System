from __future__ import annotations

import csv
import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from flask import Flask, render_template

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR.parent / "assessment-checker"
METRICS_FILE = DATA_DIR / "evaluation_metrics.json"
RESULTS_FILE = DATA_DIR / "evaluation_results.csv"
DEFAULT_THRESHOLD = 0.5


@dataclass
class MetricsSnapshot:
    accuracy: float
    precision: float
    recall: float
    f1_score: float
    error_rate: float
    tn: int
    fp: int
    fn: int
    tp: int
    sample_count: int
    threshold: float
    predicted_scores: list[float]
    true_labels: list[int]


def safe_div(numerator: float, denominator: float) -> float:
    return numerator / denominator if denominator else 0.0


def read_existing_metrics() -> dict[str, Any] | None:
    if not METRICS_FILE.exists():
        return None

    with METRICS_FILE.open("r", encoding="utf-8") as file:
        return json.load(file)


def read_results() -> tuple[list[int], list[float]]:
    true_labels: list[int] = []
    predicted_scores: list[float] = []

    if not RESULTS_FILE.exists():
        return true_labels, predicted_scores

    with RESULTS_FILE.open("r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            try:
                true_labels.append(int(float(row.get("true_label", 0))))
                predicted_scores.append(float(row.get("predicted_score", 0.0)))
            except (TypeError, ValueError):
                continue

    return true_labels, predicted_scores


def compute_classification_metrics(
    true_labels: list[int],
    predicted_scores: list[float],
    threshold: float,
) -> MetricsSnapshot:
    predictions = [1 if score >= threshold else 0 for score in predicted_scores]

    tp = sum(1 for t, p in zip(true_labels, predictions) if t == 1 and p == 1)
    tn = sum(1 for t, p in zip(true_labels, predictions) if t == 0 and p == 0)
    fp = sum(1 for t, p in zip(true_labels, predictions) if t == 0 and p == 1)
    fn = sum(1 for t, p in zip(true_labels, predictions) if t == 1 and p == 0)

    total = len(true_labels)
    accuracy = safe_div(tp + tn, total)
    precision = safe_div(tp, tp + fp)
    recall = safe_div(tp, tp + fn)
    f1_score = safe_div(2 * precision * recall, precision + recall)
    error_rate = 1 - accuracy if total else 0.0

    return MetricsSnapshot(
        accuracy=accuracy,
        precision=precision,
        recall=recall,
        f1_score=f1_score,
        error_rate=error_rate,
        tn=tn,
        fp=fp,
        fn=fn,
        tp=tp,
        sample_count=total,
        threshold=threshold,
        predicted_scores=predicted_scores,
        true_labels=true_labels,
    )


def load_snapshot() -> MetricsSnapshot:
    existing = read_existing_metrics() or {}
    threshold = float(existing.get("threshold", DEFAULT_THRESHOLD))

    true_labels, predicted_scores = read_results()

    if true_labels and predicted_scores:
        calculated = compute_classification_metrics(true_labels, predicted_scores, threshold)

        cm = existing.get("confusion_matrix") or {}
        clm = existing.get("classification_metrics") or {}

        if clm:
            calculated.accuracy = float(clm.get("accuracy", calculated.accuracy))
            calculated.precision = float(clm.get("precision", calculated.precision))
            calculated.recall = float(clm.get("recall", calculated.recall))
            calculated.f1_score = float(clm.get("f1_score", calculated.f1_score))
            calculated.error_rate = float(clm.get("error_rate", calculated.error_rate))

        if cm:
            calculated.tn = int(cm.get("TN", calculated.tn))
            calculated.fp = int(cm.get("FP", calculated.fp))
            calculated.fn = int(cm.get("FN", calculated.fn))
            calculated.tp = int(cm.get("TP", calculated.tp))

        return calculated

    cm = existing.get("confusion_matrix") or {}
    clm = existing.get("classification_metrics") or {}

    return MetricsSnapshot(
        accuracy=float(clm.get("accuracy", 0.0)),
        precision=float(clm.get("precision", 0.0)),
        recall=float(clm.get("recall", 0.0)),
        f1_score=float(clm.get("f1_score", 0.0)),
        error_rate=float(clm.get("error_rate", 0.0)),
        tn=int(cm.get("TN", 0)),
        fp=int(cm.get("FP", 0)),
        fn=int(cm.get("FN", 0)),
        tp=int(cm.get("TP", 0)),
        sample_count=int(existing.get("sample_count", 0)),
        threshold=threshold,
        predicted_scores=[],
        true_labels=[],
    )


def create_app() -> Flask:
    app = Flask(__name__)

    @app.route("/")
    def dashboard() -> str:
        snapshot = load_snapshot()

        rates = {
            "Accuracy": round(snapshot.accuracy * 100, 2),
            "Precision": round(snapshot.precision * 100, 2),
            "Recall": round(snapshot.recall * 100, 2),
            "F1 Score": round(snapshot.f1_score * 100, 2),
            "Error Rate": round(snapshot.error_rate * 100, 2),
        }

        confusion = [
            [snapshot.tn, snapshot.fp],
            [snapshot.fn, snapshot.tp],
        ]

        return render_template(
            "dashboard.html",
            snapshot=snapshot,
            rates=rates,
            confusion=confusion,
            score_series=[round(value, 4) for value in snapshot.predicted_scores],
        )

    return app


app = create_app()


if __name__ == "__main__":
    app.run(debug=True, port=5050)
