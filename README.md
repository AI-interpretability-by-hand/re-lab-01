# 01 · Where does an answer begin?

**模型从哪个位置开始回答？**

[教材 · Read the chapter](https://ai-interpretability-by-hand.chris02.chatgpt.site/#01) · Python 3.12 · Standard library · 标准库

档案馆的助手刚读完问题，屏幕上还没有一个回答的字。此刻能读出它更想说「有」还是「无」吗？

The archive assistant has read your question. Its reply is still blank. Can you already measure whether it favors “yes” or “no”?

## 练习 · Exercise

打开 `lab.py`，找到 `# TODO average`。逐坐标求当前位置及之前所有 token 的平均向量，包含当前位置。 将 `todo("average")` 替换为你的表达式。

Find `# TODO average` in `lab.py`. Compute the coordinate-wise mean over tokens through the current position, inclusive. Replace `todo("average")` with your expression.

## 运行 · Run

从本仓库的根目录运行。练习起点会显示 `NotImplementedError`，补全代码后即可计算并测试。

Run inside this repository. The starter raises `NotImplementedError` until you fill in the marked expression.

```bash
uv sync --locked
uv run --locked python lab.py
uv run --locked python -m unittest -v
```

## 改一个条件 · Change one factor

只换最后一个 token，前两个状态会变吗？

Change only the last token. Which earlier states move?

## 版本 · Revisions

Git 练习仓用 `start` 和 `solution` 两个标签。导入器已建立 `student` 分支。比较时可以留在当前分支。若用 ZIP 解压，请直接比较两个版本里的 `lab.py`。

Git users can inspect the two tags while staying on their current branch. The importer starts you on `student`. For ZIP snapshots, compare `lab.py` in each version.

```bash
git diff start solution -- lab.py
git diff solution -- lab.py
```
