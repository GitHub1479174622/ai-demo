# 企业知识库问答系统

基于 **LlamaIndex** 构建企业级 RAG（检索增强生成）知识问答系统。目标是将企业文档转化为可检索、可引用、可审计的知识，让用户在权限范围内获得有依据的答案。

## 项目状态

当前阶段：Harness Engineering 工程环境 + 产品规格 / 架构决策初始化。仓库尚未包含可运行的 RAG 业务代码；模型供应商、数据库部署、Embedding/Reranker/LLM 选型仍待确认。

## RAG 目标链路

- **离线入库**：文档安全检查 -> 解析与结构化 -> Chunk / 元数据 -> Embedding -> 向量与关键词索引 -> 一致性校验 -> 发布。
- **在线问答**：认证与权限 -> 向量/BM25 并行召回 -> RRF -> 权限复核 -> Rerank -> 上下文构建 -> LLM -> 引用校验。
- **质量与安全**：知识不足拒答、真实引用、租户隔离、审计追踪、黄金问题集评测。

LlamaIndex 负责 RAG 核心编排；权限、文档生命周期、索引一致性和引用真实性由应用层强制保障。

## 项目文档

- [产品规格](docs/product-specs/enterprise-knowledge-assistant.md)
- [LlamaIndex 架构决策](docs/design-docs/llamaindex-rag-architecture.md)
- [MVP 执行计划](docs/exec-plans/active/001-llamaindex-rag-mvp.md)
- [架构地图](ARCHITECTURE.md)
- [Agent 工作入口](AGENTS.md)
- [文档索引](docs/README.md)

## 开发约束

- Python >= 3.12
- 遵循仓库级 Harness 规范，任务计划、设计决策、测试和验证证据均版本化。
- 未锁定模型和存储选型前，不提交生产凭据或强绑定某个云服务。
