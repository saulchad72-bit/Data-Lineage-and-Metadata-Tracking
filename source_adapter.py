"""Source adapter for data-lineage-tracker; keeps source-specific parsing separate from transforms."""
from .transforms import normalize_record

def parse_source_record(record):
    normalized = normalize_record(record)
    if "source_dataset" in normalized and normalized["source_dataset"] in (None, ""):
        raise ValueError("source key is required: source_dataset")
    return normalized
