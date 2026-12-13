# Troubleshooting

| Symptom | Likely cause | Action |
|---|---|---|
| Missing key error | Source record lacks its business key | Inspect the rejected row and upstream mapping |
| Duplicate output | Deduplication key or event ordering is wrong | Verify key and event-time semantics |
| Empty report | Input path or filter excludes all records | Check CLI arguments and sample data |
| Test import failure | Wrong working directory or Python version | Run tests from repository root on Python 3.10+ |
| Output mismatch | Input changed or transformation rule drifted | Compare source counts, target counts, and contract version |
