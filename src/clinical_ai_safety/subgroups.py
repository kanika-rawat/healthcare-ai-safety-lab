"""Subgroup performance checks for clinical AI monitoring.

Overall accuracy can hide a model that works well for one group and poorly
for another. These helpers report simple rates by group so a reviewer can see
where a closer audit is needed. Groups should be chosen before looking at
results, and small groups should be interpreted with care.
"""

from __future__ import annotations

from collections.abc import Hashable, Sequence
from dataclasses import dataclass


@dataclass(frozen=True)
class GroupRates:
    group: Hashable
    count: int
    positive_rate: float
    sensitivity: float | None
    specificity: float | None
    mean_probability: float


def subgroup_rates(
    groups: Sequence[Hashable],
    labels: Sequence[int],
    probabilities: Sequence[float],
    threshold: float = 0.5,
) -> list[GroupRates]:
    """Return outcome, sensitivity, specificity, and mean risk by group."""

    if not (len(groups) == len(labels) == len(probabilities)):
        raise ValueError("groups, labels, and probabilities must match in length")
    if not groups:
        raise ValueError("at least one observation is required")
    if any(label not in (0, 1) for label in labels):
        raise ValueError("labels must be 0 or 1")
    if any(probability < 0.0 or probability > 1.0 for probability in probabilities):
        raise ValueError("probabilities must be between 0 and 1")
    if not 0.0 <= threshold <= 1.0:
        raise ValueError("threshold must be between 0 and 1")

    grouped: dict[Hashable, list[tuple[int, float]]] = {}
    for group, label, probability in zip(groups, labels, probabilities, strict=True):
        grouped.setdefault(group, []).append((label, probability))

    results: list[GroupRates] = []
    for group in sorted(grouped, key=str):
        rows = grouped[group]
        positives = [probability for label, probability in rows if label == 1]
        negatives = [probability for label, probability in rows if label == 0]
        sensitivity = (
            sum(probability >= threshold for probability in positives) / len(positives)
            if positives
            else None
        )
        specificity = (
            sum(probability < threshold for probability in negatives) / len(negatives)
            if negatives
            else None
        )
        results.append(
            GroupRates(
                group=group,
                count=len(rows),
                positive_rate=len(positives) / len(rows),
                sensitivity=sensitivity,
                specificity=specificity,
                mean_probability=sum(probability for _, probability in rows) / len(rows),
            )
        )
    return results
