# Experiment record

Use one record per hypothesis. Keep links or paths relative to the run directory where practical.

| Field | Record |
| --- | --- |
| Competition | Slug, official metric or rubric and direction, aggregation, artifact contract, and runtime budget |
| Hypothesis | One change, expected score or cost impact, required behavior, and the outcome that would rule it out |
| Baseline and challenger | Code revisions, commands, artifact paths or hashes, resource needs, and rollback path |
| Source provenance | Author, pinned source file and lines or Notebook version, dataset and model versions, license evidence, reproduction status, and relevant components |
| Frozen setup | Local scorer or official verifier version, environment, split and held-out validation units, preprocessing, seeds if relevant, and unchanged inputs or components |
| A/B | Baseline and candidate values per fold, panel, or rubric check, resource measurements, observed variation, and independent checks |
| Decision | Keep, revert, or investigate. Record what generalizes, the condition that broke the idea, and the next experiment it informs |
| Evidence | Exact artifact hash or submitted Notebook version, runtime logs, and scorer output. Add a Kaggle receipt, leaderboard type, and timestamp when measured there |

Use the competition's aggregation rule for multi-output or multi-task scores. For projections, record the reference result, calculation, and assumptions. Link failed results to the smallest case that explains them when one is available.

## Example decision

Two forecasting Notebooks report similar public scores. One provides its cutoff dates and a runnable training entry point. Rebuild it, then compare both eligible candidates on the same historical windows. Record the variance by window before switching the baseline.

An added lag feature improves the development windows and hurts an untouched recent window. Record the window, affected series, training and inference cutoffs, and the size of the regression. Keep the incumbent and use that evidence to design the next experiment.
