# Experiment record

Use one record per hypothesis. Keep links or paths relative to the run directory where practical.

| Field | Record |
| --- | --- |
| Hypothesis | Task, one change, expected cost impact, invariants, and the outcome that would rule it out |
| Baseline and challenger | Generator revisions and commands, artifacts, CPU/memory needs if relevant, and rollback path |
| Source provenance | Author, source locator or file and lines at a pinned revision, Notebook and dataset versions, license evidence, build category, and affected components |
| Frozen setup | Official verifier version, environment, precise CLI, task inputs, fixed panels and salts, and unchanged task members |
| A/B | Task cost on both sides for each panel, correctness evidence, and reason for any variance |
| Decision | Keep, revert, or investigate. Record what generalizes, the condition that broke the idea, and the next experiment it informs |
| Evidence | Final archive SHA-256, member digests, receipts and failure logs. Add a Kaggle receipt and timestamp when measured there |

Include all three component costs when changing the baseline or preparing a final candidate. If you use a score projection, give the calculation and the reference baseline explicitly.

## Example decision

Two public Notebooks report the same score. Their DQI artifact hashes match, and one includes a runnable generator with pinned dependencies. Record one circuit lineage and mark the source-generating Notebook as the best reproduction lead. Time the generator and run the unchanged official verifier before using that score as the reproducible baseline.

The revised DQI borrows one scratch qubit and adds a small number of gates. First measure that the borrowed wire is returned correctly on every tested control path. Verify value and phase against the baseline on a shared panel, then compare both under independent official salts. If an additional rare error cancels the width saving, keep the incumbent and save the input pattern and cleanup precondition for the next design.
