# Contributing

Thanks for your interest in this project. It is a small, independent research lab for checking whether clinical AI models stay safe when hospital data patterns change.

## Ground rules

- **Synthetic data only.** Never add real patient data, identifiable health information, or data copied from a clinical system. Examples and tests must use made-up numbers.
- **Not for clinical use.** Nothing here should be presented as validated for diagnosis, treatment, or deployment in care settings.
- Keep changes small and focused, and explain what safety question they help answer.
- Add or update tests for any change to the safety checks.
- Use plain language in documentation where you can.

## Running the tests

```bash
pip install pytest
PYTHONPATH=src pytest -q
```

## Running the demo

```bash
PYTHONPATH=src python examples/synthetic_monitoring_demo.py
```

## Suggesting a change

Open an issue describing the problem or idea first if it is large. For small fixes, a pull request with a clear description and passing tests is welcome.
