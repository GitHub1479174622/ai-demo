# 执行计划：LlamaIndex 企业知识库 RAG MVP

- 状态：in-progress
- 负责人：Agent + 项目维护者
- 关联规格：[企业知识库问答系统](../../product-specs/enterprise-knowledge-assistant.md)
- 关联设计：[LlamaIndex RAG 核心架构](../../design-docs/llamaindex-rag-architecture.md)

## 1. 目标 / 非目标

### 目标

在现有 Harness 工程基础上，建立可运行、可测试的 Python + LlamaIndex RAG 垂直切片，逐步实现文档入库、双路检索、RRF、Rerank、可信问答和引用。

### 非目标

- 首轮不实现完整多租户管理后台或复杂权限管理 UI。
- 不构建自定义 Agent Runtime。
- 不提前引入多 Agent、知识图谱或多模态系统。
- 不在未确认模型和基础设施前硬编码云厂商或生产凭据。

## 2. 现状与事实

- 仓库要求 Python >= 3.12，目前没有业务代码和依赖。
- 已有 AGENTS.md、Harness 文档、仓库校验脚本和 CI workflow。
- 用户指定 LlamaIndex。
- 需求文档建议 PostgreSQL + pgvector 向量存储、OpenSearch/Elasticsearch BM25，但尚未确认环境是否可用。
- Embedding、Reranker、LLM、对象存储、任务队列、认证服务均未定。

## 3. 验收标准

- [ ] src/ 下形成清晰的应用包和依赖边界，核心逻辑可脱离真实模型/数据库进行单元测试。
- [ ] 可将至少一种真实格式文档解析为带来源定位的规范化 Document/Node。
- [ ] 可完成 Chunk、元数据继承、Embedding 与持久化索引写入。
- [ ] 可并行召回向量和 BM25 结果，并使用经测试的 RRF 融合。
- [ ] 可对候选执行 Rerank 和上下文预算控制。
- [ ] 可生成带真实 citation_id 的答案；无证据时拒答。
- [ ] 所有检索分支在进入 Reranker/LLM 前执行可信权限过滤；权限异常时 fail closed。
- [ ] 有离线黄金集评测入口和检索/生成/引用指标。
- [ ] 仓库校验、单元测试及新增集成测试通过。
- [ ] 文档、架构地图、依赖清单和技术债同步更新。

## 4. 阶段与任务

### Phase 0 — 需求和技术决策（当前）

- [x] 将用户上传的 RAG 设计转成产品规格。
- [x] 将 LlamaIndex 定为 RAG 核心框架方向。
- [ ] 确认首批样本文档和真实问答场景。
- [ ] 确认模型供应商/部署方式及 Embedding、Rerank、LLM。
- [ ] 确认 PostgreSQL/pgvector、OpenSearch、对象存储和任务队列是否已有可用环境。
- [ ] 锁定 LlamaIndex 与集成包版本，写 ADR 并通过最小兼容性验证。

### Phase 1 — 仓库应用骨架

- [ ] 建立 Python 包、配置管理、日志与 request_id。
- [ ] 定义 ParsedDocument、ParsedBlock、Chunk/Node 元数据契约。
- [ ] 定义 Parser、Embedding、VectorStore、KeywordRetriever、Reranker、LLM 的适配边界。
- [ ] 提供无外部依赖的 fake adapters 和单元测试。
- [ ] 配置开发/测试依赖分组和本地启动说明。

### Phase 2 — 离线知识摄取

- [ ] 实现 PDF/DOCX/XLSX 解析适配器及安全限制。
- [ ] 实现结构清洗、表格处理、结构感知切分和 Parent-Child 关系。
- [ ] 用 LlamaIndex IngestionPipeline 组织 Transformations。
- [ ] 实现批量 Embedding、内容哈希、幂等、失败重试和索引一致性检查。
- [ ] 实现文档版本状态和原子发布边界。

### Phase 3 — 在线检索问答

- [ ] 实现可信身份与授权范围接口（先使用可测试的本地策略适配器）。
- [ ] 并行向量/BM25 检索、统一过滤和 RRF。
- [ ] 接入 Reranker、上下文构建、Token 预算与冲突检测。
- [ ] 实现 grounded answer、拒答和 Citation Validator。
- [ ] 实现问答 API（流式输出是否首版支持待确认）。

### Phase 4 — 评测、安全与交付

- [ ] 建立黄金问题集和评测运行器。
- [ ] 覆盖租户隔离、ACL、恶意文档指令、伪造引用和模型失败用例。
- [ ] 记录召回、排序、回答、引用和性能指标。
- [ ] 完善 Docker/本地依赖编排与运行手册（部署目标确认后）。
- [ ] 完成 PR 自检与计划归档。

## 5. 风险与回滚

| 风险 | 控制措施 |
|---|---|
| 未确认模型/存储即引入过多依赖 | 先抽象接口，锁定版本前做兼容性 spike |
| 向量与 BM25 索引不一致 | 记录摄取状态、幂等写入、校验后发布 |
| 权限过滤遗漏导致知识泄露 | 默认拒绝、两路同过滤、Rerank/Prompt 前复核 |
| 解析器破坏表格/金额/日期 | 真实样本回归，保留原始文件和解析版本 |
| LlamaIndex API 变动 | 锁定依赖版本、集成测试、更新适配层 |
| 索引迁移影响线上检索 | 新索引独立构建完成后原子切换，保留旧版本回滚 |

回滚原则：不覆盖原始文件；新版本索引独立构建；发布指针切换失败时继续使用上一已发布版本。

## 6. 验证策略

- 单元测试：解析规范化、Chunk 边界、元数据继承、RRF、引用校验、权限过滤。
- 集成测试：LlamaIndex + 测试向量库/关键词索引；避免默认依赖在线模型。
- 安全测试：跨租户、跨知识空间、文档撤权、未发布文档、恶意 Prompt 注入和引用伪造。
- 质量评测：Recall@K、Precision@K、MRR/nDCG、Faithfulness、Answer Correctness、Citation Accuracy、Abstention Quality。
- 仓库检查：python scripts/validate_repo.py、python -m unittest discover -s tests -v。

## 7. 进度日志

### 2026-12-07

- 已将用户提供的 RAG 设计整理为产品规格。
- 已建立 LlamaIndex 架构决策草案。
- 当前只完成需求/架构初始化，尚未创建业务代码，也未声称任何业务测试通过。
- 等待产品方确认首批语料、模型供应商和基础设施后，进入依赖锁定与最小技术验证。
