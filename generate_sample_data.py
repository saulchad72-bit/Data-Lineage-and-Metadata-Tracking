import csv
from pathlib import Path

path = Path("data/generated-records.csv")
path.parent.mkdir(exist_ok=True)
with path.open("w", newline="", encoding="utf-8") as handle:
    writer = csv.DictWriter(handle, fieldnames=["source_dataset", "target_dataset", "batch_id"])
    writer.writeheader()
    for index in range(1, 101):
        writer.writerow({"source_dataset": f"GEN{index:04d}", "target_dataset": f"sample-{index}", "batch_id": "generated-001"})
print(f"Wrote {path}")
