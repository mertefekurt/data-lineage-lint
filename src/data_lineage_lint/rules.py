from __future__ import annotations

from data_lineage_lint.models import Rule

PROJECT_NAME = 'data-lineage-lint'
DESCRIPTION = 'Check lightweight data lineage manifests for ownership and freshness gaps.'
TEXT_FIELDS = ("text", "content", "description", "summary", "body", "notes", "message")
SUBJECT_FIELDS = ("id", "name", "service", "dataset", "route", "metric", "field", "path")
HIGH_SAMPLE = (
                  'dataset customer_features upstream: unknown owner: none freshness: missi'
                  'ng pii: yes'
              )
MEDIUM_SAMPLE = '\\b(freshness\\s*[:=]\\s*(missing|none|null)|freshness missing)\\b'
CLEAN_SAMPLE = 'dataset daily_orders upstream orders_raw owner data-platform freshness 24h'

RULES = (
    Rule(
        code='unknown-upstream',
        severity='high',
        pattern='\\bupstream\\s*[:=]\\s*(unknown|none|null)\\b',
        message='dataset upstream is unknown',
        recommendation='Document upstream source and dependency owner.',
    ),
    Rule(
        code='missing-freshness',
        severity='medium',
        pattern='\\b(freshness\\s*[:=]\\s*(missing|none|null)|freshness missing)\\b',
        message='freshness expectation is missing',
        recommendation='Declare expected update interval and alert threshold.',
    ),
    Rule(
        code='pii-without-owner',
        severity='low',
        pattern='\\bpii\\s*[:=]\\s*(yes|true)\\b(?!.*owner\\s*[:=]\\s*[a-z])',
        message='PII dataset may lack ownership',
        recommendation='Verify data owner and access review path.',
    ),
)
