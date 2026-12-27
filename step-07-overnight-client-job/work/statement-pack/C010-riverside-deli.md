# Riverside Deli (C010)

## 1. Statement

- **Customer:** Riverside Deli
- **Customer ID:** C010
- **As of:** Monday 2 November 2026

| Invoice | Invoice date | Due date | Amount open | Days overdue | Status |
| --- | --- | --- | ---: | ---: | --- |
| INV-4220 | 2026-09-16 | 2026-10-16 | 495.46 | 17 | overdue |
| INV-4273 | 2026-10-21 | 2026-11-20 | 412.23 | -18 | not yet due |
| INV-4285 | 2026-10-30 | 2026-11-29 | 236.74 | -27 | not yet due |

A negative number of days means the invoice is not due yet.

| Summary | Amount |
| --- | ---: |
| Overdue, not in dispute | 495.46 |
| In dispute | 0.00 |
| Not yet due | 648.97 |
| **Balance** | **1144.43** |

Payments and credits aren't listed separately, because the source files don't show them.

## 2. Draft

**Stage 7, friendly reminder (section 5.1).** The Credit Controller acts. The policy line:

> | 7 | Friendly reminder email | Credit Controller |

### DRAFT, NOT SENT

To: the accounts team, Riverside Deli

Subject: Friendly reminder: overdue invoice INV-4220

Hello,

This is a friendly reminder that the invoice below is past its due date. The figures are as of 2 November 2026.

| Invoice | Invoice date | Due date | Amount open | Days overdue | Stage reached (5.1) |
| --- | --- | --- | ---: | ---: | ---: |
| INV-4220 | 2026-09-16 | 2026-10-16 | 495.46 | 17 | 7 |

The total for this invoice is 495.46. Please arrange payment.

If you have already paid, please tell us the date and amount. If you have a question about this invoice, please reply and let us know.

Thank you,

Signature: ______________________

Credit Controller, Copperleaf Supply

## 3. Fact-check list (internal, not part of the letter)

Row numbers count the header as row 1, as a spreadsheet does.

| # | Figure or claim | Source | Confirmed by me |
| ---: | --- | --- | --- |
| 1 | Customer name Riverside Deli, ID C010 | `customers.csv` row 11, `name` and `customer_id` | |
| 2 | The figures are as of 2 November 2026 | the brief, title and Outcome; `figures.csv` has no date column of its own | |
| 3 | INV-4220 invoice date 2026-09-16 | `figures.csv` row 10, `invoice_date` | |
| 4 | INV-4220 due date 2026-10-16 | `figures.csv` row 10, `due_date` | |
| 5 | INV-4220 amount open 495.46 | `figures.csv` row 10, `amount_open` | |
| 6 | INV-4220 days overdue 17 | `figures.csv` row 10, `days_overdue` | |
| 7 | INV-4220 status overdue | `figures.csv` row 10, `days_overdue` is 1 or more | |
| 8 | INV-4273 invoice date 2026-10-21 | `figures.csv` row 28, `invoice_date` | |
| 9 | INV-4273 due date 2026-11-20 | `figures.csv` row 28, `due_date` | |
| 10 | INV-4273 amount open 412.23 | `figures.csv` row 28, `amount_open` | |
| 11 | INV-4273 days overdue -18 | `figures.csv` row 28, `days_overdue` | |
| 12 | INV-4273 status not yet due | `figures.csv` row 28, `days_overdue` is below 1 | |
| 13 | INV-4285 invoice date 2026-10-30 | `figures.csv` row 40, `invoice_date` | |
| 14 | INV-4285 due date 2026-11-29 | `figures.csv` row 40, `due_date` | |
| 15 | INV-4285 amount open 236.74 | `figures.csv` row 40, `amount_open` | |
| 16 | INV-4285 days overdue -27 | `figures.csv` row 40, `days_overdue` | |
| 17 | INV-4285 status not yet due | `figures.csv` row 40, `days_overdue` is below 1 | |
| 18 | Overdue, not in dispute 495.46 | `figures.csv` row 10, `amount_open` | |
| 19 | In dispute 0.00 | no rows of this kind in `figures.csv` for this customer | |
| 20 | Not yet due 648.97 | sum of `amount_open`, `figures.csv` rows 28, 40 | |
| 21 | Balance 1144.43 | sum of `amount_open`, `figures.csv` rows 10, 28, 40 (the three totals above added together) | |
| 22 | INV-4220 has reached stage 7 | `figures.csv` row 10, `days_overdue` 17; policy section 5.1: "\| 7 \| Friendly reminder email \| Credit Controller \|" | |
| 23 | Draft total 495.46 | `figures.csv` row 10, `amount_open` | |
| 24 | Stage 7 is a friendly reminder, from the Credit Controller | policy section 5.1: "\| 7 \| Friendly reminder email \| Credit Controller \|" | |

**Statements that no source supports:**

- The wording as a whole: section 5.2 asks for "the approved templates", and they are not in the three files.
- "please tell us the date and amount": the policy sets no such request. It is drafting wording, for a payment the files don't show.
