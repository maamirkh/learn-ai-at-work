# Maple Court Care Home (C024)

## 1. Statement

- **Customer:** Maple Court Care Home
- **Customer ID:** C024
- **As of:** Monday 2 November 2026

| Invoice | Invoice date | Due date | Amount open | Days overdue | Status |
| --- | --- | --- | ---: | ---: | --- |
| INV-4221 | 2026-09-17 | 2026-10-17 | 1487.44 | 16 | overdue |
| INV-4280 | 2026-10-27 | 2026-11-26 | 930.40 | -24 | not yet due |

A negative number of days means the invoice is not due yet.

| Summary | Amount |
| --- | ---: |
| Overdue, not in dispute | 1487.44 |
| In dispute | 0.00 |
| Not yet due | 930.40 |
| **Balance** | **2417.84** |

Payments and credits aren't listed separately, because the source files don't show them.

## 2. Draft

**Stage 7, friendly reminder (section 5.1).** The Credit Controller acts. The policy line:

> | 7 | Friendly reminder email | Credit Controller |

### DRAFT, NOT SENT

To: the accounts team, Maple Court Care Home

Subject: Friendly reminder: overdue invoice INV-4221

Hello,

This is a friendly reminder that the invoice below is past its due date. The figures are as of 2 November 2026.

| Invoice | Invoice date | Due date | Amount open | Days overdue | Stage reached (5.1) |
| --- | --- | --- | ---: | ---: | ---: |
| INV-4221 | 2026-09-17 | 2026-10-17 | 1487.44 | 16 | 7 |

The total for this invoice is 1487.44. Please arrange payment.

If you have already paid, please tell us the date and amount. If you have a question about this invoice, please reply and let us know.

Thank you,

Signature: ______________________

Credit Controller, Copperleaf Supply

## 3. Fact-check list (internal, not part of the letter)

Row numbers count the header as row 1, as a spreadsheet does.

| # | Figure or claim | Source | Confirmed by me |
| ---: | --- | --- | --- |
| 1 | Customer name Maple Court Care Home, ID C024 | `customers.csv` row 25, `name` and `customer_id` | |
| 2 | The figures are as of 2 November 2026 | the brief, title and Outcome; `figures.csv` has no date column of its own | |
| 3 | INV-4221 invoice date 2026-09-17 | `figures.csv` row 11, `invoice_date` | |
| 4 | INV-4221 due date 2026-10-17 | `figures.csv` row 11, `due_date` | |
| 5 | INV-4221 amount open 1487.44 | `figures.csv` row 11, `amount_open` | |
| 6 | INV-4221 days overdue 16 | `figures.csv` row 11, `days_overdue` | |
| 7 | INV-4221 status overdue | `figures.csv` row 11, `days_overdue` is 1 or more | |
| 8 | INV-4280 invoice date 2026-10-27 | `figures.csv` row 35, `invoice_date` | |
| 9 | INV-4280 due date 2026-11-26 | `figures.csv` row 35, `due_date` | |
| 10 | INV-4280 amount open 930.40 | `figures.csv` row 35, `amount_open` | |
| 11 | INV-4280 days overdue -24 | `figures.csv` row 35, `days_overdue` | |
| 12 | INV-4280 status not yet due | `figures.csv` row 35, `days_overdue` is below 1 | |
| 13 | Overdue, not in dispute 1487.44 | `figures.csv` row 11, `amount_open` | |
| 14 | In dispute 0.00 | no rows of this kind in `figures.csv` for this customer | |
| 15 | Not yet due 930.40 | `figures.csv` row 35, `amount_open` | |
| 16 | Balance 2417.84 | sum of `amount_open`, `figures.csv` rows 11, 35 (the three totals above added together) | |
| 17 | INV-4221 has reached stage 7 | `figures.csv` row 11, `days_overdue` 16; policy section 5.1: "\| 7 \| Friendly reminder email \| Credit Controller \|" | |
| 18 | Draft total 1487.44 | `figures.csv` row 11, `amount_open` | |
| 19 | Stage 7 is a friendly reminder, from the Credit Controller | policy section 5.1: "\| 7 \| Friendly reminder email \| Credit Controller \|" | |

**Statements that no source supports:**

- The wording as a whole: section 5.2 asks for "the approved templates", and they are not in the three files.
- "please tell us the date and amount": the policy sets no such request. It is drafting wording, for a payment the files don't show.
