"""Target adapter for data-lineage-tracker; emits a stable target record shape."""
from datetime import datetime, timezone

def build_target_record(record, batch_id="local-demo"):
    return {"business_key": str(record.get("source_dataset", "")),
            "business_value": record.get("target_dataset"),
            "batch_id": batch_id,
            "processed_at": datetime.now(timezone.utc).isoformat()}
