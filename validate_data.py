from pathlib import Path
from data_lineage_tracker.io import read_csv
from data_lineage_tracker.validation import validate_required

rows = read_csv(Path("data/records.csv"))
results = [validate_required(row, ["source_dataset"]) for row in rows]
print({"rows": len(rows), "valid": sum(item["valid"] for item in results)})
