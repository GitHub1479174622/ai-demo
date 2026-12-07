import unittest
from harness import Harness,HarnessConfig,TaskStatus,ToolRegistry,ToolSpec
from harness.lifecycle import LifecycleState,TaskLifecycle
from harness.observability import EventLogger
class FakeAgent:
    def __init__(self,items): self.items=iter(items)
    async def run(self,prompt,*,context,tools):
        item=next(self.items)
        if isinstance(item,Exception): raise item
        return item
class HarnessTests(unittest.IsolatedAsyncioTestCase):
    async def test_success(self):
        r=await Harness(FakeAgent(["ok"]),events=EventLogger(None)).run("task"); self.assertEqual(r.status,TaskStatus.SUCCEEDED)
    async def test_retry(self):
        r=await Harness(FakeAgent(["","fixed"]),config=HarnessConfig(2),events=EventLogger(None)).run("task"); self.assertEqual(r.attempts,2)
    async def test_failure(self):
        r=await Harness(FakeAgent([RuntimeError("boom")]),config=HarnessConfig(1),events=EventLogger(None)).run("task"); self.assertEqual(r.status,TaskStatus.FAILED)
    async def test_tool_allowlist(self):
        t=ToolRegistry(); t.register(ToolSpec("sum",lambda a,b:a+b)); self.assertEqual(await t.invoke("sum",{"a":2,"b":3}),5)
        with self.assertRaises(PermissionError): await t.invoke("shell",{})
    async def test_lifecycle(self):
        s=TaskLifecycle()
        with self.assertRaises(ValueError): s.transition(LifecycleState.SUCCEEDED)
if __name__=="__main__": unittest.main()
