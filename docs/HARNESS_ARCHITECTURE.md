# Harness 架构说明

Harness 将 Agent 从单次模型调用升级为可控、可观测、可验证、可恢复的执行闭环。

## 工程维度
1. **Execution**：统一任务入口、task_id、执行边界。
2. **Tooling**：显式注册工具、超时、默认拒绝未授权工具。
3. **Context**：集中构建上下文和字符预算（后续可替换 token 计量）。
4. **Lifecycle**：CREATED → RUNNING → VERIFYING → SUCCEEDED/FAILED。
5. **Observability**：JSONL 结构化事件。
6. **Verification**：独立验证器判断任务是否真正完成。
7. **Governance / Recovery**：工具白名单与有限重试。

## 接入
实现 `async run(prompt, *, context, tools) -> str`，通过 `tools.invoke(name, arguments)` 调用获准工具，然后 `await Harness(MyAgent()).run("任务")`。

## 生产化注意
- 当前上下文预算按字符，不是 token。
- 同步工具超时不能强制终止线程；高风险操作放入独立进程/容器沙箱。
- 应补充 JSON Schema 参数校验、路径/网络隔离、人工审批、敏感日志脱敏、持久化检查点和幂等策略。
- NonEmptyOutputVerifier 仅是演示；真实任务要使用测试、静态检查、业务断言或人工验收。
- 任务级重试可能重复副作用，工具应设计幂等键或补偿逻辑。

## 后续
接入真实模型 Agent、最小权限工具集、任务专属验收器、Trace 与成本/Token 指标。
