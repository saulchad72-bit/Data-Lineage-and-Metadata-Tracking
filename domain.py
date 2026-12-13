"""Domain rules for data-lineage-tracker: dataset dependency analysis."""
PROJECT_PROFILE = {"name": "data-lineage-tracker", "domain": "dataset dependency analysis", "entity": "lineage edge"}

def calculate_domain_metric(records):
    """Return a transparent count and non-empty-record ratio for the domain input."""
    total = len(records)
    populated = sum(any(value not in (None, "") for value in row.values()) for row in records)
    return {"entity": PROJECT_PROFILE["entity"], "records": total,
            "populated_pct": round(100 * populated / total, 2) if total else None}
