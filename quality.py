from .validation import missing_required, duplicate_values

def profile_quality(records, required_fields, unique_field=None):
    total = len(records)
    missing = sum(bool(missing_required(row, required_fields)) for row in records)
    duplicates = len(duplicate_values(records, unique_field)) if unique_field else 0
    valid = max(total - missing - duplicates, 0)
    return {"total": total, "missing_rows": missing, "duplicate_values": duplicates,
            "quality_pct": round(100 * valid / total, 2) if total else None}
