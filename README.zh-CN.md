# Kaggle Auto Optimize

[English](README.md)

这是一个 Codex Agent Skill，帮助你找到强公开实现、复现基线，并通过受控实验逐步改进。当前针对 [Google Quantum AI 可验证量子电路编译赛](https://www.kaggle.com/competitions/google-verifiable-quantum-circuit-compilation)。

## 工作流程

1. **找实现。** 在 Kaggle、GitHub 和论文里寻找整体高分方案和单项优势方法，把成绩和技巧追溯到具体的源码版本、依赖和许可证。
2. **复现基线。** 标明每一项是从源码生成、修改已编译电路、仅重拟合数值，还是直接重打包。用同口径官方验证器挑选可重建的基线。
3. **做优化。** 冻结评测条件，每轮只改一处。有提升的候选需通过独立验证。失败的实验留下原因和适用边界。
4. **沉淀经验。** 保存生成命令、工件哈希、分项成本、验证收据和回退点，分别记录本地验证结果与 Kaggle 实际成绩。

[赛事手册](kaggle-auto-optimize/references/vqcc-playbook.md)覆盖反平方根、DQI 和 DF-THC 化学三项。[实验记录模板](kaggle-auto-optimize/references/experiment-record.md)用于整理源码阅读、A/B 结果和失败经验。可选的 Python 3.11+ 工具核对 ZIP 哈希和验证记录，再比较单项改动的实测成本。

## 安装到 Codex

在提供 Skill 安装器的 Codex 会话中执行。

```text
$skill-installer install https://github.com/xiaofeilovecoding/kaggle-auto-optimize/tree/main/kaggle-auto-optimize
```

也可以克隆仓库，把内层 `kaggle-auto-optimize/` 目录复制到 Codex 的 Skills 目录。安装后开启新会话。

## 使用示例

```text
用 $kaggle-auto-optimize 找当前可复现的最强 DQI 源码基线。
用官方验证器和我们的候选对照，在基线上试一处可回退的改动，
再用独立盐复验。保存实验记录和本地候选，暂不上传。
```

在自己的比赛工作区执行，并从 Kaggle 获取官方材料。这个仓库提供工作流程、参考手册和离线比较工具。上传提交和公开发布是单独授权的操作。

## 方法来源

- 跨仓库查找真实实现，固定源码证据。 [Oh My OpenAgent Librarian](https://github.com/code-yeongyu/oh-my-openagent/blob/dev/packages/omo-opencode/src/agents/librarian.ts)
- 从相关工作提取假设，设计能区分结果的实验。 [ARIS idea-discovery](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep/blob/main/skills/idea-discovery/SKILL.md)
- 用可回退的测量循环保留有效改动。 [Codex Autoresearch](https://github.com/leo-lilinxiao/codex-autoresearch)

本仓库采用 [MIT 许可证](LICENSE)。
