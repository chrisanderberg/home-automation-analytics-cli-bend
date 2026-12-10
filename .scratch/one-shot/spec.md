# One-shot Bend CLI for control evidence

Status: ready-for-agent

## Problem Statement

An operator with a control's saved evidence CSV needs to see which model-condition combinations perform best and what changes under another evaluation variant. A combination can move up when a competitor drops out, or keep its rank while its stationary acceptability falls. A rank alone cannot explain either result.

## Solution

Provide two offline Bend commands. `view INPUT VARIANT` presents a model-by-condition grid labeled “Global ranks within this variant.” `compare INPUT BEFORE AFTER` presents paired ranks labeled “Ranks among combinations rankable in both variants.” Both commands expose the underlying evidence through `--details`.

## User Stories

1. As an operator, I want to open one control's local export offline, so that I can inspect saved evidence without a running service.
2. As an operator, I want a rank for each eligible model-condition combination, so that overlapping conditions retain their own results.
3. As an operator, I want the ranking population named on screen, so that I can interpret a rank across conditions or variants.
4. As an operator, I want equal scores to share a rank, so that row order cannot imply an advantage.
5. As an operator, I want to distinguish absent cells from observed but unrankable cells, so that I know whether any evidence exists.
6. As an operator, I want reasons for unrankable results and a warning for one-direction evidence, so that I can interpret sparse observations.
7. As an operator, I want to see stationary and observed acceptability alongside the counters, so that I can trace a result to its evidence.
8. As an operator, I want to select the comparison direction, so that gains and losses have an explicit reference point.
9. As an operator, I want both variants ranked over the same combinations, so that a missing competitor cannot create apparent movement.
10. As an operator, I want paired ranks, places gained or lost, and signed percentage-point change together, so that I can spot a score decline even at an unchanged rank.
11. As an operator, I want each exclusion explained by side, so that I can tell where evidence is missing or insufficient.
12. As an operator, I want the reports to remain readable in plain text, so that I can interpret saved terminal output.

## Implementation Decisions

- Read the web app's seven-column export in order: model, condition, variant, acceptable_holding_ms, unacceptable_holding_ms, acceptable_to_unacceptable_transitions, unacceptable_to_acceptable_transitions. Each observed combination has one cumulative row per variant. Preserve all counter values from zero through 9223372036854775807, including when intermediate products exceed that range.
- Preserve the Typer input behavior. Accept a header-only export as empty evidence. Reject duplicate identities, malformed rows, invalid counters, unavailable variants in nonempty input, and comparisons of a variant with itself. Report input errors through the public command with a failing exit status.
- Let A and U be acceptable and unacceptable holding time. AU and UA count the corresponding user-initiated transitions. Observed acceptability is A / (A + U) when total time is positive, otherwise unavailable. Rankability requires A and U both positive and AU + UA positive. Give each applicable reason for an unrankable result.
- Stationary acceptability for a rankable combination is (UA × A) / (UA × A + AU × U). A single observed transition direction yields exactly zero or one and retains its rank with a warning.
- Competition rank equals one plus the number of eligible combinations with strictly higher exact stationary acceptability. Compute ranks and score differences before rounding. Display percentages and percentage-point changes to six decimal places with ties rounded to even.
- In the grid, distinguish rank, absence, unrankability, and the one-direction warning without relying on color. In details, identify the combination and show both acceptability measures, both holding times, both transition counts, and applicable diagnostics.
- For comparison, intersect the combinations rankable in each variant, then compute competition ranks separately on that population. A smaller after rank gains places. Compute signed change as 100 times the exact after score minus 100 times the exact before score. Before and after express selected direction, independent of chronology.
- Show every excluded combination observed on either side with its side-specific reasons. Leave comparison ranks and movement unavailable for exclusions. Preserve available evidence in paired details. Identify an empty comparison population explicitly.
- The implementing agent chooses colors, borders, wrapping, narrow-terminal layout, internal modules, numeric representation, and proof strategy.

## Testing Decisions

Use the public commands as the acceptance seam. Run them against small local CSVs with independently known results. Assert what an operator can read, including identifiers, population, ranks, units, diagnostics and exit status. Layout and internal module boundaries are delegated.

- Use the web app's light-color export fixture. In all-models, sunset / evening ranks first at 85.714286%. Both fixed / evening and fixed / occupied rank second at 62.500000%. In all-models to active-only, sunset / evening reads 1 → 1, unchanged, −23.214286 pp. Both fixed combinations are absent in AFTER. Verify details against the source counters.
- Use the five-row Typer example with a single condition. In both variants A has counters (1,1,1,4) in export order. B has (1,1,1,1) before and (1,1,1,4) after. An extra combination has (1,1,0,1) before only. The before grid ranks extra first with a warning, A second, B third. Comparison keeps A first, moves B from second to joint first, and explains the exclusion of extra.
- Exercise empty evidence, no shared rankable combinations, missing cells, zero durations, absent transitions, both one-direction endpoints, malformed input and full-range counters. Include distinct exact scores that display identically and a three-way ordering with ranks 1, 1, 3. Check default and detailed output without color.
- Before implementing the first report, confirm the Bend toolchain with a small exact-arithmetic proof. Use Bend tooling for checks, proofs and tests. Connect each property to the calculation the CLI executes.
- Prove the rankability conditions, definedness and exact values of the two acceptability calculations, one-direction endpoints, and arithmetic correctness over the export range. Prove competition rank against its counting definition, including ties and independence from display rounding.
- Prove that comparison uses precisely the shared rankable population. Adding a combination eligible on only one side preserves shared ranks. Swapping variants exchanges paired ranks and reverses signed movement and stationary acceptability change.

## Out of Scope

Live API retrieval, changes to the web app or Typer prototype, and integration of the experimental implementation into main are outside this experiment.

## Further Notes

Keep the single implementation attempt on one-shot. Record toolchain friction, review findings that caused rework, and their resolutions in the experiment's friction log. Run the complete repository review workflow on the integrated implementation, including a clean final CodeRabbit review or a reported blocker. At retrospective, compare the result with these acceptance cases and record what to carry into the next iteration on main.
