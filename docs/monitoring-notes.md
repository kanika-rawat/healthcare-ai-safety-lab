# Monitoring notes

Clinical models can become less safe after deployment even when the model file
does not change. Patient mix, coding practice, lab devices, missing-data
patterns, and referral rules can all move.

This project keeps three checks together:

1. **Input drift** asks whether today's patients and measurements still look
   like the reference period.
2. **Calibration** asks whether a predicted 20 percent risk still happens
   about 20 percent of the time.
3. **Audit sampling** chooses a small, reproducible set of cases for human
   review across low, medium, and high predicted-risk bands.

No single number proves a model is safe. A drift or calibration alert should
start a review of data quality, subgroup performance, workflow changes, and
recent outcome labels before any clinical use changes.

All examples in this repository use synthetic data. This is independent
research code, not medical advice and not work on behalf of an employer.
