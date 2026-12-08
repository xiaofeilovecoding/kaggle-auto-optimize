# Kaggle Auto Optimize

[简体中文](README.zh-CN.md)

A Codex Agent Skill for finding, reproducing, and improving baselines across Kaggle competitions. It adapts validation and submission checks to the event's metric, test design, and rules.

## Workflow

1. **Set up validation.** Read the official evaluation, data, and rules. Match the local split or verifier to how Kaggle forms its test cases.
2. **Find and reproduce.** Search Kaggle Code, Discussion, and Writeups, plus GitHub and papers. Trace strong methods to their source and compare runnable candidates on the same validation protocol.
3. **Improve and verify.** Change one thing, confirm gains independently, and check the exact submission file or Notebook output.
4. **Record.** Keep source versions, commands, scores, runtime, failed attempts, and a rollback point. Link Kaggle results to the artifact or Notebook version that produced them.

The [general playbook](kaggle-auto-optimize/references/kaggle-playbook.md) covers prediction, grouped and time-based splits, hosted Notebook reruns, and optimization with an official evaluator. It draws examples from M5, Feedback Prize, ARC Prize 2024, and Santa 2024. Use the [experiment record](kaggle-auto-optimize/references/experiment-record.md) to capture the results of each iteration.

For the Google Quantum AI competition, the [VQCC playbook](kaggle-auto-optimize/references/vqcc-playbook.md) adds inverse square root, DQI, and DF-THC chemistry checks. Its optional Python 3.11+ helper compares one changed task using the exact ZIPs and verifier receipts.

## Install in Codex

Run in Codex with the skill installer available.

```text
$skill-installer install https://github.com/xiaofeilovecoding/kaggle-auto-optimize/tree/main/kaggle-auto-optimize
```

You can also clone the repository and copy the inner `kaggle-auto-optimize/` directory into your Codex skills directory. Start a new session to pick up the installed skill.

## Examples

```text
Use $kaggle-auto-optimize for this Kaggle forecasting competition.
Rebuild a strong public baseline, compare it on historical windows,
and confirm one feature change on an untouched recent window.
```

```text
Use $kaggle-auto-optimize for Google Quantum AI VQCC.
Compare a source-rebuildable DQI candidate with our current baseline
and verify one reversible change using the official verifier.
```

Run the Skill in the competition workspace with data and evaluation materials obtained from Kaggle. Kaggle uploads and publication follow the authorization in your request.

## Method references

- Multi-repository discovery and pinned source evidence. [Oh My OpenAgent Librarian](https://github.com/code-yeongyu/oh-my-openagent/blob/dev/packages/omo-opencode/src/agents/librarian.ts)
- Turning related work into hypotheses and targeted experiments. [ARIS idea-discovery](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep/blob/main/skills/idea-discovery/SKILL.md)
- Reversible measured iteration and experiment history. [Codex Autoresearch](https://github.com/leo-lilinxiao/codex-autoresearch)

Released under the [MIT License](LICENSE).
