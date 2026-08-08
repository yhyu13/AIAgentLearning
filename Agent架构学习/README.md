# Agent 架构学习

> AI Agent 是当前最热的工程方向：从 ReAct 到 Multi-Agent，从工具调用到 Computer Use，
> 从单一 LLM 调用到复杂状态机。本目录沉淀 Agent 架构相关的学习资料、代码、思考。

## 📂 目录结构

```
Agent架构学习/
├── README.md          # 本文件 - 学习路线总览
├── kanban/            # 学习任务看板
│   └── kanban.md
├── mindmap/           # Agent 架构技术全景图
│   ├── Agent技术全景.md
│   └── Agent技术全景.html
└── resources/         # 论文 / 代码 / 笔记
```

## 🧭 学习路线

### 🔰 基础篇（第 1-2 周）
- ReAct 论文精读 + 复现
- Function Calling / Tool Use 原理
- 第一个 LangChain Agent

### ⚙️ 进阶篇（第 3-4 周）
- LangGraph 状态机编程
- Memory 系统（短期/长期/工作记忆）
- RAG + Agent 结合

### 🚀 高级篇（第 5-8 周）
- Multi-Agent 协作（CrewAI / AutoGen）
- Anthropic Computer Use
- OpenAI Operator / Deep Research
- Agent 安全 & 沙箱

### 🏗 实战篇（第 9-12 周）
- 从零搭一个生产级 Agent
- 可观测性 + 成本优化
- 评估体系

## 📚 核心论文 / 资料

| 论文 / 资料 | 核心贡献 | 优先级 |
|------------|----------|--------|
| ReAct: Synergizing Reasoning and Acting | Reason + Act 范式 | ⭐⭐⭐⭐⭐ |
| Reflexion: Language Agents with Verbal Reinforcement | 自我反思 | ⭐⭐⭐⭐⭐ |
| Toolformer | 模型自主学工具调用 | ⭐⭐⭐⭐ |
| Voyager: An Open-Ended Embodied Agent | 长期技能积累 | ⭐⭐⭐⭐ |
| Generative Agents | Multi-Agent 模拟社会 | ⭐⭐⭐⭐ |
| Anthropic Building Effective Agents | 工程最佳实践 | ⭐⭐⭐⭐⭐ |

## 🔗 相关链接

- [技术全景脑图](./mindmap/Agent技术全景.html)
- [看板任务](./kanban/kanban.md)
