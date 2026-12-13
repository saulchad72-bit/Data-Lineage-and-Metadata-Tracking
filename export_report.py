import json
from pathlib import Path
source = Path("output.json")
if not source.exists():
    raise SystemExit("Run python cli.py first; output.json was not found.")
payload = json.loads(source.read_text(encoding="utf-8"))
Path("reports").mkdir(exist_ok=True)
Path("reports/latest-report.json").write_text(json.dumps(payload, indent=2), encoding="utf-8")
print("Exported reports/latest-report.json")
