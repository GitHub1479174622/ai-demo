from enum import Enum
class LifecycleState(str, Enum):
    CREATED="created"; RUNNING="running"; VERIFYING="verifying"; SUCCEEDED="succeeded"; FAILED="failed"
_ALLOWED={LifecycleState.CREATED:{LifecycleState.RUNNING,LifecycleState.FAILED},LifecycleState.RUNNING:{LifecycleState.VERIFYING,LifecycleState.FAILED},LifecycleState.VERIFYING:{LifecycleState.RUNNING,LifecycleState.SUCCEEDED,LifecycleState.FAILED},LifecycleState.SUCCEEDED:set(),LifecycleState.FAILED:set()}
class TaskLifecycle:
    def __init__(self): self.state=LifecycleState.CREATED
    def transition(self,target):
        if target not in _ALLOWED[self.state]: raise ValueError(f"Invalid transition: {self.state} -> {target}")
        self.state=target
