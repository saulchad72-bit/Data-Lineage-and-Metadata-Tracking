from collections import Counter

def safe_ratio(numerator, denominator, scale=1.0):
    return round((numerator / denominator) * scale, 4) if denominator else None

def count_by(records, field):
    return dict(sorted(Counter(row.get(field, "UNKNOWN") for row in records).items()))

def mean(values):
    values = list(values)
    return sum(values) / len(values) if values else None
