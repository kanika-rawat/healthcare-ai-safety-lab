import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1] / "src"))

from clinical_ai_safety.subgroups import subgroup_rates


def test_subgroup_rates_by_group() -> None:
    results = subgroup_rates(
        groups=["a", "a", "b", "b"],
        labels=[1, 0, 1, 0],
        probabilities=[0.9, 0.2, 0.4, 0.8],
    )
    by_group = {result.group: result for result in results}
    assert by_group["a"].sensitivity == 1.0
    assert by_group["a"].specificity == 1.0
    assert by_group["b"].sensitivity == 0.0
    assert by_group["b"].specificity == 0.0
    assert by_group["a"].count == 2
