# 04: Explain a comparison with paired evidence

Status: ready-for-agent
Blocked by: 02, 03

**What to build:** With `compare INPUT BEFORE AFTER --details`, an operator can inspect the evidence behind each comparison result and exclusion.

- [x] Identify the variant for each side's stationary and observed acceptability, holding durations and transition counts. Preserve available measures and counters for excluded combinations and identify each absent or unrankable side and its reasons.
- [x] Excluded combinations have no comparison ranks or movement. Verify plain-text output for an absent side and for an observed but unrankable side.
- [x] Run the integrated public commands in default and detailed modes against the web export and five-row Typer cases. Verify displayed results against the spec, and run the Bend checks, proofs and tests.
- [ ] Complete the repository review workflow on the integrated changes. Address findings, verify fixes, and rerun CodeRabbit directly until clean on the final changes. Report any blocker and record friction and resolutions.
- [x] Compare the one-shot result with the spec's acceptance criteria in the retrospective and record what to carry into the next iteration on main. Keep the experimental implementation on one-shot.
