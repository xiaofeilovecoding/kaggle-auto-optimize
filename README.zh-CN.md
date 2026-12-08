# Kaggle Auto Optimize

[English](README.md)

这是一个通用于 Kaggle 比赛的 Codex Agent Skill。它会按赛事指标、测试集构造和提交规则设计验证，寻找并复现强公开方案，再用受控实验改进基线。

## 工作流程

1. **设计验证。** 阅读官方评测、数据和规则，按测试集的生成方式选择本地划分或验证器。
2. **找实现并复现。** 从 Kaggle 代码、讨论和赛后总结，以及 GitHub 和论文中追溯有效方法。用同一验证口径比较能跑通的候选。
3. **改进并复验。** 每轮只改一处，用独立验证检查收益，再核对实际提交文件或 Notebook 输出。
4. **记录经验。** 保留源码版本、运行命令、分数、耗时、失败原因和回退点。把 Kaggle 成绩关联到对应的提交文件或 Notebook 版本。

[通用手册](kaggle-auto-optimize/references/kaggle-playbook.md)涵盖预测、分组和时间切分、Notebook 重跑，以及用官方评估器做搜索优化，并收录 M5、Feedback Prize、ARC Prize 2024 和 Santa 2024 的经验。[实验记录模板](kaggle-auto-optimize/references/experiment-record.md)用于沉淀每轮结果。

针对 Google Quantum AI 量子电路编译赛，[VQCC 专项手册](kaggle-auto-optimize/references/vqcc-playbook.md)补充了反平方根、DQI 和 DF-THC 化学的验证方法。专项 Python 3.11+ 工具可根据实际 ZIP 和官方验证记录比较一次单项改动。

## 安装到 Codex

在提供 Skill 安装器的 Codex 会话中执行。

```text
$skill-installer install https://github.com/xiaofeilovecoding/kaggle-auto-optimize/tree/main/kaggle-auto-optimize
```

也可以克隆仓库，把内层 `kaggle-auto-optimize/` 目录复制到 Codex 的 Skills 目录。安装后开启新会话。

## 使用示例

```text
用 $kaggle-auto-optimize 研究这场 Kaggle 时序预测赛。
复现一份强公开基线，在几个历史窗口对比，再用未参与调参的
近期窗口检验一个新特征是否有效。
```

```text
用 $kaggle-auto-optimize 优化 Google Quantum AI 量子电路编译赛。
找一份可从源码重建的 DQI 候选，与我们当前的基线比较，
再用官方验证器复验一处可回退的改动。
```

在比赛工作区调用 Skill，并从 Kaggle 获取官方数据和评测材料。Kaggle 上传和公开发布按你的请求授权执行。

## 方法来源

- 跨仓库查找真实实现，固定源码证据。 [Oh My OpenAgent Librarian](https://github.com/code-yeongyu/oh-my-openagent/blob/dev/packages/omo-opencode/src/agents/librarian.ts)
- 从相关工作提取假设，设计能区分结果的实验。 [ARIS idea-discovery](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep/blob/main/skills/idea-discovery/SKILL.md)
- 用可回退的测量循环保留有效改动。 [Codex Autoresearch](https://github.com/leo-lilinxiao/codex-autoresearch)

本仓库采用 [MIT 许可证](LICENSE)。
