# Testing strategy

The suite uses Python's standard `unittest` framework. It covers configuration validation, file I/O, required fields, duplicate detection, transformation behavior, contracts, quality metrics, lineage traversal, reconciliation, and monitoring status.

Run `python -m unittest discover -s tests -v`. Add tests for malformed records, empty batches, duplicate events, late-arriving events, and failure recovery before connecting a live source.
