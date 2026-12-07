import asyncio, inspect, uuid
from dataclasses import dataclass
from typing import Any, Protocol
from .context import ContextBuilder
from .lifecycle import LifecycleState, TaskLifecycle
from .observability import EventLogger
from .tools import ToolRegistry
from .verification import NonEmptyOutputVerifier, Verifier
class Agent(Protocol):
    async def run(self,prompt:str,*,context:str,tools:ToolRegistry)->str: ...
class TaskStatus(str): SUCCEEDED="succeeded"; FAILED="failed"
@dataclass(slots=True)
class TaskResult:
    task_id:str; status:str; output:str|None; attempts:int; verification:dict[str,Any]; error:str|None=None
@dataclass(slots=True)
class HarnessConfig:
    max_attempts:int=2; context_max_chars:int=12000
    def __post_init__(self):
        if self.max_attempts<1: raise ValueError("max_attempts must be >= 1")
class Harness:
    def __init__(self,agent,*,tools=None,verifier:Verifier|None=None,config=None,events=None):
        self.agent=agent; self.tools=tools or ToolRegistry(); self.verifier=verifier or NonEmptyOutputVerifier(); self.config=config or HarnessConfig(); self.events=events or EventLogger(); self.context_builder=ContextBuilder(self.config.context_max_chars)
    async def run(self,prompt,*,memory=None):
        task_id=str(uuid.uuid4()); state=TaskLifecycle(); context=self.context_builder.build(prompt,memory); self.events.emit("task.created",task_id=task_id)
        output=error=None; checks={}
        for attempt in range(1,self.config.max_attempts+1):
            try:
                if state.state in (LifecycleState.CREATED,LifecycleState.VERIFYING): state.transition(LifecycleState.RUNNING)
                self.events.emit("agent.started",task_id=task_id,attempt=attempt)
                value=self.agent.run(prompt,context=context,tools=self.tools); output=await value if inspect.isawaitable(value) else value
                if not isinstance(output,str): raise TypeError("Agent.run must return str")
                state.transition(LifecycleState.VERIFYING); verdict=await self.verifier.verify(prompt,output); checks=verdict.to_dict()
                self.events.emit("task.verified",task_id=task_id,passed=verdict.passed,attempt=attempt)
                if verdict.passed:
                    state.transition(LifecycleState.SUCCEEDED); self.events.emit("task.succeeded",task_id=task_id)
                    return TaskResult(task_id,TaskStatus.SUCCEEDED,output,attempt,checks)
                error=verdict.summary or "Verification failed"
            except Exception as exc:
                error=f"{type(exc).__name__}: {exc}"; self.events.emit("agent.error",task_id=task_id,error=error,attempt=attempt)
            if attempt<self.config.max_attempts: await asyncio.sleep(min(.2*2**(attempt-1),2))
            else: state.transition(LifecycleState.FAILED)
        self.events.emit("task.failed",task_id=task_id,error=error)
        return TaskResult(task_id,TaskStatus.FAILED,output,self.config.max_attempts,checks,error)
