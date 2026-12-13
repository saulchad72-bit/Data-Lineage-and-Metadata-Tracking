# data-lineage-tracker

Dataset dependency analysis portfolio implementation aligned with a Senior Data Engineer skill set.

## What is included

- A runnable Python pipeline and modular package (`data_lineage_tracker/`).
- Synthetic CSV/JSON sample assets, data contracts, and SQL transformation templates.
- Unit tests, local smoke-test scripts, and GitHub Actions CI.
- Architecture, operational, security, testing, and deployment documentation.
- Docker and Terraform scaffolding. Terraform uses `terraform_data` only and does not provision billable cloud resources.

## Quick start

Requires Python 3.10+; the local core uses the Python standard library.

```bash
python cli.py
python -m unittest discover -s tests -v
```

The pipeline writes `output.json`. To provide another input file:

```bash
python cli.py --input data/records.csv --output output.json
```

## Project structure

- `pipeline.py`, `cli.py` — runnable pipeline and command-line interface
- `data_lineage_tracker/` — configuration, validation, transformations, metrics, lineage, reconciliation, and domain modules
- `data/` — synthetic datasets; no production or personal data
- `sql/` — staging, curation, quality, reconciliation, and performance SQL templates
- `tests/` — pipeline and modular unit tests
- `docs/` — architecture and operating guidance
- `infra/` — safe Terraform planning scaffold
- `examples/` — notebook walkthrough

## Scope and accuracy

This is an independent portfolio prototype, not an employer production system. Cloud platforms mentioned in the architecture are integration targets unless explicit live connector code is included. Do not claim HIPAA certification, production deployment, SLAs, or performance improvements without independently implementing and measuring them. Healthcare sample data is synthetic.

## License

MIT
