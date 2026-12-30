"""Calibration metrics for clinical risk models.

These helpers use plain Python sequences so the checks can run in a small
review script without a heavy data stack. They are for model monitoring and
research only, not for direct patient care decisions.
"""

from __future__ import annotations

from collections.abc import Sequence


def _validate(labels: Sequence[int], probabilities: Sequence[float]) -> None:
    if len(labels) != len(probabilities):
        raise ValueError("labels and probabilities must have the same length")
    if not labels:
        raise ValueError("at least one observation is required")
    if any(label not in (0, 1) for label in labels):
        raise ValueError("labels must be 0 or 1")
    if any(probability < 0.0 or probability > 1.0 for probability in probabilities):
        raise ValueError("probabilities must be between 0 and 1")


def brier_score(labels: Sequence[int], probabilities: Sequence[float]) -> float:
    """Return the mean squared error between outcomes and probabilities."""

    _validate(labels, probabilities)
    return sum(
        (probability - label) ** 2
        for label, probability in zip(labels, probabilities, strict=True)
    ) / len(labels)


def expected_calibration_error(
    labels: Sequence[int],
    probabilities: Sequence[float],
    bins: int = 10,
) -> float:
    """Return expected calibration error using equal-width probability bins.

    A value near zero means predicted risk is close to observed frequency in
    each bin. A rising value after deployment can be an early warning that the
    patient mix, coding practice, or measurement process has changed.
    """

    _validate(labels, probabilities)
    if bins <= 0:
        raise ValueError("bins must be positive")

    total = len(labels)
    error = 0.0
    for bin_index in range(bins):
        lower = bin_index / bins
        upper = (bin_index + 1) / bins
        members = [
            (label, probability)
            for label, probability in zip(labels, probabilities, strict=True)
            if lower <= probability < upper
            or (bin_index == bins - 1 and probability == 1.0)
        ]
        if not members:
            continue
        observed_rate = sum(label for label, _ in members) / len(members)
        mean_probability = sum(probability for _, probability in members) / len(members)
        error += (len(members) / total) * abs(observed_rate - mean_probability)
    return error
