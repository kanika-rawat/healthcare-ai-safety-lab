# Healthcare AI Safety Lab

Independent research by [Kanika Rawat](https://github.com/kanika-rawat) on a
simple question: how can we tell whether a clinical AI model is still safe
when hospital data patterns change?

A model can stay exactly the same while the world around it moves. Patient
mix, coding practice, lab devices, missing data, and referral rules can all
shift after deployment. This repository builds small, readable checks for that
problem.

## What is here

- **Calibration checks** in `src/clinical_ai_safety/calibration.py`
  - Brier score
  - Expected calibration error
- **Drift checks** in `src/clinical_ai_safety/drift.py`
  - Population stability index between a reference sample and a new sample
- **Audit sampling** in `src/clinical_ai_safety/audit.py`
  - Finite-population corrected audit sample size
  - Reproducible sampling across low, medium, and high predicted-risk bands
- **Tests** in `tests/test_safety_checks.py`
- **Synthetic demo** in `examples/synthetic_monitoring_demo.py`
- **Monitoring notes** in `docs/monitoring-notes.md`

All examples use synthetic data. No patient data is used.

## Run the demo

```bash
python examples/synthetic_monitoring_demo.py
```

## Run the tests

```bash
python -m pytest
```

## Research interests

Healthcare AI, explainable AI, clinical AI safety, machine learning, and
secure fog-cloud systems.

- ORCID: https://orcid.org/0009-0004-8044-1099
- Publications: https://github.com/kanika-rawat

## Status

Early independent research project. Code, tests, and documentation will grow
in small verified steps.

This repository is not medical advice and is not work on behalf of an employer.
