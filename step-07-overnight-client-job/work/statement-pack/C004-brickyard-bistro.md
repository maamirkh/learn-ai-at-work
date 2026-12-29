# Brickyard Bistro (C004)

## 1. Statement

- **Customer:** Brickyard Bistro
- **Customer ID:** C004
- **As of:** Monday 2 November 2026

| Invoice | Invoice date | Due date | Amount open | Days overdue | Status |
| --- | --- | --- | ---: | ---: | --- |
| INV-4199 | 2026-08-31 | 2026-09-30 | 1084.06 | 33 | in dispute |
| INV-4283 | 2026-10-28 | 2026-11-27 | 796.19 | -25 | not yet due |

A negative number of days means the invoice is not due yet.

| Summary | Amount |
| --- | ---: |
| Overdue, not in dispute | 0.00 |
| In dispute | 1084.06 |
| Not yet due | 796.19 |
| **Balance** | **1880.25** |

Payments and credits aren't listed separately, because the source files don't show them.

## 2. Draft

**No draft: statement only.** The only invoice past its due date, INV-4199, is in dispute, so it is not chased (section 6.2):

> Reminders stop for a disputed invoice until the dispute is settled. Other invoices on the same account are still chased.

## 3. Fact-check list (internal, not part of the letter)

Row numbers count the header as row 1, as a spreadsheet does.

| # | Figure or claim | Source | Confirmed by me |
| ---: | --- | --- | --- |
| 1 | Customer name Brickyard Bistro, ID C004 | `customers.csv` row 5, `name` and `customer_id` | Muhammad Amir |
| 2 | The figures are as of 2 November 2026 | the brief, title and Outcome; `figures.csv` has no date column of its own | |
| 3 | INV-4199 invoice date 2026-08-31 | `figures.csv` row 6, `invoice_date` | |
| 4 | INV-4199 due date 2026-09-30 | `figures.csv` row 6, `due_date` | |
| 5 | INV-4199 amount open 1084.06 | `figures.csv` row 6, `amount_open` | |
| 6 | INV-4199 days overdue 33 | `figures.csv` row 6, `days_overdue` | |
| 7 | INV-4199 status in dispute | `figures.csv` row 6, `age_band` is `disputed` | |
| 8 | INV-4283 invoice date 2026-10-28 | `figures.csv` row 38, `invoice_date` | |
| 9 | INV-4283 due date 2026-11-27 | `figures.csv` row 38, `due_date` | |
| 10 | INV-4283 amount open 796.19 | `figures.csv` row 38, `amount_open` | |
| 11 | INV-4283 days overdue -25 | `figures.csv` row 38, `days_overdue` | |
| 12 | INV-4283 status not yet due | `figures.csv` row 38, `days_overdue` is below 1 | |
| 13 | Overdue, not in dispute 0.00 | no rows of this kind in `figures.csv` for this customer | |
| 14 | In dispute 1084.06 | `figures.csv` row 6, `amount_open` | |
| 15 | Not yet due 796.19 | `figures.csv` row 38, `amount_open` | |
| 16 | Balance 1880.25 | sum of `amount_open`, `figures.csv` rows 6, 38 (the three totals above added together) | |
| 17 | A disputed invoice is not chased | policy section 6.2: "Reminders stop for a disputed invoice until the dispute is settled. Other invoices on the same account are still chased." | |

**Statements that no source supports:**

- What the dispute is about, when it was raised and whether it has been logged: the three files don't say.
