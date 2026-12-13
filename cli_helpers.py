from pathlib import Path

def resolve_path(value, base=None):
    path = Path(value).expanduser()
    if not path.is_absolute() and base is not None: path = Path(base) / path
    return path.resolve()

def ensure_parent(path):
    target = Path(path); target.parent.mkdir(parents=True, exist_ok=True); return target
