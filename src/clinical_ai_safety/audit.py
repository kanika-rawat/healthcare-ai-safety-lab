"""Audit sampling helpers for label-free clinical AI monitoring.

When true outcomes arrive late, a small reviewed sample can still estimate
whether model behaviour is changing. Sampling across predicted-risk bands
keeps rare high-risk cases visible instead of letting them disappear inside a
simple random sample.
"""

from __future__ import annotations

import math
import random
from collections.abc import Hashable, Sequence
from typing import TypeVar

Item = TypeVar("Item", bound=Hashable)


def audit_sample_size(
    population_size: int,
    margin_of_error: float = 0.05,
    confidence_z: float = 1.96,
    expected_rate: float = 0.5,
) -> int:
    """Return a finite-population corrected audit sample size."""

    if population_size <= 0:
        raise ValueError("population_size must be positive")
    if not 0 < margin_of_error < 1:
        raise ValueError("margin_of_error must be between 0 and 1")
    if confidence_z <= 0:
        raise ValueError("confidence_z must be positive")
    if not 0 < expected_rate < 1:
        raise ValueError("expected_rate must be between 0 and 1")

    initial = (
        confidence_z**2 * expected_rate * (1 - expected_rate)
    ) / margin_of_error**2
    corrected = initial / (1 + (initial - 1) / population_size)
    return min(population_size, math.ceil(corrected))


def stratified_audit_sample(
    items: Sequence[Item],
    risk_scores: Sequence[float],
    sample_size: int,
    seed: int = 7,
) -> list[Item]:
    """Sample across low, medium, and high predicted-risk bands.

    The sample is deterministic for a given seed, which makes an audit easy to
    reproduce and review later.
    """

    if len(items) != len(risk_scores):
        raise ValueError("items and risk_scores must have the same length")
    if sample_size < 0:
        raise ValueError("sample_size must not be negative")
    if any(score < 0.0 or score > 1.0 for score in risk_scores):
        raise ValueError("risk_scores must be between 0 and 1")
    if sample_size >= len(items):
        return list(items)

    bands: list[list[Item]] = [[], [], []]
    for item, score in zip(items, risk_scores, strict=True):
        if score < 0.33:
            bands[0].append(item)
        elif score < 0.67:
            bands[1].append(item)
        else:
            bands[2].append(item)

    rng = random.Random(seed)
    for band in bands:
        rng.shuffle(band)

    selected: list[Item] = []
    while len(selected) < sample_size and any(bands):
        for band in bands:
            if band and len(selected) < sample_size:
                selected.append(band.pop())
    return selected
