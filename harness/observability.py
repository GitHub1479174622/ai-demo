import json, logging
from datetime import datetime, timezone
from pathlib import Path
class EventLogger:
    def __init__(self,path=".harness/events.jsonl"):
        self.path=Path(path) if path else None; self.logger=logging.getLogger("harness")
    def emit(self,event,**fields):
        record={"timestamp":datetime.now(timezone.utc).isoformat(),"event":event,**fields}
        self.logger.info("%s",json.dumps(record,ensure_ascii=False,default=str))
        if self.path:
            self.path.parent.mkdir(parents=True,exist_ok=True)
            with self.path.open("a",encoding="utf-8") as f: f.write(json.dumps(record,ensure_ascii=False,default=str)+"\n")
