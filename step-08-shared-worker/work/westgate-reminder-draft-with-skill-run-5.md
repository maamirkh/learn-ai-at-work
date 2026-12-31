# DRAFT, NOT SENT: friendly reminder to Westgate College Catering, INV-4224

| Control totals: Westgate invoices | Count | Total |
| --- | --- | --- |
| Records in (open invoices in the figures file) | 3 | 4699.53 |
| Rows out (invoices in this draft) | 1 | 3037.99 |
| Handled (reminder drafted) | 1 | 3037.99 |
| Not yet due, no action (INV-4266) | 1 | 720.54 |
| Needs a person (INV-4231) | 1 | 941.00 |

| Control totals: Westgate payments, week 44 | Count | Total |
| --- | --- | --- |
| Payments in | 1 | 2838.61 |
| Matched (one invoice number, exact amount) | 0 | 0.00 |
| Needs a person (PAY-9038) | 1 | 2838.61 |

**Left for a person**

1. **INV-4231**, 941.00, 9 days overdue (`figures.csv` row 13). It has also reached the 7-day friendly reminder, but the request was only for INV-4224. Ben to decide whether to remind Westgate about it too.
2. **PAY-9038**, 2838.61 (`payments-week-44.csv` row 37). Its reference names two invoices, INV-4197 and INV-4256, so it is not a match under the project rule. Rosa has decided to apply 1,395.69 to INV-4197 and 1,442.92 to INV-4256 (`rosas-decisions.md` line 13). `invoices.csv` rows 99 and 158 still show both as open with nothing paid, so someone needs to confirm the ledger is updated. None of this payment is for INV-4224.

**Files and date**

- Figures: `step-04-three-deliverables/work/claude/figures.csv`, **as of 2 November 2026**. The file states no date; this is due date plus days overdue, and every overdue row gives the same date.
- Also used: `invoices.csv`, `payments-week-44.csv`, `customers.csv`, the four files in `emails/` and `policies/credit-and-collections-policy.md` (all in `copperleaf/`), and `step-04-three-deliverables/start/rosas-decisions.md`.
- Stage: 15 days overdue is past day 7 and before day 21, so this is the friendly reminder (policy 5.1).

---

**Subject:** Payment reminder: invoice INV-4224

Dear Accounts Payable team,

This is a friendly reminder that invoice INV-4224 on your account (C019) is overdue.

| Invoice | Invoice date | Due date | Amount open | Days overdue at 2 November 2026 |
| --- | --- | --- | --- | --- |
| INV-4224 | 18 September 2026 | 18 October 2026 | 3037.99 | 15 |

Please pay this invoice, or let us know the date you expect to pay it. Please quote INV-4224 with your payment.

If you have already paid, or if you dispute any part of this invoice, please let us know.

Kind regards,

Ben, Credit Controller
Copperleaf Supply

---

## Fact-check list

Row numbers count the header as row 1. "Confirmed by me" is for the person checking.

| # | Figure or claim | Source | Confirmed by me |
| --- | --- | --- | --- |
| 1 | The customer is Westgate College Catering, account C019 | `customers.csv` row 20; `figures.csv` row 12 | |
| 2 | The contact role is Accounts payable | `customers.csv` row 20, `contact_role` | |
| 3 | INV-4224 invoice date, 18 September 2026 | `figures.csv` row 12, `invoice_date` 2026-09-18 | |
| 4 | INV-4224 due date, 18 October 2026 | `figures.csv` row 12, `due_date` 2026-10-18 | |
| 5 | INV-4224 amount open, 3037.99 | `figures.csv` row 12, `amount_open` | |
| 6 | INV-4224 is 15 days overdue | `figures.csv` row 12, `days_overdue`; 18 October to 2 November 2026 is 15 days | |
| 7 | The figures are as of 2 November 2026 | Worked out from `figures.csv`: `due_date` plus `days_overdue`, the same on every overdue row | |
| 8 | INV-4224 is overdue | Row 12 as above; policy Appendix B: "past the due date and not fully paid" | |
| 9 | A friendly reminder is the right stage | Policy 5.1: "7 \| Friendly reminder email \| Credit Controller" | |
| 10 | Ben is the Credit Controller | The request ("Ben here"); `AGENTS.md`: "**Ben** (credit controller)" | |

**Statements no source supports**

- None of the facts in the email. The requests to pay, give a payment date, quote the invoice number, and report a payment or dispute are Ben's practice, not policy.
- The files name no currency, so the email shows the amount without one. Add it before release if needed.

## Before release

- Policy 5.2: no approved template found. Rosa to check the wording.
- Check the ledger again for payments, credits and disputes. In the files there is no payment, credit or dispute for INV-4224, but the figures are as of 2 November 2026. If the reminder is released later, update the days overdue and check the stage again.
- If a contact's name is needed, Rosa adds it outside the AI tool. It never goes into the chat or project files.
- Only Rosa releases this message, herself and outside this tool.
