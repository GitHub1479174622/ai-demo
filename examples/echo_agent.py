import asyncio
from harness import Harness
class EchoAgent:
    async def run(self,prompt,*,context,tools): return f"已收到任务：{prompt}"
async def main(): print(await Harness(EchoAgent()).run("解释 Harness 的作用"))
if __name__=="__main__": asyncio.run(main())
