# Checker report: step-05-behind-the-screen/work/planted.md against step-04-three-deliverables/work/claude/figures.csv

Made by `the work-checker skill (scripts/check.py)` on 2026-12-23 20:07. It is a fixed set of rules, with no AI in it: the same files always give the same report. Don't edit this file; run the checker again instead.

**Inputs:** first: `step-05-behind-the-screen/work/planted.md`; second: `step-04-three-deliverables/work/claude/figures.csv` where days_overdue>=7, age_band!=disputed; matched on `Invoice` = `invoice_no`

## Exceptions to look into (4)

- [ ] The totals differ by -1,114.92
- [ ] The row counts differ: 11 against 12
- [ ] INV-4161 is only in the second file
- [ ] INV-4141: `Amount open` is '1414.96' in the first file and '1414.76' in the second

## Results

| | First | Second |
| --- | --- | --- |
| Rows | 11 | 12 |
| Total of `Amount open` / `amount_open` | 13,680.99 | 14,795.91 |
| Keys in both | 11 | |

## Files read

Each file's size, line count and fingerprint, so you can confirm the checker read your copy:

- `step-05-behind-the-screen/work/planted.md`: 3,473 bytes, 54 lines, sha256 ad89608f970d
- `step-04-three-deliverables/work/claude/figures.csv`: 3,192 bytes, 41 lines, sha256 456fdadb603d

Seal (lets `stepcheck` confirm this report is unedited): d129f40bc704438b
