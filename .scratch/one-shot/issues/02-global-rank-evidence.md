# 02: Explain a global rank with its evidence

Status: ready-for-agent
Blocked by: 01

**What to build:** With `view INPUT VARIANT --details`, an operator can trace each combination's rank or unrankable status back to the reported measures and raw evidence.

- [ ] Identify the combination, stationary and observed acceptability, both holding durations in milliseconds, both directional transition counts, and applicable reasons.
- [ ] Prove observed acceptability is the acceptable holding duration divided by total holding duration whenever that total is positive. At zero total duration, show observed acceptability as unavailable.
- [ ] Render percentages from exact values to six decimal places, rounding ties to even. Check a rounding boundary through the public command.
- [ ] On the web fixture, verify that fixed / evening has durations 100 and 20 ms, transition counts 3 and 1 in export order, 62.500000% stationary acceptability and 83.333333% observed acceptability.
