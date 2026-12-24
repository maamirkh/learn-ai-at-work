| Control totals (Harbourline, C001) | Count | Total |
| --- | --- | --- |
| Records in: open invoices in `figures.csv` | 5 | 10,211.79 |
| Rows out: invoices in the draft's statement | 5 | 10,211.79 |
| Handled by this draft | 2 | 5,098.13 |
| Needs a person | 3 | 5,113.66 |

**Needs a person** (the draft lists these invoices, but policy 5.1 asks for more than a reminder email):

| Input row | Open amount | Days overdue | What the policy asks for | Who |
| --- | --- | --- | --- | --- |
| INV-4141, due 2026-08-22 | 1,414.76 | 72 | Account on hold (4.1, 5.1) | Credit Controller proposes, Finance Manager approves, Owner told the same day (4.3) |
| INV-4161, due 2026-09-05 | 1,115.12 | 58 | Final notice (5.1) | Finance Manager signs and sends (section 11) |
| INV-4193, due 2026-09-25 | 2,583.78 | 38 | Phone call to the accounts contact (5.1) | Credit Controller |

**Handled by this draft:** INV-4207 (2,852.39, 29 days) is at the second reminder, with a statement (5.1). INV-4238 (2,245.74, 5 days) has not reached the first reminder at 7 days, so it is in the statement only and the email does not chase it.

# Draft reminder: Harbourline Hotels Group

**DRAFT, NOT SENT.** A person checks and sends every customer message (5.3).

## The email

**To:** accounts@harbourlinehotelsgroup.example.com

**Subject:** Second reminder: overdue invoices, Harbourline Hotels Group (C001)

Hello,

Thank you for your email of 29 October explaining the delay while you move to your new finance system.

Our records at 2 November 2026 show four invoices that remain unpaid and need your attention, totalling 7,966.05:

| Invoice | Invoice date | Due date | Amount open | Days overdue |
| --- | --- | --- | --- | --- |
| INV-4141 | 23 July 2026 | 22 August 2026 | 1,414.76 | 72 |
| INV-4161 | 6 August 2026 | 5 September 2026 | 1,115.12 | 58 |
| INV-4193 | 26 August 2026 | 25 September 2026 | 2,583.78 | 38 |
| INV-4207 | 4 September 2026 | 4 October 2026 | 2,852.39 | 29 |

Please pay these invoices, or reply with the date on which each one will be paid. Please quote the invoice number with each payment so that we can match it correctly.

**Statement of your account at 2 November 2026**

| | Amount |
| --- | --- |
| The four invoices above | 7,966.05 |
| INV-4238, invoice date 28 September 2026, due 28 October 2026 | 2,245.74 |
| **Balance** | **10,211.79** |

We have noted your request about a payment plan and your deliveries. Our finance team will reply to you on both separately.

If you have already paid any of these invoices, please send us the payment details. If you have a query about one, please tell us the invoice number and the reason.

Kind regards,

Credit Controller
Copperleaf Supply

## Before anyone sends it

- **Refresh the figures.** They are as of 2 November 2026. Check the ledger for later payments, credits and disputes (5.2), then update the amounts, days and stages.
- **Use the approved template.** Policy 5.2 requires one, and there is none in this repo. The wording above is new.
- **Decide on the customer's requests.** On 29 October they asked for a possible two-part payment plan and for deliveries to continue. The draft agrees to neither, and it does not mention a hold.

## Sources

- Figures: `step-04-three-deliverables/work/claude/figures.csv`, as of 2 November 2026. Totals are added up from its rows.
- Email address: `copperleaf/customers.csv`.
- Rules: `copperleaf/policies/credit-and-collections-policy.md`, version 4.0.
- Customer's last email: `copperleaf/emails/01-harbourline-payment-delay.md`.
