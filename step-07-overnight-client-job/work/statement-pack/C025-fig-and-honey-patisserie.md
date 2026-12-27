# Fig & Honey Patisserie (C025)

## 1. Statement

- **Customer:** Fig & Honey Patisserie
- **Customer ID:** C025
- **As of:** Monday 2 November 2026

| Invoice | Invoice date | Due date | Amount open | Days overdue | Status |
| --- | --- | --- | ---: | ---: | --- |
| INV-4234 | 2026-09-25 | 2026-10-25 | 187.61 | 8 | overdue |
| INV-4245 | 2026-10-01 | 2026-10-31 | 521.27 | 2 | overdue |
| INV-4278 | 2026-10-26 | 2026-11-25 | 607.15 | -23 | not yet due |

A negative number of days means the invoice is not due yet.

| Summary | Amount |
| --- | ---: |
| Overdue, not in dispute | 708.88 |
| In dispute | 0.00 |
| Not yet due | 607.15 |
| **Balance** | **1316.03** |

Payments and credits aren't listed separately, because the source files don't show them.

## 2. Draft

**Stage 7, friendly reminder (section 5.1).** The Credit Controller acts. The policy line:

> | 7 | Friendly reminder email | Credit Controller |

Left out of the draft: INV-4245, under 7 days overdue. That is why the draft's total is lower than the statement's overdue total.

### DRAFT, NOT SENT

To: the accounts team, Fig & Honey Patisserie

Subject: Friendly reminder: overdue invoice INV-4234

Hello,

This is a friendly reminder that the invoice below is past its due date. The figures are as of 2 November 2026.

| Invoice | Invoice date | Due date | Amount open | Days overdue | Stage reached (5.1) |
| --- | --- | --- | ---: | ---: | ---: |
| INV-4234 | 2026-09-25 | 2026-10-25 | 187.61 | 8 | 7 |

The total for this invoice is 187.61. Please arrange payment.

If you have already paid, please tell us the date and amount. If you have a question about this invoice, please reply and let us know.

Thank you,

Signature: ______________________

Credit Controller, Copperleaf Supply

## 3. Fact-check list (internal, not part of the letter)

Row numbers count the header as row 1, as a spreadsheet does.

| # | Figure or claim | Source | Confirmed by me |
| ---: | --- | --- | --- |
| 1 | Customer name Fig & Honey Patisserie, ID C025 | `customers.csv` row 26, `name` and `customer_id` | |
| 2 | The figures are as of 2 November 2026 | the brief, title and Outcome; `figures.csv` has no date column of its own | |
| 3 | INV-4234 invoice date 2026-09-25 | `figures.csv` row 14, `invoice_date` | |
| 4 | INV-4234 due date 2026-10-25 | `figures.csv` row 14, `due_date` | |
| 5 | INV-4234 amount open 187.61 | `figures.csv` row 14, `amount_open` | |
| 6 | INV-4234 days overdue 8 | `figures.csv` row 14, `days_overdue` | |
| 7 | INV-4234 status overdue | `figures.csv` row 14, `days_overdue` is 1 or more | |
| 8 | INV-4245 invoice date 2026-10-01 | `figures.csv` row 17, `invoice_date` | |
| 9 | INV-4245 due date 2026-10-31 | `figures.csv` row 17, `due_date` | |
| 10 | INV-4245 amount open 521.27 | `figures.csv` row 17, `amount_open` | |
| 11 | INV-4245 days overdue 2 | `figures.csv` row 17, `days_overdue` | |
| 12 | INV-4245 status overdue | `figures.csv` row 17, `days_overdue` is 1 or more | |
| 13 | INV-4278 invoice date 2026-10-26 | `figures.csv` row 33, `invoice_date` | |
| 14 | INV-4278 due date 2026-11-25 | `figures.csv` row 33, `due_date` | |
| 15 | INV-4278 amount open 607.15 | `figures.csv` row 33, `amount_open` | |
| 16 | INV-4278 days overdue -23 | `figures.csv` row 33, `days_overdue` | |
| 17 | INV-4278 status not yet due | `figures.csv` row 33, `days_overdue` is below 1 | |
| 18 | Overdue, not in dispute 708.88 | sum of `amount_open`, `figures.csv` rows 14, 17 | |
| 19 | In dispute 0.00 | no rows of this kind in `figures.csv` for this customer | |
| 20 | Not yet due 607.15 | `figures.csv` row 33, `amount_open` | |
| 21 | Balance 1316.03 | sum of `amount_open`, `figures.csv` rows 14, 17, 33 (the three totals above added together) | |
| 22 | INV-4234 has reached stage 7 | `figures.csv` row 14, `days_overdue` 8; policy section 5.1: "\| 7 \| Friendly reminder email \| Credit Controller \|" | |
| 23 | Draft total 187.61 | `figures.csv` row 14, `amount_open` | |
| 24 | Stage 7 is a friendly reminder, from the Credit Controller | policy section 5.1: "\| 7 \| Friendly reminder email \| Credit Controller \|" | |

**Statements that no source supports:**

- The wording as a whole: section 5.2 asks for "the approved templates", and they are not in the three files.
- "please tell us the date and amount": the policy sets no such request. It is drafting wording, for a payment the files don't show.
