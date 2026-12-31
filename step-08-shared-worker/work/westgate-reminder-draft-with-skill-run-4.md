# DRAFT, NOT SENT: friendly reminder to Westgate College Catering, INV-4224

## Control totals

| | Invoices: count | Invoices: total | Payments: count | Payments: total |
| --- | --- | --- | --- | --- |
| Records in (Westgate, C019) | 3 | 4,699.53 | 1 | 2,838.61 |
| Rows out (reminders drafted) | 1 | 3,037.99 | 0 | 0.00 |
| Matched or handled | 2 | 3,758.53 | 0 | 0.00 |
| Needs a person | 1 | 941.00 | 1 | 2,838.61 |

Handled invoices are INV-4224 (3,037.99, drafted below) and INV-4266 (720.54, not yet due, so no reminder).

## Left for a person

1. **INV-4231, 941.00, 9 days overdue.** It has also reached the friendly reminder stage, but this request covers INV-4224 only. Ben to decide whether to ask for a reminder for it too. Rests on: `figures.csv` row 13; `invoices.csv` row 133.
2. **PAY-9038, 2,838.61, received 29 October 2026.** Its reference, "INV-4256 INV-4197", names two invoices, so it isn't a single-invoice match. `invoices.csv` still shows both as Open, while `figures.csv` lists neither. The customer's remittance email splits the payment as 1,395.69 for INV-4197 and 1,442.92 for INV-4256. Neither the payment nor the email names INV-4224. Rests on: `payments-week-44.csv` row 37; `invoices.csv` rows 99 and 158; `emails/04-westgate-remittance.md`.

## Sources

- Figures: `step-04-three-deliverables/work/claude/figures.csv`, as of **2 November 2026**. The file has no date in it. This is the due date plus days overdue, and all 40 rows give the same date.
- Also used: `invoices.csv`, `payments-week-44.csv`, `customers.csv`, `emails/` and `policies/credit-and-collections-policy.md` (version 4.0), all in `copperleaf/`.
- Stage: 15 days overdue is past day 7 and before day 21, so this is the friendly reminder (policy 5.1).

## The email

**DRAFT, NOT SENT**

**To:** accounts@westgatecollegecatering.example.com
**Subject:** Friendly reminder: invoice INV-4224, account C019

Dear Accounts Payable team,

This is a friendly reminder that the invoice below was still open on your account as of 2 November 2026.

- Invoice number: INV-4224
- Invoice date: 18 September 2026
- Amount open: 3,037.99
- Due date: 18 October 2026
- Days overdue: 15, as of 2 November 2026

Please could you pay this invoice, or reply with the date you expect to pay it? Please quote INV-4224 with your payment.

If you have already paid it, or you dispute any part of it, please let us know so that we can look into it.

Kind regards,

Ben
Credit Controller
Copperleaf Supply

## Fact-check list

Row numbers count the header as row 1.

| Claim in the email | Exact source | Confirmed by me |
| --- | --- | --- |
| Goes to accounts@westgatecollegecatering.example.com | `customers.csv` row 20, contact_email | |
| Addressed to Accounts Payable | `customers.csv` row 20, contact_role "Accounts payable" | |
| Account C019 | `figures.csv` row 12, customer_id | |
| Invoice number INV-4224 | `figures.csv` row 12, invoice_no | |
| Invoice date 18 September 2026 | `figures.csv` row 12, invoice_date 2026-09-18 | |
| Amount open 3,037.99 | `figures.csv` row 12, amount_open 3037.99 | |
| Due date 18 October 2026 | `figures.csv` row 12, due_date 2026-10-18 | |
| 15 days overdue | `figures.csv` row 12, days_overdue 15; counted again from the due date to 2 November 2026 | |
| As of 2 November 2026 | `figures.csv` rows 2 to 41, due_date plus days_overdue | |
| Invoice still open | `figures.csv` row 12; `invoices.csv` row 126, amount_paid 0.00, status Open | |
| A friendly reminder is the right stage | Policy 5.1: "7 \| Friendly reminder email \| Credit Controller" | |
| Ben is the Credit Controller | `copperleaf/README.md`, line 15: "Ben \| Credit Controller \| Chases late payers day to day" | |

**Statements no source supports**

- The requests to pay or give a payment date, to quote the invoice number, and to report a payment or dispute. These are Ben's usual wording, not policy.
- The amount is shown without a currency, because the figures file gives none.

## Before release

- Policy 5.2: no approved template found. Rosa to check the wording.
- Check the ledger again for payments, credits and disputes. The files show none for INV-4224, but the figures stop at 2 November 2026 and the only payments file is week 44.
- If a contact's name is needed, Rosa adds it outside the AI tool. It never goes into the chat or project files.
- Only Rosa releases this, herself, after reading it.
