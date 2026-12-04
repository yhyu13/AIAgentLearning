# AGENTS.md — AI Agent 学习仓库

## 这个仓库是什么
纯文本 Markdown 学习仓库，Git 管理，无后端。两条学习线：**Agent 架构** 与 **FDE × AI 产品经理**。
本文件是仓库级契约：新会话先读本文件和对应学习线的 `README.md`，再动手。

## 目录约定

| 路径 | 放什么 |
| --- | --- |
| `Agent架构学习/` | 技术架构学习路线、看板、全景脑图、论文与资料 |
| `FDEAI产品经理学习/notes/` | 章节笔记，按「金句 → 我的理解 → 怎么用 → 复述题」拆解 5–7 个概念 |
| `FDEAI产品经理学习/notes/cheatsheet-all.md` | A4 一页速查卡合集，新增章节后同步更新 |
| `FDEAI产品经理学习/.reference/` | 源材料（.docx）+ `extract_docx.py` 提取脚本，不是成品笔记 |
| `*/kanban/kanban.md` | 学习看板；`*/mindmap/` | 脑图源文件与渲染版 |

## 必须遵守的格式

1. **看板**：文件头保留 `kanban-plugin: basic` YAML；分区为 Backlog / In Progress / Done / 季度目标 / 更新日志。任务用 `- [ ]`，完成用 `- [x]` 并在条目开头写日期，如 `- [x] 2026-08-06 读完 ReAct 论文`。**不要删改历史 Done 行。**
2. **脑图**：`.md` 是 Markmap 源文件，`.html` 是渲染版。改 `.md` 后必须重新渲染 `.html`，两者内容必须同步；`.excalidraw.md` 是另一种表达，不替代 `.md`。
3. **笔记**：新章节笔记放进对应学习线的 `notes/`，文件名用 `chNN-主题.md`；深度长文用 `deep-analysis-*.md`。
4. **README 里的「后续计划」是待办，不是现状。** 判断仓库状态看目录实际内容，不看计划列表。

## 证据标准
- 论文、官方文档、源码结论必须写出处（URL 或 `file:line`），不能只写「我看到」。
- 自己的判断标「我的理解」或「推断」，和事实分开。
- 引用 `AgentSkillsVault/FDE/` 里的 skill 时写真实路径，不要假设它在本仓库内。

## Definition of done
- [ ] 笔记落到正确目录，格式符合上面第 3 条
- [ ] 看板状态更新，Done 带日期
- [ ] 脑图 `.md` 改动后 `.html` 已同步重渲染
- [ ] `git status --short` 干净，提交信息可追溯（现有习惯：`sync(<host>): <时间> - N files` 或描述性文字）
