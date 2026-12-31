| Control totals (Westgate College Catering, C019) | Count | Total |
| --- | --- | --- |
| Records in: open invoices in `figures.csv` | 3 | 4,699.53 |
| Rows out: invoices in the draft email | 1 | 3,037.99 |
| Handled by this draft | 1 | 3,037.99 |
| Needs a person | 1 | 941.00 |
| No action: not yet due | 1 | 720.54 |

**Needs a person**

| Input row (`figures.csv`) | Open amount | Due date | Days overdue | What to decide |
| --- | --- | --- | --- | --- |
| Line 13, INV-4231 | 941.00 | 2026-10-24 | 9 | It is also past the 7-day friendly reminder (5.1). Ben asked for INV-4224 only, so the email leaves it out. Ben decides whether to add it. |

**No action:** line 22, INV-4266 (720.54), is not due until 2026-11-15.

# Draft reminder: Westgate College Catering, INV-4224

**DRAFT, NOT SENT.** Only Rosa, the Finance Manager, releases it, after reading it.

Figures are as of **2 November 2026**, from `step-04-three-deliverables/work/claude/figures.csv`.

## The email

**To:** accounts@westgatecollegecatering.example.com

**Subject:** Friendly reminder: invoice INV-4224, due 18 October 2026

Hello,

This is a friendly reminder that invoice INV-4224 is now past its due date. Our records at 2 November 2026 show it as unpaid:

| Invoice | Invoice date | Due date | Amount open | Days overdue |
| --- | --- | --- | --- | --- |
| INV-4224 | 18 September 2026 | 18 October 2026 | 3,037.99 | 15 |

Please arrange payment, or reply with the date we can expect it. Please quote INV-4224 with your payment so that we can match it correctly.

If you have already paid, thank you, and please send us the payment details. If there is a problem with this invoice, please reply and tell us what it is.

Kind regards,

Ben
Credit Controller
Copperleaf Supply

## Before Rosa releases it

- **Refresh the figures.** They are as of 2 November 2026. Check the ledger for later payments, credits or disputes (5.2). If the invoice is still open at a later date, update the days overdue and check the stage again: from 21 days this email is the wrong one (5.1).
- **Check the template.** Policy 5.2 requires an approved template and I found none in the Copperleaf files, so this wording is new.

## Why a friendly reminder

INV-4224 was 15 days overdue, which is past the 7-day friendly reminder and before the 21-day second reminder (5.1). The ledger shows it as Open, not Disputed. Westgate's payment of 29 October (PAY-9038, 2,838.61) was for INV-4197 and INV-4256, not this invoice.

## Fact-check list

Paths: **figures** is `step-04-three-deliverables/work/claude/figures.csv`, **policy** is `copperleaf/policies/credit-and-collections-policy.md` (version 4.0). Line numbers count the header as line 1.

| # | Figure or claim in the email | Exact source | Confirmed by me |
| --- | --- | --- | --- |
| 1 | The email address is accounts@westgatecollegecatering.example.com | `copperleaf/customers.csv`, line 20 (C019), `contact_email` | |
| 2 | INV-4224 belongs to Westgate College Catering | figures, line 12, `customer_id` C019 and `customer` | |
| 3 | Invoice date 18 September 2026 | figures, line 12, `invoice_date` 2026-09-18 | |
| 4 | Due date 18 October 2026 | figures, line 12, `due_date` 2026-10-18. Policy 2.1: "Our standard payment terms are **30 days from the invoice date**." | |
| 5 | Amount open 3,037.99 | figures, line 12, `amount_open` 3037.99 | |
| 6 | 15 days overdue at 2 November 2026 | figures, line 12, `days_overdue` 15 | |
| 7 | It is unpaid | figures, line 12 (listed as open). `copperleaf/invoices.csv`, line 126: `amount_paid` 0.00, `status` Open | |
| 8 | A friendly reminder is the right stage | Policy 5.1: "7 \| Friendly reminder email \| Credit Controller" | |
| 9 | Ben is the Credit Controller | `copperleaf/README.md`, line 15: "Ben \| Credit Controller" | |

**Statements no source supports**

- "Please quote INV-4224 with your payment so that we can match it correctly." No policy section asks customers to do this.
- The requests to reply with a payment date, to send payment details if already paid, and to report a problem. These are ordinary courtesy wording, not policy.

## Other files used

- `copperleaf/emails/04-westgate-remittance.md`, `copperleaf/payments-week-44.csv` (line 37) and `step-04-three-deliverables/start/rosas-decisions.md`: what the 29 October payment was for.
