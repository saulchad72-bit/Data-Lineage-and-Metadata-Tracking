"""Source/target count and key reconciliation helpers."""
def compare_key_sets(source_keys, target_keys):
    source, target = set(source_keys), set(target_keys)
    return {"source_count": len(source), "target_count": len(target),
            "missing_in_target": sorted(source - target, key=str),
            "unexpected_in_target": sorted(target - source, key=str),
            "reconciled": source == target}
