#!/usr/bin/env bash
set -euo pipefail
python cli.py --input "${1:-data/sample.csv}" --output "${2:-output.json}"
