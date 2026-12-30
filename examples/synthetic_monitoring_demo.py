"""Small synthetic demo. No patient data is used."""

import random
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


def main() -> None:
    rng = random.Random(42)
    reference_age = [rng.gauss(58, 12) for _ in range(1_000)]
    current_age = [rng.gauss(64, 13) for _ in range(1_000)]
    probabilities = [min(0.98, max(0.02, rng.betavariate(2, 5))) for _ in range(500)]
    labels = [1 if rng.random() < probability else 0 for probability in probabilities]
    case_ids = [f"synthetic-{index}" for index in range(500)]

    print(f"Age drift PSI: {population_stability_index(reference_age, current_age):.3f}")
    print(f"Brier score: {brier_score(labels, probabilities):.3f}")
    print(
        "Expected calibration error: "
        f"{expected_calibration_error(labels, probabilities):.3f}"
    )
    print(f"Audit sample size for 500 cases: {audit_sample_size(500)}")
    print("Audit sample:", stratified_audit_sample(case_ids, probabilities, 9))


if __name__ == "__main__":
    main()
