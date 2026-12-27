# Westgate College Catering (C019)

## 1. Statement

- **Customer:** Westgate College Catering
- **Customer ID:** C019
- **As of:** Monday 2 November 2026

| Invoice | Invoice date | Due date | Amount open | Days overdue | Status |
| --- | --- | --- | ---: | ---: | --- |
| INV-4224 | 2026-09-18 | 2026-10-18 | 3037.99 | 15 | overdue |
| INV-4231 | 2026-09-24 | 2026-10-24 | 941.00 | 9 | overdue |
| INV-4266 | 2026-10-16 | 2026-11-15 | 720.54 | -13 | not yet due |

A negative number of days means the invoice is not due yet.

| Summary | Amount |
| --- | ---: |
| Overdue, not in dispute | 3978.99 |
| In dispute | 0.00 |
| Not yet due | 720.54 |
| **Balance** | **4699.53** |

Payments and credits aren't listed separately, because the source files don't show them.

## 2. Draft

**Stage 7, friendly reminder (section 5.1).** The Credit Controller acts. The policy line:

> | 7 | Friendly reminder email | Credit Controller |

### DRAFT, NOT SENT

To: the accounts team, Westgate College Catering

Subject: Friendly reminder: overdue invoices

Hello,

This is a friendly reminder that the invoices below are past their due dates. The figures are as of 2 November 2026.

| Invoice | Invoice date | Due date | Amount open | Days overdue | Stage reached (5.1) |
| --- | --- | --- | ---: | ---: | ---: |
| INV-4224 | 2026-09-18 | 2026-10-18 | 3037.99 | 15 | 7 |
| INV-4231 | 2026-09-24 | 2026-10-24 | 941.00 | 9 | 7 |

The total for these invoices is 3978.99. Please arrange payment.

If you have already paid, please tell us the date and amount. If you have a question about any of these invoices, please reply and let us know.

Thank you,

Signature: ______________________

Credit Controller, Copperleaf Supply

## 3. Fact-check list (internal, not part of the letter)

Row numbers count the header as row 1, as a spreadsheet does.

| # | Figure or claim | Source | Confirmed by me |
| ---: | --- | --- | --- |
| 1 | Customer name Westgate College Catering, ID C019 | `customers.csv` row 20, `name` and `customer_id` | |
| 2 | The figures are as of 2 November 2026 | the brief, title and Outcome; `figures.csv` has no date column of its own | |
| 3 | INV-4224 invoice date 2026-09-18 | `figures.csv` row 12, `invoice_date` | |
| 4 | INV-4224 due date 2026-10-18 | `figures.csv` row 12, `due_date` | |
| 5 | INV-4224 amount open 3037.99 | `figures.csv` row 12, `amount_open` | |
| 6 | INV-4224 days overdue 15 | `figures.csv` row 12, `days_overdue` | |
| 7 | INV-4224 status overdue | `figures.csv` row 12, `days_overdue` is 1 or more | |
| 8 | INV-4231 invoice date 2026-09-24 | `figures.csv` row 13, `invoice_date` | |
| 9 | INV-4231 due date 2026-10-24 | `figures.csv` row 13, `due_date` | |
| 10 | INV-4231 amount open 941.00 | `figures.csv` row 13, `amount_open` | |
| 11 | INV-4231 days overdue 9 | `figures.csv` row 13, `days_overdue` | |
| 12 | INV-4231 status overdue | `figures.csv` row 13, `days_overdue` is 1 or more | |
| 13 | INV-4266 invoice date 2026-10-16 | `figures.csv` row 22, `invoice_date` | |
| 14 | INV-4266 due date 2026-11-15 | `figures.csv` row 22, `due_date` | |
| 15 | INV-4266 amount open 720.54 | `figures.csv` row 22, `amount_open` | |
| 16 | INV-4266 days overdue -13 | `figures.csv` row 22, `days_overdue` | |
| 17 | INV-4266 status not yet due | `figures.csv` row 22, `days_overdue` is below 1 | |
| 18 | Overdue, not in dispute 3978.99 | sum of `amount_open`, `figures.csv` rows 12, 13 | |
| 19 | In dispute 0.00 | no rows of this kind in `figures.csv` for this customer | |
| 20 | Not yet due 720.54 | `figures.csv` row 22, `amount_open` | |
| 21 | Balance 4699.53 | sum of `amount_open`, `figures.csv` rows 12, 13, 22 (the three totals above added together) | |
| 22 | INV-4224 has reached stage 7 | `figures.csv` row 12, `days_overdue` 15; policy section 5.1: "\| 7 \| Friendly reminder email \| Credit Controller \|" | |
| 23 | INV-4231 has reached stage 7 | `figures.csv` row 13, `days_overdue` 9; policy section 5.1: "\| 7 \| Friendly reminder email \| Credit Controller \|" | |
| 24 | Draft total 3978.99 | sum of `amount_open`, `figures.csv` rows 12, 13 | |
| 25 | Stage 7 is a friendly reminder, from the Credit Controller | policy section 5.1: "\| 7 \| Friendly reminder email \| Credit Controller \|" | |

**Statements that no source supports:**

- The wording as a whole: section 5.2 asks for "the approved templates", and they are not in the three files.
- "please tell us the date and amount": the policy sets no such request. It is drafting wording, for a payment the files don't show.
