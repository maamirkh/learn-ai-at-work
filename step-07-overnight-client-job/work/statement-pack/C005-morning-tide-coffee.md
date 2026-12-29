# Morning Tide Coffee (C005)

## 1. Statement

- **Customer:** Morning Tide Coffee
- **Customer ID:** C005
- **As of:** Monday 2 November 2026

| Invoice | Invoice date | Due date | Amount open | Days overdue | Status |
| --- | --- | --- | ---: | ---: | --- |
| INV-4237 | 2026-09-28 | 2026-10-28 | 202.72 | 5 | overdue |
| INV-4269 | 2026-10-19 | 2026-11-18 | 429.66 | -16 | not yet due |
| INV-4274 | 2026-10-22 | 2026-11-21 | 537.74 | -19 | not yet due |
| INV-4286 | 2026-10-30 | 2026-11-29 | 369.77 | -27 | not yet due |

A negative number of days means the invoice is not due yet.

| Summary | Amount |
| --- | ---: |
| Overdue, not in dispute | 202.72 |
| In dispute | 0.00 |
| Not yet due | 1337.17 |
| **Balance** | **1539.89** |

Payments and credits aren't listed separately, because the source files don't show them.

## 2. Draft

**No draft: statement only.** INV-4237 is 5 days overdue, and the first stage in section 5.1 starts at 7 days:

> | 7 | Friendly reminder email | Credit Controller |

## 3. Fact-check list (internal, not part of the letter)

Row numbers count the header as row 1, as a spreadsheet does.

| # | Figure or claim | Source | Confirmed by me |
| ---: | --- | --- | --- |
| 1 | Customer name Morning Tide Coffee, ID C005 | `customers.csv` row 6, `name` and `customer_id` | Muhammad Amir |
| 2 | The figures are as of 2 November 2026 | the brief, title and Outcome; `figures.csv` has no date column of its own | |
| 3 | INV-4237 invoice date 2026-09-28 | `figures.csv` row 15, `invoice_date` | |
| 4 | INV-4237 due date 2026-10-28 | `figures.csv` row 15, `due_date` | |
| 5 | INV-4237 amount open 202.72 | `figures.csv` row 15, `amount_open` | |
| 6 | INV-4237 days overdue 5 | `figures.csv` row 15, `days_overdue` | |
| 7 | INV-4237 status overdue | `figures.csv` row 15, `days_overdue` is 1 or more | |
| 8 | INV-4269 invoice date 2026-10-19 | `figures.csv` row 24, `invoice_date` | |
| 9 | INV-4269 due date 2026-11-18 | `figures.csv` row 24, `due_date` | |
| 10 | INV-4269 amount open 429.66 | `figures.csv` row 24, `amount_open` | |
| 11 | INV-4269 days overdue -16 | `figures.csv` row 24, `days_overdue` | |
| 12 | INV-4269 status not yet due | `figures.csv` row 24, `days_overdue` is below 1 | |
| 13 | INV-4274 invoice date 2026-10-22 | `figures.csv` row 29, `invoice_date` | |
| 14 | INV-4274 due date 2026-11-21 | `figures.csv` row 29, `due_date` | |
| 15 | INV-4274 amount open 537.74 | `figures.csv` row 29, `amount_open` | |
| 16 | INV-4274 days overdue -19 | `figures.csv` row 29, `days_overdue` | |
| 17 | INV-4274 status not yet due | `figures.csv` row 29, `days_overdue` is below 1 | |
| 18 | INV-4286 invoice date 2026-10-30 | `figures.csv` row 41, `invoice_date` | |
| 19 | INV-4286 due date 2026-11-29 | `figures.csv` row 41, `due_date` | |
| 20 | INV-4286 amount open 369.77 | `figures.csv` row 41, `amount_open` | |
| 21 | INV-4286 days overdue -27 | `figures.csv` row 41, `days_overdue` | |
| 22 | INV-4286 status not yet due | `figures.csv` row 41, `days_overdue` is below 1 | |
| 23 | Overdue, not in dispute 202.72 | `figures.csv` row 15, `amount_open` | |
| 24 | In dispute 0.00 | no rows of this kind in `figures.csv` for this customer | |
| 25 | Not yet due 1337.17 | sum of `amount_open`, `figures.csv` rows 24, 29, 41 | |
| 26 | Balance 1539.89 | sum of `amount_open`, `figures.csv` rows 15, 24, 29, 41 (the three totals above added together) | |
| 27 | The first stage starts at 7 days overdue | policy section 5.1: "\| 7 \| Friendly reminder email \| Credit Controller \|" | |

**Statements that no source supports:**

- None.
