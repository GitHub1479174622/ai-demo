# 质量基线

## 当前基线
状态：**Not assessed**。仓库目前只有初始化脚手架，没有 Agent 产品实现；因此不报告虚假的覆盖率、可靠性或业务质量分数。

| 维度 | 当前状态 | 证据 / 下一步 |
|---|---|---|
| 仓库知识地图 | initialized | AGENTS.md、docs 索引和架构地图 |
| 文档结构校验 | initialized | `python scripts/validate_repo.py` |
| 自动化 CI | configured, pending run | GitHub Actions 首次运行结果 |
| 单元测试 | scaffold only | 当前测试仅验证仓库契约 |
| 业务正确性 | not assessed | 等待产品规格和 Agent 功能 |
| 安全性 | baseline documented | 等待真实工具/数据流威胁建模 |
| 运行可靠性 | not assessed | 等待运行时、SLO 和观测数据 |

## 评分规则
只有存在可重复测量方法和可追溯证据时才给分。每次评分需记录日期、范围、命令/数据来源、结果和已知盲区。不得把文档存在等同于功能已实现。
