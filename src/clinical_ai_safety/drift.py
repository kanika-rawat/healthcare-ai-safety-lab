"""Distribution drift checks for clinical model inputs."""

from __future__ import annotations

import math
from collections.abc import Sequence


def population_stability_index(
    expected: Sequence[float],
    actual: Sequence[float],
    bins: int = 10,
    epsilon: float = 1e-6,
) -> float:
    """Return population stability index between a reference and new sample.

    The reference sample defines equal-width bins from its minimum to maximum.
    Values in the new sample outside that range are placed in the nearest edge
    bin, so a sudden out-of-range shift still increases the score.
    """

    if not expected or not actual:
        raise ValueError("expected and actual samples must not be empty")
    if bins <= 0:
        raise ValueError("bins must be positive")
    if epsilon <= 0:
        raise ValueError("epsilon must be positive")

    lower = min(expected)
    upper = max(expected)
    if lower == upper:
        return 0.0 if all(value == lower for value in actual) else float("inf")

    width = (upper - lower) / bins

    def proportions(values: Sequence[float]) -> list[float]:
        counts = [0] * bins
        for value in values:
            index = int((value - lower) / width)
            index = max(0, min(bins - 1, index))
            counts[index] += 1
        return [max(count / len(values), epsilon) for count in counts]

    expected_proportions = proportions(expected)
    actual_proportions = proportions(actual)
    return sum(
        (actual_p - expected_p) * math.log(actual_p / expected_p)
        for expected_p, actual_p in zip(
            expected_proportions, actual_proportions, strict=True
        )
    )
