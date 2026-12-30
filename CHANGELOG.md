# Changelog

All notable changes to this project will be documented in this file.

## [0.1.0] - 2026-12-29

### Added

- Calibration checks for comparing predicted probabilities with observed outcome rates.
- Drift checks for comparing feature distributions between a reference period and a current period.
- Audit sampling helpers for selecting cases for subgroup review.
- Tests for the safety checks in `tests/test_safety_checks.py`.
- Synthetic monitoring demo in `examples/synthetic_monitoring_demo.py`, using made-up data only.
- Monitoring notes, a contributing guide, and a pytest workflow for Python 3.10, 3.11, and 3.12.
