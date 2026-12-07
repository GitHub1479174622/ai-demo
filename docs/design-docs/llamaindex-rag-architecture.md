# LlamaIndex RAG 核心架构决策

- 状态：proposed
- 日期：2026-12-07
- 关联产品规格：[企业知识库问答系统](../product-specs/enterprise-knowledge-assistant.md)

## 背景

项目目标是构建企业知识库问答系统。需求覆盖离线文档解析与索引、在线混合检索、Rerank、基于证据的生成、引用溯源、多租户和细粒度权限。用户明确指定以 LlamaIndex 作为 RAG 开发框架。

当前仓库只有 Python 项目元数据和 Harness 工程规范，没有应用代码、模型配置或已运行的数据基础设施。

## 决策

采用 LlamaIndex 作为 RAG 编排与知识数据结构框架，避免自建另一套 Agent/RAG Runtime。应用层保留业务强约束，不能把安全、权限、文档生命周期或引用校验仅实现为 Prompt。

### LlamaIndex 职责

- IngestionPipeline / Transformations：编排规范化 Document 到 Node 的转换、切分、元数据抽取与 Embedding。
- Node / relationships：承载 Chunk 内容、来源元数据和 Parent-Child 关系。
- VectorStoreIndex：访问持久化向量索引。
- Retriever 组合：封装向量召回、BM25 召回及混合检索。
- QueryFusionRetriever：在评估后用于候选融合；若采用需求文档指定的 RRF，应显式配置并验证 reciprocal-rank-fusion 语义，不把相对分数融合误称为 RRF。
- Node Postprocessors：承接 Rerank、相似度阈值和结果后处理。
- RetrieverQueryEngine / Response Synthesizer：组织检索结果和答案生成；引用由应用服务二次校验并映射。

### 应用层必须掌握的职责

- 身份认证和可信权限上下文。
- 租户/知识空间/文档 ACL 过滤条件的计算。
- 文档版本、发布状态、生效期和索引状态机。
- 双索引写入一致性、失败重试、幂等和原子化发布。
- Prompt 安全边界、拒答策略和知识冲突处理。
- 引用 ID 生成、校验和原文定位。
- request_id、trace、质量评测与审计。

## 检索与存储方向

需求文档建议 PostgreSQL + pgvector 作为 MVP 向量存储，OpenSearch/Elasticsearch 作为 BM25 全文检索。当前作为候选架构，不在缺少真实数据和运维约束时直接锁定生产部署。

预期逻辑链路：

~~~text
Ingest API / Worker
  -> Parser adapters
  -> canonical ParsedDocument
  -> LlamaIndex IngestionPipeline
  -> Nodes + metadata + relationships
  -> Embedding
  -> PGVector candidate store
  -> OpenSearch BM25 candidate index
  -> consistency check
  -> publish document version

Chat API
  -> trusted identity / permission scope
  -> query rewrite (optional in MVP)
  -> vector retriever  ||  BM25 retriever
  -> RRF fusion
  -> permission re-check
  -> LlamaIndex reranker postprocessor
  -> context builder / token budget
  -> LLM response synthesis
  -> citation validator
  -> answer + citations
~~~

LlamaIndex 官方文档提供 IngestionPipeline、自定义 Node transformations、VectorStoreIndex、PGVectorStore 混合搜索和 BM25 / QueryFusionRetriever 组合能力。具体集成包与 API 必须在实现时按锁定版本验证，不能把示例代码未经测试直接复制到生产代码。

## 安全不变量

1. 未经授权的 Node 不得进入 Reranker 或任何外部模型请求。
2. 向量和 BM25 两路必须使用同一可信权限范围。
3. RRF 只融合已经过滤权限的候选，融合结果保留 tenant/document/version/chunk 标识。
4. Prompt 构建前再次确认文档仍发布、有效且当前用户仍有权限。
5. Citation 只能引用当前请求已授权的检索结果；预览/下载重新鉴权。
6. 权限服务不可用时失败关闭，不得降级为无过滤检索。

## 未决问题

- PGVector 与 OpenSearch 的实际版本、部署方式、索引映射和中文分词配置。
- 是否采用 PostgreSQL 全文检索作为 BM25 替代/基线，以降低 MVP 依赖数量。
- LlamaIndex 具体集成包、版本、RRF 实现和异步执行模型。
- Parser 组合（Docling、PyMuPDF、python-docx、openpyxl、OCR）及文件安全扫描。
- Embedding、Reranker、LLM 供应商与本地/云部署。
- 对象存储、任务队列、元数据库和权限服务边界。

## 验证方式

- 对同一黄金问题集分别评估向量、BM25、融合、Rerank 后的 Recall@K、MRR/nDCG。
- 用两个租户和多种 ACL 组合验证两路检索、Rerank、Prompt 和引用全链路无越权。
- 验证同一文档新版本发布是原子切换，失败任务不暴露半成品。
- 对真实 PDF、Word、Excel 样本检查解析结构、表格和页码定位。
- 锁定依赖版本后运行集成测试，记录 LlamaIndex API 与后端索引的兼容性。

## 参考资料

- LlamaIndex VectorStoreIndex: https://developers.llamaindex.ai/python/framework/module_guides/indexing/vector_store_index/
- LlamaIndex PGVector integration: https://developers.llamaindex.ai/python/framework/integrations/vector_stores/postgres/
- LlamaIndex BM25 Retriever: https://developers.llamaindex.ai/python/framework/integrations/retrievers/bm25_retriever/
- LlamaIndex Reciprocal Rerank Fusion: https://developers.llamaindex.ai/python/framework/integrations/retrievers/reciprocal_rerank_fusion/
