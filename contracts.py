from .exceptions import DataContractError

def validate_contract(record, schema):
    errors = []
    for field in schema.get("required", []):
        if record.get(field) in (None, ""): errors.append(f"missing:{field}")
    for field, allowed in schema.get("enum", {}).items():
        if record.get(field) not in allowed: errors.append(f"invalid_enum:{field}")
    if errors: raise DataContractError(";".join(errors))
    return True
