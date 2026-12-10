# 03: Compare ranks and score changes on the shared population

Status: ready-for-agent
Blocked by: 01

**What to build:** An operator can run `compare INPUT BEFORE AFTER` to see paired ranks, places gained or lost, and signed stationary acceptability change in percentage points.

- [ ] Label the chosen direction and show “Ranks among combinations rankable in both variants.” Explain every exclusion by side and reason. Show when the shared population is empty. Reject identical variants and unavailable selections in nonempty input.
- [ ] Prove the command ranks exactly the shared rankable population on each side. Adding a combination rankable on only one side preserves shared ranks. Reversing the comparison swaps ranks and reverses signed movement and score change.
- [ ] Compute change from exact scores before display rounding. On the web fixture, sunset / evening reads 1 → 1, unchanged, −23.214286 pp. Both fixed combinations are absent in AFTER.
- [ ] Through the public command on the spec's five-row Typer case, verify A stays first, B gains one place to tie A, and extra is excluded because it is absent in AFTER.
