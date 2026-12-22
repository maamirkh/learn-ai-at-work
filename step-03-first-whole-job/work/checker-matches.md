# Checker report: total of step-03-first-whole-job/work/claude/payment-matches.csv

Made by `the work-checker skill (scripts/check.py)` on 2026-12-21 13:14. It is a fixed set of rules, with no AI in it: the same files always give the same report. Don't edit this file; run the checker again instead.

**Inputs:** `step-03-first-whole-job/work/claude/payment-matches.csv`; filters: none

## Exceptions to look into (0)

None found. The checker found nothing to look into; you still make the decisions it can't (the policy, the edges, the reader).

## Results

| Measure | Result |
| --- | --- |
| Rows in the file | 42 |
| Rows that pass the filters | 42 |
| Sum of `amount` | 31,367.91 |
| Sum of `amount_applied` | 25,784.54 |
| Distinct `payment_id` values | 42 |

**By `result`:**

| `result` | Rows | Sum of `amount` | Sum of `amount_applied` |
| --- | --- | --- | --- |
| matched | 34 | 25,784.54 | 25,784.54 |
| needs a person | 8 | 5,583.37 | 0.00 |

## Files read

Each file's size, line count and fingerprint, so you can confirm the checker read your copy:

- `step-03-first-whole-job/work/claude/payment-matches.csv`: 7,314 bytes, 43 lines, sha256 7a41da7d7e21

Seal (lets `stepcheck` confirm this report is unedited): 99d7a064d309f8ec
