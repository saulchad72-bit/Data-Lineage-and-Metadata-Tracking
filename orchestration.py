from dataclasses import dataclass, field
from datetime import datetime, timezone

@dataclass
class StageTracker:
    stages: dict = field(default_factory=dict)
    def start(self, name):
        if self.stages.get(name, {}).get("state") == "running": raise ValueError("stage already running")
        self.stages[name] = {"state": "running", "started_at": datetime.now(timezone.utc).isoformat()}
    def finish(self, name, state="success"):
        if name not in self.stages or self.stages[name]["state"] != "running": raise ValueError("stage is not running")
        if state not in {"success", "failed"}: raise ValueError("invalid terminal state")
        self.stages[name].update(state=state, finished_at=datetime.now(timezone.utc).isoformat())
