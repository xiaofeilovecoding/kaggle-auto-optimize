# Kaggle playbook

## Read the current competition

Record the competition slug and official links. Identify what is scored, what must be submitted, and how Kaggle runs it. A prediction competition may accept a file, a code competition may rerun a Notebook on hidden inputs, and an optimization contest may score an artifact using a verifier. Some tasks use a judging rubric. Take the output format, scoring direction, aggregation, compute limits, and reuse rules from that competition.

Use the official scorer or verifier when available. If using a local implementation, check its formula against the official specification and a small example with a known answer. Note differences you cannot reproduce locally. For judged tasks, define a rubric-aligned check with evidence for each criterion and record who or what performed the review.

## Choose validation that matches the test

| Test design | Local protocol | Check before promotion |
| --- | --- | --- |
| Independent labeled examples | Fix a representative holdout or folds. Stratify only when the labels and metric make it appropriate. | Apply the official aggregation to held-out predictions. Review rare classes and important slices. |
| Repeated entities or correlated samples | Split on the entity or source the test is expected to hold out, such as a patient, user, document, site, session, or clip. Use the competition's supplied folds if applicable. | Check group overlap and near-duplicates across splits. Fit transformations and learned preprocessing within each training fold. |
| Future time windows | Preserve chronological cutoffs, forecast horizon, and feature availability. Use several historical windows when available. | Compare on an untouched recent window. Check for information from after each cutoff in features and target-derived weights. |
| Notebook rerun on hidden inputs | Test the exact submitted Notebook from a clean session with the allowed dependencies, mounted data, internet setting, and compute limits. Use structurally equivalent sample inputs. | Match schema, file location and name. Confirm memory and runtime, including initialization and scoring-relevant inference. |
| Search, optimization, or verified artifacts | Check output feasibility and use the official score or a faithful evaluator. A cheap proxy can shortlist candidates. | Recheck finalists with the target scorer against the full contract. Where outcomes are stochastic, compare across independent cases or seeds. |

Choose the rows that apply together. A forecasting Notebook may need both a chronological holdout and a clean hosted rerun. Cross-validation reduces uncertainty about the baseline. The public leaderboard is a distinct external measurement and may cover a different test subset. Preserve independent local evidence when deciding whether to replace the incumbent.

## Look beyond the winning score

Search writeups and discussions for how finalists chose splits, features, models, post-processing, search heuristics, or runtime trade-offs. Follow each useful claim to a Notebook revision, source file, or released artifact. Build a small comparison slate containing the incumbent and the strongest runnable candidates within the competition rules and available resources. Include a promising method from a neighboring competition when its assumptions match the task.

Record whether the source rebuilds outputs, uses released weights, edits an existing artifact, or mainly documents an idea. Pin any reused models, data, preprocessing, environment and generation commands. Verify license and competition eligibility before incorporating them. Check short-run results under the actual metric before spending the full experiment budget.

## Lessons from earlier Kaggle competitions

| Competition | Evidence from the event | What to transfer |
| --- | --- | --- |
| M5 Forecasting – Uncertainty (2020) | A participant writeup used three historical 28-day validation windows to test sensitivity to the cutoff. Its metric was weighted scaled pinball loss. | Match the forecast horizon and use several realistic cutoffs when possible. Preserve a recent holdout for confirmation. [Validation writeup](https://www.kaggle.com/c/m5-forecasting-uncertainty/discussion/163219) |
| Feedback Prize – English Language Learning (2022) | The competition used mean columnwise root mean squared error (MCRMSE) and ran submitted code. | Implement the official multi-output aggregation and validate the full inference path as well as the score. [Competition evaluation](https://www.kaggle.com/c/feedback-prize-english-language-learning) |
| ARC Prize 2024 | The official data description specifies exact grid matching and explains that a Notebook rerun replaces the placeholder test challenges. | Hold out entire tasks when measuring transfer. Check inference on new task IDs and validate the exact JSON output convention. [Official data description](https://www.kaggle.com/competitions/arc-prize-2024/data?select=sample_submission.json) · [Rules](https://www.kaggle.com/competitions/arc-prize-2024/rules) |
| Santa 2024 – The Perplexity Permutation Puzzle | The first-place writeup describes using a cheaper model to prune candidates before running the target Gemma scorer. | In search problems, measure the proxy's effect on shortlist quality and rescore finalists under the target evaluator. Check the permutation constraint separately. [First-place writeup](https://www.kaggle.com/competitions/santa-2024/writeups/hamiltonians-1st-place-solution) |

## Check the artifact that will be scored

Use the official sample submission or contract to check IDs, columns, dtypes, output structure, and constraints. For an archive, inspect its members and hash the final bytes. For a Notebook, retain the tested version, input revisions, output path, and run logs. Record the actual Kaggle result when available and tie it back to that artifact or Notebook version. If only a local result is available, preserve the validation settings and keep the score labeled accordingly.
