# Check of planted.md

Checked on 23 December 2026 (UTC) with the work-checker skill. The numbers come from the code report below (no AI in it, saved unedited). The leads in part 2 are Claude's reading: check each quote yourself before you act on it.

**What I checked:** `work/planted.md` (table 2) against `step-04-three-deliverables/work/claude/figures.csv`, keeping only rows with `days_overdue` of 7 or more that aren't disputed, as of 2 November 2026. Matched on invoice number and amount open.
**How the files reached the code:** run in your folder. The skill's self-test ran first, and every test passed.

## 1. What the code found

| Report | Exceptions |
| --- | --- |
| [`work/checker-test.md`](checker-test.md) | 4 |

- [ ] **"INV-4161 is only in the second file"**. The invoice is in `figures.csv` (line 3) but has no row in `planted.md`. Likely one of your planted mistakes, a deleted row.
- [ ] **"INV-4141: `Amount open` is '1414.96' in the first file and '1414.76' in the second"**. Likely the other planted mistake, a changed amount (`figures.csv`, line 2).
- [ ] **"The totals differ by -1,114.92"**. Likely a result of the two differences above, not a third mistake.
- [ ] **"The row counts differ: 11 against 12"**. Likely a result of the missing row, not a separate mistake.

## 2. Claude's review: leads to check yourself

- [ ] **Did it find exactly what you planted?** Only you know what you changed. Compare the first two exceptions with your own edits. None of the four appears in `checker-run-1.md`.

## 3. Not checked

This compare looks only at the list of invoices in table 2. It would not catch a change to a due date, a stage, an action or the text around the table.

## 4. Your decisions

- [ ] Whether the checker passed your test. Log it in `work/run-check.md`.
