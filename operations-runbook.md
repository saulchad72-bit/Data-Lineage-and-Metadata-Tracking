# Operations runbook

## Local execution

Run `python cli.py` from the repository root. Inspect `output.json` and the console summary.

## Failure handling

1. Preserve the input file and the generated error output.
2. Identify whether the failure is a contract, parsing, transformation, or output issue.
3. Correct the source data or mapping; do not silently discard records.
4. Re-run the unit tests and the sample pipeline.
5. Record the batch identifier and reconciliation outcome.

For cloud deployment, configure secrets outside source control and add alert routing before enabling schedules.
