# DRAFT, NOT SENT: Westgate reminder, INV-4224

| Westgate's open invoices | Count | Total |
| --- | ---: | ---: |
| Records in | 3 | 4699.53 |
| Rows out (drafted below) | 1 | 3037.99 |
| Not yet due, no action (INV-4266) | 1 | 720.54 |
| Needs a person (INV-4231) | 1 | 941.00 |

| Westgate's payments, week 44 | Count | Total |
| --- | ---: | ---: |
| Payments in | 1 | 2838.61 |
| Matched | 0 | 0.00 |
| Needs a person (PAY-9038) | 1 | 2838.61 |

**Left for a person**

1. **INV-4231**, 941.00, 9 days overdue (`figures.csv` row 13). It has also reached the 7-day friendly reminder, but only INV-4224 was asked for, so it is not in this draft. Ben to decide whether to chase it too.
2. **PAY-9038**, 2838.61 (`payments-week-44.csv` row 37). Its reference names two invoices, INV-4256 and INV-4197, so it is not a match under the project rule. Rosa has already decided to apply it to those two (`rosas-decisions.md` line 13). `invoices.csv` rows 99 and 158 still show both as Open with nothing paid, so confirm that the ledger is updated. None of this payment is for INV-4224.

**Figures as of:** 2 November 2026. The figures file has no date, so this is due date plus days overdue, which gives the same date on all 40 rows.

**Stage:** 15 days overdue, so the 7-day friendly reminder (policy 5.1). The second reminder starts at 21 days.

## The email

**To:** accounts@westgatecollegecatering.example.com

**Subject:** Friendly reminder: invoice INV-4224

Dear Accounts Payable team,

This is a friendly reminder that invoice INV-4224 on your account, C019, is still open.

- Invoice number: INV-4224
- Amount open: 3037.99
- Due date: 18 October 2026
- Days overdue: 15, as of 2 November 2026

Please could you pay this invoice, or reply with the date you expect to pay it?

If you have already paid it, or if you dispute any part of it, please let us know.

Kind regards,

Rosa
Finance Manager
Copperleaf Supply

*(End of email)*

## Fact-check list

Row numbers are line numbers in the file, counting the header as row 1.

| Figure or claim | Exact source | Confirmed by me |
| --- | --- | --- |
| The customer is Westgate College Catering, account C019 | `figures.csv` row 12; `customers.csv` row 20 | |
| Email address accounts@westgatecollegecatering.example.com | `customers.csv` row 20, `contact_email` | |
| The contact role is Accounts Payable | `customers.csv` row 20, `contact_role`: "Accounts payable" | |
| Invoice number INV-4224 | `figures.csv` row 12, `invoice_no` | |
| Amount open 3037.99 | `figures.csv` row 12, `amount_open` | |
| Due date 18 October 2026 | `figures.csv` row 12, `due_date`: 2026-10-18 | |
| 15 days overdue | `figures.csv` row 12, `days_overdue` | |
| Figures are as of 2 November 2026 | `figures.csv` rows 2 to 41: `due_date` plus `days_overdue` | |
| The invoice is still open | `figures.csv` row 12; `invoices.csv` row 126: amount paid 0.00, status "Open" | |
| A friendly reminder is the right stage | Policy 5.1: "7 \| Friendly reminder email \| Credit Controller" | |
| The invoice may be chased | Policy 5.2: "A reminder is never sent for an invoice that has been paid, credited or disputed." No payment, credit or dispute for INV-4224 was found in `invoices.csv`, `payments-week-44.csv` or `copperleaf/emails/` | |
| Rosa is the Finance Manager | Policy, front table: "Owner \| Rosa, Finance Manager" | |

**Statements no source supports**

- None of the figures or claims in the email is unsupported. The greeting, the requests and the closing are wording, not facts.

## Before release

- Policy 5.2: no approved template found. Rosa to check the wording.
- Check the ledger again for payments, credits and disputes. The files used here stop at 2 November 2026.
- If it is released after 2 November 2026, update the days overdue. From 21 days it needs the second reminder instead.
- If a contact's name is needed, Rosa adds it outside the AI tool. It never goes into the chat or project files.
- Only Rosa releases this, herself and outside this tool.

## Files used

- Checked figures file: `step-04-three-deliverables/work/claude/figures.csv`
- `step-04-three-deliverables/start/rosas-decisions.md`
- `copperleaf/customers.csv`, `copperleaf/invoices.csv`, `copperleaf/payments-week-44.csv`
- `copperleaf/emails/` (all four emails)
- `copperleaf/policies/credit-and-collections-policy.md`, version 4.0
