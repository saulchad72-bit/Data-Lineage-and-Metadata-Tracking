"""Small monitoring rules suitable for unit tests and local demos."""
def classify_status(failed, duration_seconds, sla_seconds):
    if failed: return "failed"
    if duration_seconds > sla_seconds: return "sla_breach"
    return "success"

def health_payload(name, status, records_processed=0):
    return {"component": name, "status": status, "records_processed": int(records_processed)}
