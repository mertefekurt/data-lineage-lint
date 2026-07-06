# Data Lineage Lint

| | |
| --- | --- |
| Focus | data quality |
| Command | `data-lineage-lint` |
| Inputs | text, JSON, JSONL, or CSV |
| Output | Markdown or JSON |

![Data Lineage Lint cover](assets/readme-cover.svg)

Check lightweight data lineage manifests for ownership and freshness gaps. This repo keeps the work close to the terminal: clear input, predictable output, and no service to babysit.

## Policy surface

| Rule | Level | Why it matters |
| --- | --- | --- |
| `unknown-upstream` | high | dataset upstream is unknown |
| `missing-freshness` | medium | freshness expectation is missing |
| `pii-without-owner` | low | PII dataset may lack ownership |

## Local run

```bash
git clone https://github.com/mertefekurt/data-lineage-lint.git
cd data-lineage-lint
python -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
data-lineage-lint examples/sample.txt
data-lineage-lint examples/sample.txt --json
```

## Why the sample fails

`` is intentionally shaped to hit the rules above, so it is useful as a quick smoke test after edits.
