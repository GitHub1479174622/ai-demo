# ai-demo

Python 3.12+ Agent Harness 基础工程，框架无关、无第三方运行依赖。

## 能力
- 统一执行入口与任务 ID；上下文长度预算
- 工具白名单、默认拒绝、调用超时
- 生命周期状态机、JSONL 事件日志
- 可插拔结果验证、有限重试
- unittest 与 GitHub Actions

## 运行
```bash
python -m unittest discover -s tests -v
python -m examples.echo_agent
```

实现 `Agent.run(prompt, *, context, tools)` 并传给 `Harness` 即可接入。详见 [架构文档](docs/HARNESS_ARCHITECTURE.md)。当前 EchoAgent 仅是演示，不含真实 LLM 集成。
