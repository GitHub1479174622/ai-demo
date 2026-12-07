# 架构地图

## 当前状态

这是一个 Python >= 3.12 项目，已完成 Harness Engineering 仓库规范初始化，并明确产品方向为基于 LlamaIndex 的企业知识库 RAG 问答系统。当前分支已包含产品规格、架构决策草案和 MVP 执行计划；尚无业务应用代码、模型供应商配置或已运行的数据基础设施。

## 目标系统边界

- **RAG 核心**：使用 LlamaIndex 组织文档摄取、Document/Node、Index、Retriever、Query Engine 和响应合成。
- **知识入库**：解析器适配器 -> 规范化文档结构 -> Chunk/Node -> Embedding -> 向量索引与关键词索引 -> 一致性检查 -> 文档版本发布。
- **在线问答**：可信身份与权限范围 -> 向量/BM25 并行召回 -> RRF -> 权限复核 -> Rerank -> 上下文构建 -> LLM 生成 -> 引用校验。
- **应用层责任**：认证授权、租户隔离、文档版本/发布状态、索引生命周期、幂等与重试、拒答、引用真实性、审计和质量评测不能仅依赖 LlamaIndex 默认行为或 Prompt。
- **存储候选**：产品需求建议 PostgreSQL + pgvector 和 OpenSearch/Elasticsearch；尚未确认部署环境，不能视为已选定生产架构。

## 不可妥协的安全边界

1. 向量与 BM25 检索使用同一可信权限范围。
2. 未授权知识不得进入 Reranker、外部模型或 LLM 上下文。
3. 权限服务异常时失败关闭，不得无过滤放行。
4. 引用只能来自本次已授权检索结果；文档预览/下载重新鉴权。
5. 文档新版本先独立构建索引，校验后再原子切换。

## 目标代码组织（随实现调整）

- `src/`：应用入口、领域用例与适配器。
- `tests/`：单元、集成、安全和评测测试。
- `scripts/`：仓库检查、数据集评测和维护工具。
- `docs/`：产品规格、架构决策、执行计划和运行手册。

不得为了贴合目标目录图而提前创建空模块；代码地图必须反映真实实现。

## 权威设计资料

- [企业知识库问答产品规格](docs/product-specs/enterprise-knowledge-assistant.md)
- [LlamaIndex RAG 架构决策](docs/design-docs/llamaindex-rag-architecture.md)
- [当前 MVP 执行计划](docs/exec-plans/active/001-llamaindex-rag-mvp.md)
- [核心工程原则](docs/design-docs/core-beliefs.md)
- [安全要求](docs/SECURITY.md)
