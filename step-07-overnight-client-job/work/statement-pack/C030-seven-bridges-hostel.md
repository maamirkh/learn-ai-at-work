# Seven Bridges Hostel (C030)

## 1. Statement

- **Customer:** Seven Bridges Hostel
- **Customer ID:** C030
- **As of:** Monday 2 November 2026

| Invoice | Invoice date | Due date | Amount open | Days overdue | Status |
| --- | --- | --- | ---: | ---: | --- |
| INV-4217 | 2026-09-14 | 2026-10-14 | 341.14 | 19 | overdue |

| Summary | Amount |
| --- | ---: |
| Overdue, not in dispute | 341.14 |
| In dispute | 0.00 |
| Not yet due | 0.00 |
| **Balance** | **341.14** |

Payments and credits aren't listed separately, because the source files don't show them.

## 2. Draft

**Stage 7, friendly reminder (section 5.1).** The Credit Controller acts. The policy line:

> | 7 | Friendly reminder email | Credit Controller |

### DRAFT, NOT SENT

To: the accounts team, Seven Bridges Hostel

Subject: Friendly reminder: overdue invoice INV-4217

Hello,

This is a friendly reminder that the invoice below is past its due date. The figures are as of 2 November 2026.

| Invoice | Invoice date | Due date | Amount open | Days overdue | Stage reached (5.1) |
| --- | --- | --- | ---: | ---: | ---: |
| INV-4217 | 2026-09-14 | 2026-10-14 | 341.14 | 19 | 7 |

The total for this invoice is 341.14. Please arrange payment.

If you have already paid, please tell us the date and amount. If you have a question about this invoice, please reply and let us know.

Thank you,

Signature: ______________________

Credit Controller, Copperleaf Supply

## 3. Fact-check list (internal, not part of the letter)

Row numbers count the header as row 1, as a spreadsheet does.

| # | Figure or claim | Source | Confirmed by me |
| ---: | --- | --- | --- |
| 1 | Customer name Seven Bridges Hostel, ID C030 | `customers.csv` row 31, `name` and `customer_id` | |
| 2 | The figures are as of 2 November 2026 | the brief, title and Outcome; `figures.csv` has no date column of its own | |
| 3 | INV-4217 invoice date 2026-09-14 | `figures.csv` row 9, `invoice_date` | |
| 4 | INV-4217 due date 2026-10-14 | `figures.csv` row 9, `due_date` | |
| 5 | INV-4217 amount open 341.14 | `figures.csv` row 9, `amount_open` | |
| 6 | INV-4217 days overdue 19 | `figures.csv` row 9, `days_overdue` | |
| 7 | INV-4217 status overdue | `figures.csv` row 9, `days_overdue` is 1 or more | |
| 8 | Overdue, not in dispute 341.14 | `figures.csv` row 9, `amount_open` | |
| 9 | In dispute 0.00 | no rows of this kind in `figures.csv` for this customer | |
| 10 | Not yet due 0.00 | no rows of this kind in `figures.csv` for this customer | |
| 11 | Balance 341.14 | `figures.csv` row 9, `amount_open` (the three totals above added together) | |
| 12 | INV-4217 has reached stage 7 | `figures.csv` row 9, `days_overdue` 19; policy section 5.1: "\| 7 \| Friendly reminder email \| Credit Controller \|" | |
| 13 | Draft total 341.14 | `figures.csv` row 9, `amount_open` | |
| 14 | Stage 7 is a friendly reminder, from the Credit Controller | policy section 5.1: "\| 7 \| Friendly reminder email \| Credit Controller \|" | |

**Statements that no source supports:**

- The wording as a whole: section 5.2 asks for "the approved templates", and they are not in the three files.
- "please tell us the date and amount": the policy sets no such request. It is drafting wording, for a payment the files don't show.
