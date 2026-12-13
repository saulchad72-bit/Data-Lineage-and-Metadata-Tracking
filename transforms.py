from datetime import datetime

def normalize_record(record):
    return {str(k).strip().lower(): (v.strip() if isinstance(v, str) else v)
            for k, v in record.items()}

def deduplicate_by_key(records, key, timestamp=None):
    chosen = {}
    for row in records:
        value = row.get(key)
        if value is None: continue
        if value not in chosen or (timestamp and str(row.get(timestamp, "")) >= str(chosen[value].get(timestamp, ""))):
            chosen[value] = dict(row)
    return list(chosen.values())

def safe_float(value, default=None):
    try: return float(value)
    except (TypeError, ValueError): return default
