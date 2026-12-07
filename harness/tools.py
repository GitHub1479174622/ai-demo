import asyncio, inspect
from dataclasses import dataclass
@dataclass(frozen=True,slots=True)
class ToolSpec:
    name:str; handler:object; description:str=""; allowed:bool=True; timeout_seconds:float=10.0
class ToolRegistry:
    def __init__(self): self._tools={}
    def register(self,spec):
        if not spec.name or spec.name in self._tools: raise ValueError(f"Duplicate/empty tool: {spec.name!r}")
        if spec.timeout_seconds<=0: raise ValueError("timeout_seconds must be positive")
        self._tools[spec.name]=spec
    def describe(self): return [{"name":t.name,"description":t.description} for t in self._tools.values() if t.allowed]
    async def invoke(self,name,arguments):
        spec=self._tools.get(name)
        if spec is None or not spec.allowed: raise PermissionError(f"Tool unavailable: {name}")
        if not isinstance(arguments,dict): raise TypeError("arguments must be a dict")
        async def call():
            if inspect.iscoroutinefunction(spec.handler): return await spec.handler(**arguments)
            return await asyncio.to_thread(spec.handler,**arguments)
        return await asyncio.wait_for(call(),timeout=spec.timeout_seconds)
