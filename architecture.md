# Architecture

This repository demonstrates dataset dependency analysis. The local execution path is intentionally separated into source parsing, validation, transformation, reconciliation, and reporting layers.

## Flow

1. Read synthetic records from `data/`.
2. Validate keys, required fields, and basic data contracts.
3. Apply project-specific logic in `pipeline.py` and `data_lineage_tracker/domain.py`.
4. Produce a deterministic JSON report.
5. Run tests before accepting a change.

Cloud services named in the repository's technology description are integration targets, not assumed to be provisioned by this local demo.
