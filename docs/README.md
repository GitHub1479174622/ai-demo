# 项目知识库

这里是 Agent 和开发者共同维护的版本化事实来源。新增文档时同步更新本索引；按任务需要逐步读取，不要把所有文档一次性塞进上下文。

## 当前产品入口

- [企业知识库问答产品规格](product-specs/enterprise-knowledge-assistant.md)：目标用户、RAG 范围、数据契约、安全和验收标准
- [LlamaIndex RAG 架构决策](design-docs/llamaindex-rag-architecture.md)：LlamaIndex 职责、检索链路、存储候选与安全不变量
- [LlamaIndex RAG MVP 执行计划](exec-plans/active/001-llamaindex-rag-mvp.md)：阶段拆分、验收、风险和进度

## 工程入口

- [工程原则](design-docs/core-beliefs.md)：Agent-first 工作方式和不可妥协原则
- [设计文档索引](design-docs/index.md)：架构决策与设计记录
- [产品规格索引](product-specs/index.md)：产品目标、范围和验收标准
- [执行计划流程](PLANS.md)：任务拆分、进度记录与完成归档
- [质量基线](QUALITY_SCORE.md)：当前质量状态和改进方向
- [安全要求](SECURITY.md)：信任边界与安全基线
- [可靠性要求](RELIABILITY.md)：故障处理、超时和可观测性
- [设计原则](DESIGN.md)：工程设计约束
- [产品判断原则](PRODUCT_SENSE.md)：需求与体验判断

## 目录

- `design-docs/`：长期有效的设计决策
- `exec-plans/active/`：进行中的复杂任务计划
- `exec-plans/completed/`：已完成计划和结果
- `product-specs/`：产品需求与验收标准
- `generated/`：由脚本生成、不可手工维护的文档
- `references/`：外部技术资料摘要及来源
