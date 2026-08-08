# Agent 架构 · 技术全景

> Markmap 脑图源文件。预览方式：
> 1. VS Code 安装 Markmap 插件
> 2. 命令行 `markmap Agent技术全景.md` 生成 HTML
> 3. 渲染版：[Agent技术全景.html](./Agent技术全景.html)

---

## Agent 范式

### Reasoning + Acting
- ReAct
- ReWOO
- MRKL

### Plan-and-Execute
- Plan-and-Execute
- BabyAGI
- AutoGPT

### Reflection
- Reflexion
- Self-Refine
- Constitutional AI

### Tree Search
- Tree of Thoughts
- LATS
- RAP

## 核心组件

### LLM 大脑
- 基础模型选型（GPT-4o / Claude 3.5 / Gemini）
- 推理模型（o1 / o3 / DeepSeek-R1）
- 开源模型（Llama / Qwen / Mistral）
- 本地部署（Ollama / vLLM / TGI）

### Memory 系统
- 短期记忆（Context Window）
- 工作记忆（Scratchpad）
- 长期记忆（向量库 / KV 存储）
- 情景记忆（Episodic）
- 语义记忆（Semantic）

### Tools
- Function Calling
- Tool Use Protocol
- MCP（Model Context Protocol）
- Computer Use
- Browser Use
- Code Execution（沙箱）

### Planning
- 任务分解
- DAG 规划
- 动态重规划
- 反思重试

### I/O 接口
- 流式输出
- 多模态输入（图像/音频/视频）
- 结构化输出
- 工具结果解析

## 架构模式

### Single Agent
- 简单 ReAct Loop
- Plan-and-Execute
- 工作流引擎（LangGraph）

### Multi-Agent
- 对等协作（CrewAI）
- 监督者模式（AutoGen GroupChat）
- 层级结构（Hierarchical）
- 群体智能（Swarm）

### 混合架构
- Agent + RAG
- Agent + 知识图谱
- Agent + 工作流
- Human-in-the-Loop

## 工具生态

### 框架
- LangChain / LangGraph
- LlamaIndex
- AutoGen
- CrewAI
- Semantic Kernel
- smolagents（HuggingFace）
- Pydantic AI

### 协议
- MCP（Anthropic）
- OpenAI Function Calling
- A2A（Agent-to-Agent）

### 部署
- LangServe
- FastAPI 包装
- Docker / K8s
- Serverless

## 评估 & 优化

### 评估基准
- AgentBench
- WebArena
- SWE-bench
- GAIA
- ToolBench
- HumanEval-X

### 评估方法
- LLM-as-Judge
- 轨迹回放
- 人工评估
- 端到端测试
- 单元测试（工具层）

### 优化策略
- Prompt Caching
- 批处理
- 模型路由（小模型+大模型）
- Token 压缩
- 并行化

## 安全 & 治理

### 风险控制
- 提示注入防御
- 工具调用白名单
- 沙箱隔离（E2B / Docker）
- 输出过滤
- 权限分级

### 可观测性
- LangSmith
- Langfuse
- Helicone
- Phoenix（Arize）
- 日志 + Trace

### 治理
- 行为审计
- 成本监控
- SLA 保障
- 失败回退
- 人工兜底
