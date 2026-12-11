# Home Automation Analytics CLI

The CLI helps operators understand home automation model performance by turning a control’s evidence CSV into terminal visualizations.

## Responsibilities

- Read a local evidence CSV and produce visualizations offline.
- Provide a single-variant view showing ranked performance for model-condition combinations.
- Provide a comparison view showing how those rankings change across two evaluation variants.

Reading evidence directly from the web app’s CSV API is a possible extension. A local CSV is sufficient for either view.

## Technical direction

Use Bend for the CLI. Verifiable reporting calculations are a project goal. For each report, identify the mathematical properties that determine whether the displayed result is correct.

## Prototype references

The Typer prototype in `../home-automation-analytics` includes the `haa-report view` and `haa-report compare` commands. They provide examples of how to present rankings, ties, supporting evidence, and exclusions in a terminal. Earlier experiments are available in the UTM host share.

Use these examples when designing a visualization. The feature spec defines the calculation and presentation that the new CLI should provide.

## Homelab use and reuse

An operator should be able to install the app on a homelab and try a representative task before connecting personal data. Document the prerequisites, startup command, expected result, and cleanup. Keep the domain knowledge on main usable by people building their own personal software. Explain the operator need and the behavior they can rely on, including examples that make the distinction between correct and incorrect results clear.
