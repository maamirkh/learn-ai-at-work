## Control totals (DRAFT, NOT SENT)

| Westgate's open invoices | Count | Total |
| --- | --- | --- |
| Records in | 3 | 4699.53 |
| Rows out (invoices in this reminder) | 1 | 3037.99 |
| Handled: drafted | 1 | 3037.99 |
| Handled: not yet due, no reminder | 1 | 720.54 |
| Needs a person | 1 | 941.00 |

| Westgate's payments, week 44 | Count | Total |
| --- | --- | --- |
| Payments in | 1 | 2838.61 |
| Matched (single invoice number, equal amount) | 0 | 0.00 |
| Already decided by Rosa | 1 | 2838.61 |
| Needs a person | 0 | 0.00 |

## Left for a person

- **INV-4231, 941.00, due 2026-10-24, 9 days overdue.** It is also at the friendly reminder stage (policy 5.1), but was not asked for, so it is not in the email. Ben or Rosa to decide whether it gets its own reminder. Rests on `figures.csv` row 13 and `invoices.csv` row 133.

Payment PAY-9038 (2838.61, `payments-week-44.csv` row 37) names two invoices, INV-4256 and INV-4197, so it is not a match under the project rule. Rosa has already applied it to those two (`rosas-decisions.md` line 13). None of it pays INV-4224.

**Figures as of:** 2 November 2026, worked out as due date plus days overdue. All 40 rows of the figures file give this date.
**Figures file:** `step-04-three-deliverables/work/claude/figures.csv`
**Other files used:** `copperleaf/customers.csv`, `copperleaf/invoices.csv`, `copperleaf/payments-week-44.csv`, `copperleaf/emails/` (all four), `copperleaf/policies/credit-and-collections-policy.md`, `copperleaf/README.md`, `step-04-three-deliverables/start/rosas-decisions.md`
**Stage:** friendly reminder. 15 days overdue is past 7 and short of 21 (policy 5.1).

---

## The email

**DRAFT, NOT SENT**

**To:** accounts@westgatecollegecatering.example.com
**Subject:** Friendly reminder: invoice INV-4224

Dear Accounts Payable team,

This is a friendly reminder that invoice INV-4224 on your account C019 is still open.

- Invoice number: INV-4224
- Amount open: 3037.99
- Due date: 18 October 2026
- Days overdue: 15, as of 2 November 2026

Please could you pay this invoice, or let us know the date you expect to pay it?

If you have already paid, or if you dispute any part of the invoice, please tell us so that we can look into it.

Kind regards,

Rosa
Finance Manager
Copperleaf Supply

---

## Fact-check list

Row numbers count the header as row 1.

| Figure or claim | Exact source | Confirmed by me |
| --- | --- | --- |
| Customer is Westgate College Catering, account C019 | `customers.csv` row 20; `figures.csv` row 12 | |
| Email goes to accounts@westgatecollegecatering.example.com | `customers.csv` row 20, `contact_email` | |
| Greeting is to the accounts payable role | `customers.csv` row 20, `contact_role`: "Accounts payable" | |
| Invoice number INV-4224 | `figures.csv` row 12; `invoices.csv` row 126 | |
| Amount open 3037.99 | `figures.csv` row 12, `amount_open`; agrees with `invoices.csv` row 126 (amount 3037.99, paid 0.00) | |
| Due date 18 October 2026 | `figures.csv` row 12, `due_date`: 2026-10-18 | |
| 15 days overdue | `figures.csv` row 12, `days_overdue`: 15; 18 October to 2 November is 15 days | |
| As of 2 November 2026 | Worked out from `figures.csv`, due date plus days overdue, the same on all 40 rows | |
| Invoice is still open | `invoices.csv` row 126, `status`: Open; no payment in `payments-week-44.csv` names it or has its amount | |
| Friendly reminder is the right stage | Policy 5.1: "7 \| Friendly reminder email \| Credit Controller" | |
| The invoice may be chased | Policy 5.2: "A reminder is never sent for an invoice that has been paid, credited or disputed." None of these is recorded for INV-4224 | |
| Rosa is Finance Manager | `copperleaf/README.md` line 14 | |

### Statements no source supports

- "Please could you pay this invoice, or let us know the date you expect to pay it?" is a request in my wording, not taken from a template.
- "If you have already paid, or if you dispute any part of the invoice, please tell us so that we can look into it." is also my wording. No file promises a response time, so the email gives none.

## Before release

- Policy 5.2: no approved template found. Rosa to check the wording.
- Check the ledger again for payments, credits and disputes on INV-4224. The files stop at the week of 26 to 30 October 2026. If this goes out after 2 November, the days overdue will need updating, and the stage may change.
- If a contact's name is needed, Rosa adds it outside the AI tool. It never goes into the chat or project files.
- Policy 5.1 gives the 7-day reminder to the Credit Controller. The project instructions are stricter: only Rosa releases it, herself, after reading the draft.
