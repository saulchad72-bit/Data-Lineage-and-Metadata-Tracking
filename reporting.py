from .metrics import count_by

def build_summary(records, status_field="status"):
    return {"record_count": len(records), "status_counts": count_by(records, status_field)}

def render_markdown(title, summary):
    lines = [f"# {title}", "", f"Records processed: {summary.get('record_count', 0)}", "", "## Status counts"]
    lines.extend(f"- {key}: {value}" for key, value in summary.get("status_counts", {}).items())
    return "\n".join(lines) + "\n"
