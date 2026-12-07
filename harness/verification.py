from dataclasses import asdict, dataclass
from typing import Protocol
@dataclass(slots=True)
class VerificationResult:
    passed:bool; summary:str=""; checks:dict|None=None
    def to_dict(self): return asdict(self)
class Verifier(Protocol):
    async def verify(self,task:str,output:str)->VerificationResult: ...
class NonEmptyOutputVerifier:
    async def verify(self,task,output):
        ok=bool(output and output.strip())
        return VerificationResult(ok,"Output is non-empty" if ok else "Empty output",{"non_empty":ok})
