# Data contract

## Entity

The primary entity is a synthetic lineage edge. Its key field is `source_dataset` and the project-specific value field is `target_dataset`.

## Contract expectations

- Keys must be present and stable within a batch.
- Timestamps, when supplied, must use an unambiguous ISO-8601 representation.
- Numeric values must be parseable before aggregation.
- Unknown fields should be retained or explicitly rejected according to the consuming interface.
- Sample data contains no real customer, patient, or production information.
