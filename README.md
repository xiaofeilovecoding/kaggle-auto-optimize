# Kaggle Auto Optimize

[简体中文](README.zh-CN.md)

A Codex Agent Skill for finding strong public implementations, reproducing their results, and improving them through controlled experiments. It is configured for the [Google Quantum AI Verifiable Quantum Circuit Compilation competition](https://www.kaggle.com/competitions/google-verifiable-quantum-circuit-compilation).

## Workflow

1. **Discover.** Search Kaggle, GitHub, and papers for strong implementations and individual techniques. Trace claims to versioned source code, dependencies, and licenses.
2. **Reproduce.** Separate full source builds, compiled-circuit edits, numerical refits, and repackaging. Run the same official verifier to choose a baseline you can rebuild.
3. **Improve.** Freeze the evaluator and change one thing. Keep gains that hold on an independent check, and record the reasons failed attempts were dropped.
4. **Record.** Preserve build commands, artifact hashes, per-task costs, verification receipts, and the rollback point. Identify local verifier results and actual Kaggle scores explicitly.

The [playbook](kaggle-auto-optimize/references/vqcc-playbook.md) covers inverse square root, DQI, and DF-THC chemistry. The [experiment record](kaggle-auto-optimize/references/experiment-record.md) turns source reading and A/B outcomes into reusable notes. The optional Python 3.11+ helper checks a one-task comparison against archive hashes and verifier receipts.

## Install in Codex

Run in Codex with the skill installer available.

```text
$skill-installer install https://github.com/xiaofeilovecoding/kaggle-auto-optimize/tree/main/kaggle-auto-optimize
```

You can also clone the repository and copy the inner `kaggle-auto-optimize/` directory into your Codex skills directory. Start a new session to pick up the installed skill.

## Example

```text
Use $kaggle-auto-optimize to find the strongest reproducible DQI baseline.
Compare it with our current candidate using the official verifier, then
try one reversible change and verify it under an independent salt.
Prepare the run record and a local candidate. Keep the upload for later.
```

Use your own competition workspace and obtain the official materials from Kaggle. This repository contains the workflow, references, and an offline comparison helper. Kaggle uploads and publication are separate user-authorized steps.

## Method references

- Multi-repository discovery and pinned source evidence. [Oh My OpenAgent Librarian](https://github.com/code-yeongyu/oh-my-openagent/blob/dev/packages/omo-opencode/src/agents/librarian.ts)
- Turning related work into hypotheses and targeted experiments. [ARIS idea-discovery](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep/blob/main/skills/idea-discovery/SKILL.md)
- Reversible measured iteration and experiment history. [Codex Autoresearch](https://github.com/leo-lilinxiao/codex-autoresearch)

Released under the [MIT License](LICENSE).
