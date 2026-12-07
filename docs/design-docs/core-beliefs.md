# Core beliefs：Agent-first 工程原则

这些原则定义工程环境应如何支持 Agent。它们约束结果与边界，不规定每一行代码的写法。

1. **Humans steer; agents execute.** 人定义目标、优先级、验收和风险边界；Agent 负责调查、计划、实现、测试、文档和迭代。
2. **Repository is the system of record.** 重要知识、决策、规格、计划和验证证据必须进入版本库，不能只存在于聊天或个人记忆。
3. **Legibility over prompt length.** 给 Agent 清晰地图和按需深入的文档，而不是无限膨胀的总提示词。
4. **Make state observable.** Agent 必须能通过标准命令、日志、测试和可重复环境理解系统状态。
5. **Make correctness executable.** 把关键架构约束、质量标准和安全边界转成自动检查；文档不能替代验证。
6. **Prefer invariants over micromanagement.** 明确模块边界、数据契约、依赖方向和安全规则；在边界内允许实现自主选择。
7. **Plans are artifacts.** 复杂任务的计划、决策、进度、阻塞和验收证据应随代码版本化。
8. **Feedback closes the loop.** 每次失败都判断缺的是上下文、工具、测试、环境还是约束，并修复系统性缺口。
9. **Continuously remove entropy.** 技术债、过时文档、重复实现和不一致模式应持续登记、量化和小步清理。
10. **Never fake confidence.** 不得编造运行结果、观测数据、外部 API 形状或完成状态；不确定性必须显式表达。

## 如何应用
- 任务开始：先查仓库事实、规格和已有决策。
- 任务执行：先建立可验证的最小闭环，再逐步扩展能力。
- 任务结束：提交测试证据、更新文档，并把新发现沉淀为规则或工具。
- 反复出现的人工 Review 意见：优先转成可执行 Lint、测试或明确文档。
