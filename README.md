# Data Lineage Lint

Check lightweight data lineage manifests for ownership and freshness gaps.

![Data Lineage Lint cover](assets/readme-cover.svg)

## Signal route

![Workflow diagram](assets/readme-diagram.svg)

## Use it when

- Targets data quality instead of broad linting.
- Accepts plain text and returns terminal findings, optional json.
- Keeps each rule visible so the project can be tuned without hunting through prose.

## Rule ledger

- `unknown-upstream` - dataset upstream is unknown (high); Document upstream source and dependency owner..
- `missing-freshness` - freshness expectation is missing (medium); Declare expected update interval and alert threshold..
- `pii-without-owner` - PII dataset may lack ownership (low); Verify data owner and access review path..

## Command path

```bash
git clone https://github.com/mertefekurt/data-lineage-lint.git
cd data-lineage-lint
python -m pip install -e ".[dev]"
data-lineage-lint examples/sample.txt
```
