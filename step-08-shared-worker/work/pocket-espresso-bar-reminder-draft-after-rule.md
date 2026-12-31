| Control totals (Pocket Espresso Bar, C009) | Count | Total |
| --- | ---: | ---: |
| Records in: open invoices in `figures.csv` | 2 | 339.22 |
| Rows out: invoices in the draft's statement | 2 | 339.22 |
| Handled: chased by this second reminder | 1 | 129.15 |
| Needs a person | 1 | 210.07 |

**Needs a person**

| Item | Input row | Open amount | Days overdue | What the policy asks for | Who |
| --- | --- | ---: | ---: | --- | --- |
| INV-4196, due 2026-09-26 | `figures.csv` row 5: `INV-4196,C009,Pocket Espresso Bar,2026-08-27,2026-09-26,210.07,37,31-60` | 210.07 | 37 | Phone call to the customer's accounts contact (5.1) | Credit Controller |

# Draft second reminder: Pocket Espresso Bar

**DRAFT, NOT SENT.** Only Rosa, the Finance Manager, releases it, herself and outside this worker, after reading it.

Figures: `step-04-three-deliverables/work/claude/figures.csv`, as of Monday 2 November 2026.

Other files used: `copperleaf/customers.csv` (name and address), `copperleaf/policies/credit-and-collections-policy.md` version 4.0 (stage), and `copperleaf/invoices.csv` and `copperleaf/payments-week-44.csv` (only to check for a dispute or a payment).

## The email

**To:** accounts@pocketespressobar.example.com

**Subject:** Second reminder: invoice INV-4206, Pocket Espresso Bar (C009)

Hello,

This is a second reminder that invoice INV-4206, for 129.15, is overdue. It was due on 4 October 2026 and was 29 days overdue at 2 November 2026.

Please pay it, quoting the invoice number, or reply to tell us when you will.

**Open invoices on your account at 2 November 2026**

| Invoice | Invoice date | Due date | Amount open | Days overdue |
| --- | --- | --- | ---: | ---: |
| INV-4196 | 27 August 2026 | 26 September 2026 | 210.07 | 37 |
| INV-4206 | 4 September 2026 | 4 October 2026 | 129.15 | 29 |
| **Balance** | | | **339.22** | |

If you have already paid, please send us the payment details. If anything on either invoice looks wrong, please tell us the invoice number and the reason.

Kind regards,

Credit Controller
Copperleaf Supply

## Before Rosa releases it

- **Refresh the figures.** They stop at 2 November 2026. Check the ledger for later payments, credits and disputes (5.2). A later date also changes the days overdue and may change the stage.
- **Check that a first reminder went out.** No file I read records one.
- **Check the wording against the approved template.** Policy 5.2 requires one, and I found none in the repo.
- **Complete the statement.** Appendix B says a statement also lists payments and credits. This one lists open invoices only.

## Fact-check list (internal, not part of the email)

Row numbers count the header as row 1.

| # | Figure or claim | Exact source | Confirmed by me |
| ---: | --- | --- | --- |
| 1 | Customer is Pocket Espresso Bar, C009 | `customers.csv` row 10, `name` and `customer_id` | |
| 2 | Address accounts@pocketespressobar.example.com | `customers.csv` row 10, `contact_email` | |
| 3 | INV-4206 invoice date 4 September 2026 | `figures.csv` row 7, `invoice_date` 2026-09-04 | |
| 4 | INV-4206 due date 4 October 2026 | `figures.csv` row 7, `due_date` 2026-10-04 | |
| 5 | INV-4206 amount open 129.15 | `figures.csv` row 7, `amount_open` | |
| 6 | INV-4206 is 29 days overdue | `figures.csv` row 7, `days_overdue` | |
| 7 | INV-4196 invoice date 27 August 2026 | `figures.csv` row 5, `invoice_date` 2026-08-27 | |
| 8 | INV-4196 due date 26 September 2026 | `figures.csv` row 5, `due_date` 2026-09-26 | |
| 9 | INV-4196 amount open 210.07 | `figures.csv` row 5, `amount_open` | |
| 10 | INV-4196 is 37 days overdue | `figures.csv` row 5, `days_overdue` | |
| 11 | Balance 339.22 | `figures.csv` rows 5 and 7, `amount_open` added: 210.07 + 129.15 | |
| 12 | Figures are at 2 November 2026 | `figures.csv` rows 5 and 7: `due_date` plus `days_overdue` gives 2026-11-02 (the file has no date column) | |
| 13 | INV-4206 gets a second reminder with a statement | Policy 5.1: "\| 21 \| Second reminder, with a statement of the account \| Credit Controller \|" | |

**Statements that no source supports**

- "This is a second reminder" (also in the subject): the policy stage supports it, but no file shows that a first reminder was sent.
- The requests to pay or say when, to quote the invoice number, and to send payment details or queries: this is drafted wording, not from a template or a policy line.
