def map_record(record, field_mapping):
    """Map source field names to target names without mutating the source."""
    return {target: record.get(source) for source, target in field_mapping.items()}

def coerce_types(record, type_mapping):
    output = dict(record)
    for field, kind in type_mapping.items():
        if field not in output: continue
        if kind == "float": output[field] = float(output[field])
        elif kind == "int": output[field] = int(output[field])
        elif kind == "str": output[field] = str(output[field])
    return output
