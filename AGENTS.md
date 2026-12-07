# Agent 工作入口

本文件是仓库地图，不是完整手册。详细规则以 `docs/` 中的版本化文档为准。

## 开始任务前
1. 阅读 [文档索引](docs/README.md) 和 [架构地图](ARCHITECTURE.md)。
2. 找到任务相关的产品规格、设计文档和约束；不要把聊天记录或猜测当作事实。
3. 检查当前分支、工作区、已有实现和测试，再决定改动范围。
4. 跨模块或高风险任务先创建执行计划，写明目标、非目标、验收标准、风险和验证命令。

## 实施规则
- 先理解现状，再做最小、可审查的改动；不要为了“架构完整”虚构业务模块或引入不必要依赖。
- 需求不明确时列出假设并请求澄清；不得伪造产品行为、接口、数据结构或测试结果。
- 优先复用仓库已有模式。新增依赖、公共 API、架构边界或安全敏感能力时，说明理由并更新文档。
- 在输入边界验证数据；错误应可诊断；日志不得泄露密钥、个人数据或敏感载荷。
- 文档、测试、脚本、CI 和产品代码同等属于交付物。行为变化时同步更新对应文档。
- 不得静默删除用户数据、绕过安全检查、伪造验证证据或声称运行过未运行的命令。

## 完成任务前
1. 运行相关测试和检查；初始化阶段至少运行 `python scripts/validate_repo.py` 与 `python -m unittest discover -s tests -v`。
2. 检查 diff、文档链接、失败路径和安全影响。
3. 在执行计划或 PR 描述中记录改动、验证命令及真实结果；未完成项进入技术债清单。
4. 若缺失工具、文档或约束导致 Agent 无法可靠完成任务，优先补齐仓库环境，而不是只靠更长提示词补救。

## 权威文档
- 工程原则：[Core beliefs](docs/design-docs/core-beliefs.md)
- 架构：[ARCHITECTURE.md](ARCHITECTURE.md)
- 计划流程：[docs/PLANS.md](docs/PLANS.md)
- 质量基线：[docs/QUALITY_SCORE.md](docs/QUALITY_SCORE.md)
- 安全：[docs/SECURITY.md](docs/SECURITY.md)
- 可靠性：[docs/RELIABILITY.md](docs/RELIABILITY.md)
