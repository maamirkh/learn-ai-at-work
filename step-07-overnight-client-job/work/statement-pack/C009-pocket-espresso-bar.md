# Pocket Espresso Bar (C009)

## 1. Statement

- **Customer:** Pocket Espresso Bar
- **Customer ID:** C009
- **As of:** Monday 2 November 2026

| Invoice | Invoice date | Due date | Amount open | Days overdue | Status |
| --- | --- | --- | ---: | ---: | --- |
| INV-4196 | 2026-08-27 | 2026-09-26 | 210.07 | 37 | overdue |
| INV-4206 | 2026-09-04 | 2026-10-04 | 129.15 | 29 | overdue |

| Summary | Amount |
| --- | ---: |
| Overdue, not in dispute | 339.22 |
| In dispute | 0.00 |
| Not yet due | 0.00 |
| **Balance** | **339.22** |

Payments and credits aren't listed separately, because the source files don't show them.

## 2. Draft

**Stage 35, phone call (section 5.1).** The Credit Controller acts. These are notes for a call, not a letter. The policy line:

> | 35 | Phone call to the customer's accounts contact | Credit Controller |

### DRAFT, NOT SENT

**Call notes for the Credit Controller: the accounts team, Pocket Espresso Bar**

Figures as of 2 November 2026:

| Invoice | Invoice date | Due date | Amount open | Days overdue | Stage reached (5.1) |
| --- | --- | --- | ---: | ---: | ---: |
| INV-4196 | 2026-08-27 | 2026-09-26 | 210.07 | 37 | 35 |
| INV-4206 | 2026-09-04 | 2026-10-04 | 129.15 | 29 | 21 |

Total to discuss: 339.22

1. Before calling, check the ledger for any payment, credit or dispute since 2 November 2026.
2. Ask for the customer's accounts team, and say which invoices the call is about.
3. Start with INV-4196, the oldest: 210.07, 37 days overdue. Then INV-4206: 129.15, 29 days overdue.
4. Ask whether anything is wrong with either invoice. If the customer disputes one, stop chasing it and log the dispute (sections 6.1 and 6.2).
5. Ask on what date each invoice will be paid. Promise nothing on Copperleaf's behalf.

Date of call: ______________________

What was agreed: ______________________

Signature: ______________________

Credit Controller

## 3. Fact-check list (internal, not part of the letter)

Row numbers count the header as row 1, as a spreadsheet does.

| # | Figure or claim | Source | Confirmed by me |
| ---: | --- | --- | --- |
| 1 | Customer name Pocket Espresso Bar, ID C009 | `customers.csv` row 10, `name` and `customer_id` | Muhammad Amir |
| 2 | The figures are as of 2 November 2026 | the brief, title and Outcome; `figures.csv` has no date column of its own | |
| 3 | INV-4196 invoice date 2026-08-27 | `figures.csv` row 5, `invoice_date` | |
| 4 | INV-4196 due date 2026-09-26 | `figures.csv` row 5, `due_date` | |
| 5 | INV-4196 amount open 210.07 | `figures.csv` row 5, `amount_open` | |
| 6 | INV-4196 days overdue 37 | `figures.csv` row 5, `days_overdue` | |
| 7 | INV-4196 status overdue | `figures.csv` row 5, `days_overdue` is 1 or more | |
| 8 | INV-4206 invoice date 2026-09-04 | `figures.csv` row 7, `invoice_date` | |
| 9 | INV-4206 due date 2026-10-04 | `figures.csv` row 7, `due_date` | |
| 10 | INV-4206 amount open 129.15 | `figures.csv` row 7, `amount_open` | |
| 11 | INV-4206 days overdue 29 | `figures.csv` row 7, `days_overdue` | |
| 12 | INV-4206 status overdue | `figures.csv` row 7, `days_overdue` is 1 or more | |
| 13 | Overdue, not in dispute 339.22 | sum of `amount_open`, `figures.csv` rows 5, 7 | |
| 14 | In dispute 0.00 | no rows of this kind in `figures.csv` for this customer | |
| 15 | Not yet due 0.00 | no rows of this kind in `figures.csv` for this customer | |
| 16 | Balance 339.22 | sum of `amount_open`, `figures.csv` rows 5, 7 (the three totals above added together) | |
| 17 | INV-4196 has reached stage 35 | `figures.csv` row 5, `days_overdue` 37; policy section 5.1: "\| 35 \| Phone call to the customer's accounts contact \| Credit Controller \|" | |
| 18 | INV-4206 has reached stage 21 | `figures.csv` row 7, `days_overdue` 29; policy section 5.1: "\| 21 \| Second reminder, with a statement of the account \| Credit Controller \|" | |
| 19 | Draft total 339.22 | sum of `amount_open`, `figures.csv` rows 5, 7 | |
| 20 | Stage 35 is a phone call, by the Credit Controller | policy section 5.1: "\| 35 \| Phone call to the customer's accounts contact \| Credit Controller \|" | |
| 21 | Check the ledger before chasing | policy section 5.2: "checked against the ledger before they are sent" (written for reminders; applied to the call here) | |
| 22 | A dispute is logged | policy section 6.1: "A dispute is logged within **2 working days** of the customer raising it, with the invoice number, the reason and the evidence." | |
| 23 | A disputed invoice is not chased | policy section 6.2: "Reminders stop for a disputed invoice until the dispute is settled. Other invoices on the same account are still chased." | |

**Statements that no source supports:**

- The order of the call and the questions in it: section 5.1 only says that a call is made.
- "Promise nothing on Copperleaf's behalf": a caution added in drafting, not a policy line.
