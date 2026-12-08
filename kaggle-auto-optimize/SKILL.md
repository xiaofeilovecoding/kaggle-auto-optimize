---
name: kaggle-auto-optimize
description: Discover, reproduce, and improve baselines for Kaggle competitions. Use to research public solutions, choose a reproducible starting point, design local validation around the official metric and submission rules, and run measured experiments for prediction, forecasting, notebook, or optimization competitions.
---

# Kaggle Auto Optimize

Build a reproducible baseline for the target Kaggle competition and improve it using measured experiments. Carry forward the best validated baseline whenever an experiment fails or the evidence is inconclusive.

## Establish the competition contract

Use the competition linked or named in the task, or resolve the slug from the active workspace. Check its Overview, Evaluation, Data, and Rules. Record the metric or rubric, direction, aggregation, test or scoring unit, submission format, runtime constraints, and eligibility of external data, pretrained assets, and public code. Use the sample submission or official validator when provided. In a new run directory or isolated checkout, retain the existing baseline and its rollback artifacts.

Choose a local validation protocol based on how test cases are formed. Use [Kaggle playbook](references/kaggle-playbook.md) for matching splits, evaluators, and submission checks to the task, and for examples from prior competitions. For Google Quantum AI Verifiable Quantum Circuit Compilation, also read the [VQCC playbook](references/vqcc-playbook.md) for its three tasks, artifact layout, and verifier settings. For other competitions, use their own required contract and any relevant public evidence.

## Discover and reproduce

1. Search Kaggle Code, Discussion, and Writeups, leaderboard snapshots, GitHub history, and relevant papers. Search for the competition and for mechanisms that address its bottlenecks. Read several strong solutions and adjacent historical methods. Track which component produced the claimed gain and which conditions made it work.
2. Trace each viable candidate to a pinned Notebook version or commit, the implementation entry point, data and model versions, and the license for each reused dependency. Mark what can be rebuilt from source and what depends on existing weights, predictions, compiled outputs, or an incomplete description. Use hashes to identify identical artifacts where useful.
3. Evaluate the strongest reproducible candidates and the incumbent on the same local split, scorer, and execution budget. Record the baseline command, validation result, runtime, and remaining gap to the public reference. When a promising solution cannot be rebuilt, preserve the method as a research lead and report the available evidence separately.

## Improve, verify, and record

1. Identify a measured bottleneck. Propose one reversible change with an expected gain, affected files, preserved behavior, a cheap initial test, and a result that would rule it out. Check recent failed attempts before revisiting an idea.
2. Freeze the evaluator, data, validation units, and budget. Run an initial screen, then compare A/B on the same held-out cases using the full metric or a faithful local equivalent. Confirm an apparent gain on suitable independent evidence, such as an untouched time window, group holdout, additional seed, or separate verifier panel. Examine weak slices, variance, runtime, and memory alongside the score.
3. Before promoting a submission-ready candidate, validate the exact artifact or notebook output against the competition contract. For hosted code, test the supported runtime and mounted inputs with a fresh run. Track local checks, third-party claims, and verified Kaggle receipts with their own dates and evidence. Keep the incumbent when the improvement is within evaluation noise or fails a required check.
4. Record pins, source findings, commands, artifacts, measured outcomes, failed hypotheses, and a rollback path in the [experiment record](references/experiment-record.md). Carry lessons and their limits into the next iteration.

Stay within the requested run or compute budget. Obtain authorization for any Kaggle upload, public Notebook or dataset change, or external publication that the request does not already authorize.
