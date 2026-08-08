# FDE × AI 产品经理学习

> FDE（Forward Deployed Engineer，前线部署工程师）× AI 产品经理，是当下 AI 落地浪潮里最稀缺的双修岗位：
> 既要像 PM 一样懂用户、写 PRD、算 ROI，又要像工程师一样能写代码、能调 Prompt、能交付 POC。
> 典型雇主：Palantir、OpenAI、Anthropic、Scale AI、各大厂的 ToB AI 团队。

## 📂 目录结构

```
FDEAI产品经理学习/
├── README.md          # 本文件 - 学习路线总览
├── notes/             # 章节学习笔记 + 速查卡（结构化拆解）
│   ├── ch02-mvp-2weeks.md
│   ├── ch03-deployment-last-mile.md
│   ├── ch04-customer-engagement.md
│   ├── deep-analysis-fde.md
│   └── cheatsheet-all.md
├── kanban/            # 看板任务（纯 Markdown，可用 Logseq/Obsidian 打开）
│   └── kanban.md
├── mindmap/           # 脑图（Markmap 格式，.md 是源文件，.html 是渲染版）
│   ├── 技能树.md
│   ├── 技能树.html
│   └── 技能树.excalidraw.md
├── resources/         # 学习资料沉淀（书单/文章/POC 记录）
└── .reference/        # 源材料 + 提取脚本（每章源 .docx 拆出来的 .md 草稿）
    ├── extract_docx.py
    └── _raw/
```

## 🧭 学习路线（3 个月速成版）

| 阶段 | 时长 | 核心目标 | 关键产出 |
|------|------|----------|----------|
| **P0 基础补齐** | 第 1-2 周 | Python 熟练 + LLM 原理 + Prompt 进阶 | 1 个 ChatGPT 复刻 demo |
| **P1 产品思维** | 第 3-4 周 | 用户访谈 + PRD 写作 + 优先级方法 | 1 份完整 AI 产品 PRD |
| **P2 技术深入** | 第 5-8 周 | RAG / Agent / 工具调用 / 评估体系 | 1 个端到端 Agent POC |
| **P3 客户交付** | 第 9-12 周 | POC 设计 + 部署上线 + ROI 评估 | 1 份客户交付复盘文档 |

## 📖 已读章节笔记

| 来源 | 笔记 | 速查 | 状态 |
|------|------|------|------|
| 第 2 章 · 快速原型 MVP | [notes/ch02-mvp-2weeks.md](./notes/ch02-mvp-2weeks.md) | [cheatsheet-all.md](./notes/cheatsheet-all.md) | ✅ 2026-08-08 |
| 第 3 章 · 部署的艺术 | [notes/ch03-deployment-last-mile.md](./notes/ch03-deployment-last-mile.md) | 同上 | ✅ 2026-08-08 |
| 第 4 章 · 与客户并肩作战 | [notes/ch04-customer-engagement.md](./notes/ch04-customer-engagement.md) | 同上 | ✅ 2026-08-08 |
| 🆕 深度解析 · FDE 数据特种兵 | [notes/deep-analysis-fde.md](./notes/deep-analysis-fde.md) | 同上 | ✅ 2026-08-08 |

> 📌 **如何用这些笔记**：
> - 章节笔记按"金句 → 我的理解 → 怎么用 → 复述题"拆解 5-7 个核心概念
> - 深度解析按"中心论点 + 6-10 个论点 + 数据表 + day-job 启示"组织
> - 末尾的速查卡合集打一张 A4 贴工位
> - 配套的 skill 在 `AgentSkillsVault/FDE/`：
>   - `book-chapter-to-vault/` 处理教材章节
>   - `analysis-to-vault/` 处理行业长文/分析报告

## 📚 推荐书单

- 《Inspired：如何创造伟大的产品》— Marty Cagan（PM 圣经）
- 《AI 产品经理手册》— 先行者必备
- 《Hands-On Large Language Models》— Jay Alammar（技术原理 + 代码）
- 《Designing Machine Learning Systems》— Chip Huyen（MLOps 思维）
- 《The Palantir Playbook》— 公开 FDE 面试经验
- 《FDE·AI 时代前沿部署工程师》— 已读第 2-4 章 + 《深度解析 FDE》行业长文，笔记见上

## 🛠 工具栈

- 编辑/开发：Cursor + Claude Code
- 看板：Logseq / GitHub Projects
- 脑图：Markmap（这个仓库就是）
- 笔记：纯 Markdown + Git 管理
- .docx 拆解：python-docx + 自写 `extract_docx.py`（见 .reference/）

## 🔗 相关链接

- [技能树脑图（.md 源）](./mindmap/技能树.md) — 整体能力地图，已纳入第 2-4 章节点
- [技能树脑图（.html 渲染）](./mindmap/技能树.html)
- [看板任务](./kanban/kanban.md) — 当前学习进度
- [速查卡合集](./notes/cheatsheet-all.md) — 一页 A4，可打印贴工位
