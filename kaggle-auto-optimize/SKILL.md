---
name: kaggle-auto-optimize
description: Discover, reproduce, and improve verifiable baselines for Kaggle's Google Quantum AI Verifiable Quantum Circuit Compilation competition. Use to trace high-scoring implementations, compare source-backed candidates, optimize invsqrt, DQI, or DF-THC chemistry, and verify each experiment with the official metric and a reproducible record.
---

# Kaggle Auto Optimize

Find the strongest eligible starting point you can reproduce, explain which code produces the gain, and use measured experiments to improve it. Treat discovery, reproduction, and optimization as distinct deliverables. Carry forward the current verified baseline whenever a challenger fails.

## Discover and reproduce the baseline

1. Establish the current baseline, authorized scope, verifier version, and exact bytes of existing submissions. Work in a new run directory or isolated Git checkout. Keep existing candidates, logs, and rollback artifacts available.
2. Search Kaggle Code and Discussion, leaderboard snapshots, linked datasets, GitHub code and history, and relevant papers. Search for the mechanism as well as competition names and scores. Read several strong implementations, including those with smaller overall scores but stronger individual components. Trace the generator entry point, significant functions, dependencies, artifacts, and license to pinned revisions. Use file and line links and deduplicate identical circuit contents by SHA-256.
3. Label each component as source-generated, edited from a compiled input, numerical refit only, or repackaged. Record the public Notebook version, dataset versions, and license evidence for each reused input. A public score, a reusable implementation, and a byte-identical rebuild are separate claims.
4. Compare the best eligible sources and the current baseline with the same official verifier settings. Use all three component costs for a baseline switch. If no complete public source build is stronger, consider compatible source-generated components individually and keep compiled portfolios as comparison evidence. Preserve the strongest result you can substantiate, the gap to the comparison target, and the rebuild command.

## Improve and verify

1. Identify a measurable bottleneck and propose one reversible change. Write down the mechanism, predicted cost impact, invariants, smallest discriminating test, and the result that would rule it out. Compare against recent attempts before revisiting the same idea. Keep the other tasks' files byte-identical for a one-task experiment.
2. Run the cheapest meaningful test first, then A/B with a frozen evaluator and input protocol. Use the task guidance in [VQCC playbook](references/vqcc-playbook.md). Where official sampling depends on the artifact hash, use paired fixed inputs to explain the difference and additional official salts to check robustness. Measure the actual metric, peak width, errors, and relevant resource counts.
3. Promote a candidate after its gain survives an independent fixed validation panel or salt and full applicable verifier checks. Hash the final ZIP and bind the verification receipts to those bytes. Run full verification for all three tasks on a submission-ready package. Use the unchanged verified baseline if the candidate fails or evidence remains inconclusive.
4. Record the experiment while it is reproducible. Include pins, commands, license evidence, component costs, local and Kaggle evidence, archive hashes, failed hypotheses, and the rollback path. Use [experiment record](references/experiment-record.md) as a starting point. For another iteration, carry forward the result and its failure conditions. Use the script in the playbook when comparing compatible archive-bound receipts.

Keep results scoped to the requested run or verification budget. Kaggle submissions, public Notebook or dataset changes, and external publication require authorization for those actions. Check the current competition rules before using third-party material or producing a prize-eligible submission.
