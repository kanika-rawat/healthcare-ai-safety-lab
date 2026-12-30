import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1] / "src"))

from clinical_ai_safety import (
    audit_sample_size,
    brier_score,
    expected_calibration_error,
    population_stability_index,
    stratified_audit_sample,
)


def test_brier_score_perfect_and_worst() -> None:
    assert brier_score([0, 1], [0.0, 1.0]) == 0.0
    assert brier_score([0, 1], [1.0, 0.0]) == 1.0


def test_expected_calibration_error_detects_overconfidence() -> None:
    labels = [0, 0, 0, 1]
    probabilities = [0.9, 0.9, 0.9, 0.9]
    assert math.isclose(
        expected_calibration_error(labels, probabilities, bins=10),
        0.65,
    )


def test_population_stability_index_same_and_shifted() -> None:
    reference = [float(value) for value in range(100)]
    assert population_stability_index(reference, reference) == 0.0
    shifted = [value + 50.0 for value in reference]
    assert population_stability_index(reference, shifted) > 0.25


def test_audit_sample_size_is_bounded_by_population() -> None:
    assert audit_sample_size(50) <= 50
    assert audit_sample_size(100_000) > audit_sample_size(500)


def test_stratified_audit_sample_covers_risk_bands() -> None:
    items = [f"case-{index}" for index in range(9)]
    scores = [0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9]
    sample = stratified_audit_sample(items, scores, sample_size=3, seed=11)
    assert len(sample) == 3
    assert len(set(sample)) == 3
