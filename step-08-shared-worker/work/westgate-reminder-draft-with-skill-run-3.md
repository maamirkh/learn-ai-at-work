| Control totals (Westgate College Catering, C019) | Count | Total |
| --- | ---: | ---: |
| Open invoices in | 3 | 4699.53 |
| Rows out | 3 | 4699.53 |
| Handled: reminder drafted (INV-4224) | 1 | 3037.99 |
| Handled: not yet due, no reminder (INV-4266) | 1 | 720.54 |
| Needs a person (INV-4231) | 1 | 941.00 |

| Control totals (Westgate payments, week 44) | Count | Total |
| --- | ---: | ---: |
| Payments in | 1 | 2838.61 |
| Rows out | 1 | 2838.61 |
| Matched | 0 | 0.00 |
| Needs a person (PAY-9038) | 1 | 2838.61 |

**Items for a person**

| Item | Amount | Input rows | What to decide |
| --- | ---: | --- | --- |
| INV-4231 | 941.00 | `figures.csv` line 13 | It is 9 days overdue, so it is also at the friendly reminder stage. Ben asked for INV-4224 only, so it is not in the email. Ben to decide whether to chase it too. |
| PAY-9038 | 2838.61 | `payments-week-44.csv` line 37; `invoices.csv` lines 99 and 158; `04-westgate-remittance.md` lines 8 to 11 | The reference names two invoices (INV-4256 and INV-4197), so it isn't a match under the project rule. Rosa has already decided to apply it to those two (`rosas-decisions.md` line 13), but `invoices.csv` still shows both as Open with nothing paid. Confirm the ledger is updated. None of it is for INV-4224. |

# DRAFT, NOT SENT: Westgate College Catering, INV-4224

- **Stage:** friendly reminder. 15 days overdue is past the 7-day stage and before the 21-day stage (policy 5.1).
- **Figures from:** `step-04-three-deliverables/work/claude/figures.csv`, as of 2 November 2026. The file has no date in it. Due date plus days overdue gives 2 November 2026 on every row.
- **Other files used:** `copperleaf/customers.csv`, `copperleaf/invoices.csv`, `copperleaf/payments-week-44.csv`, `copperleaf/emails/`, `copperleaf/policies/credit-and-collections-policy.md`, `step-04-three-deliverables/start/rosas-decisions.md`.
- **Release:** only Rosa, after reading it, herself and outside this tool.

## The email

**To:** accounts@westgatecollegecatering.example.com

**Subject:** Friendly reminder: invoice INV-4224

Dear Accounts Payable team,

This is a friendly reminder that invoice INV-4224 on your account C019 is past its due date.

- Invoice number: INV-4224
- Amount open: 3037.99
- Due date: 2026-10-18
- Days overdue: 15, as of 2 November 2026

Please could you pay this invoice, or let us know the date you expect to pay it?

If you have already paid, or if you dispute the invoice, please tell us so that we can look into it.

Kind regards,

Ben, Credit Controller
Copperleaf Supply

*(End of the email.)*

## Fact-check list

| Figure or claim | Source | Confirmed by me |
| --- | --- | --- |
| The customer is Westgate College Catering, account C019 | `figures.csv` line 12; `customers.csv` line 20 | |
| Email address accounts@westgatecollegecatering.example.com | `customers.csv` line 20, `contact_email` | |
| Greeting to the Accounts Payable team | `customers.csv` line 20, `contact_role`: "Accounts payable" | |
| Invoice number INV-4224 | `figures.csv` line 12, `invoice_no` | |
| Amount open 3037.99 | `figures.csv` line 12, `amount_open` | |
| Due date 2026-10-18 | `figures.csv` line 12, `due_date` | |
| Days overdue 15 | `figures.csv` line 12, `days_overdue` | |
| As of 2 November 2026 | Worked out from `figures.csv`: `due_date` plus `days_overdue`, the same on every row | |
| The invoice is past its due date | Policy Appendix B: "**Overdue:** past the due date and not fully paid."; `figures.csv` line 12 | |
| A friendly reminder is the right stage | Policy 5.1: "\| 7 \| Friendly reminder email \| Credit Controller \|" | |
| INV-4224 may be chased | Policy 5.2: "A reminder is never sent for an invoice that has been paid, credited or disputed."; `invoices.csv` line 126 shows it Open with 0.00 paid | |
| Ben is the Credit Controller | Ben's request names him; policy 5.1 gives this reminder to the Credit Controller | |

**Statements no source supports**

- That INV-4224 is still unpaid today. The files show nothing after 2 November 2026.
- That no payment, credit or dispute exists for INV-4224. None was found in `invoices.csv`, `payments-week-44.csv` or `copperleaf/emails/`, but the payments file covers one week only.
- The currency. The files give amounts without one, so the email does too.

## Before release

- Policy 5.2: no approved template found. Rosa to check the wording.
- Check the ledger again for payments, credits and disputes. If the email goes out later than 2 November 2026, the days overdue will be out of date and the stage may have changed.
- If a contact's name is needed, Rosa adds it outside the AI tool. It never goes into the chat or project files.
