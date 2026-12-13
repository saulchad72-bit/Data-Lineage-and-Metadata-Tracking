def missing_required(record, required_fields):
    return [field for field in required_fields if record.get(field) in (None, "")]

def duplicate_values(records, field):
    seen, duplicates = set(), set()
    for row in records:
        value = row.get(field)
        if value in seen: duplicates.add(value)
        seen.add(value)
    return sorted(duplicates, key=str)

def validate_required(record, required_fields):
    missing = missing_required(record, required_fields)
    return {"valid": not missing, "missing_fields": missing}
