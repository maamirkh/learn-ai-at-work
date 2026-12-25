| Control totals (rows of `figures.csv`) | Count | Total |
| --- | ---: | ---: |
| Records in | 40 | 36,878.25 |
| Rows out (counted in the summary) | 40 | 36,878.25 |
| Handled (no open question rests on them) | 39 | 35,463.49 |
| Needs a person | 1 | 1,414.76 |

**Left for a person:** whether Harbourline Hotels Group's hold is approved. It rests on `figures.csv`, line 2, "INV-4141,C001,Harbourline Hotels Group,2026-07-23,2026-08-22,1414.76,72,61-90".

# Fact-check of bank-summary.md

Figures are as of 2 November 2026. "Summary line" is the line number in `bank-summary.md`. Only the person checking fills in "Confirmed by me".

**Files used:** `step-04-three-deliverables/work/claude/figures.csv`, `copperleaf/customers.csv`, `copperleaf/policies/credit-and-collections-policy.md` (version 4.0), `step-04-three-deliverables/start/rosas-decisions.md` and, for the currency only, `copperleaf/README.md`.

## Figures and facts (25 lines)

| No. | Summary line | Figure or fact | Exactly where it comes from | Confirmed by me |
| --- | ---: | --- | --- | --- |
| F1 | 3 | As of Monday 2 November 2026 | `figures.csv`: `days_overdue` is counted to this date. Example: line 2, "INV-4141,C001,Harbourline Hotels Group,2026-07-23,2026-08-22,1414.76,72,61-90" (22 August 2026 plus 72 days) | Adding 72 days to the due date of INV-4141 gives 02 Nov 2026 |
| F2 | 5 and 17 | Total owed: 36,878.25 | `figures.csv`: sum of `amount_open`, all 40 rows | my-checks.md: I checked this file, the figures match |
| F3 | 5 and 14 | Total overdue: 17,765.64 | `figures.csv`: sum of `amount_open`, bands 1-30, 31-60 and 61-90 (15 rows) | my-checks.md: I checked this file, the figures match |
| F4 | 5 | One disputed invoice of 1,084.06, also past its due date | `figures.csv`: line 6, "INV-4199,C004,Brickyard Bistro,2026-08-31,2026-09-30,1084.06,33,disputed" | The amount of INV-4199 is 1084.06, and its due date is before 2 Nov 2026 |
| F5 | 11 | 1 to 30 days overdue, all customers: 12,441.91 | `figures.csv`: band 1-30 (11 rows) | my-checks.md: I checked this file, the figures match |
| F6 | 11 | 1 to 30 days overdue, Harbourline: 5,098.13 | `figures.csv`: C001 rows in band 1-30: INV-4207 (2852.39), INV-4238 (2245.74) | These all match figures.csv, I checked them myself |
| F7 | 12 | 31 to 60 days overdue, all customers: 3,908.97 | `figures.csv`: band 31-60 (3 rows) | my-checks.md: I checked this file, the figures match |
| F8 | 12 | 31 to 60 days overdue, Harbourline: 3,698.90 | `figures.csv`: C001 rows in band 31-60: INV-4161 (1115.12), INV-4193 (2583.78) | These all match figures.csv, I checked them myself |
| F9 | 13 | 61 to 90 days overdue, all customers: 1,414.76 | `figures.csv`: band 61-90 (1 row) | my-checks.md: I checked this file, the figures match |
| F10 | 13 | 61 to 90 days overdue, Harbourline: 1,414.76 | `figures.csv`: C001 rows in band 61-90: INV-4141 (1414.76) | These all match figures.csv, I checked them myself |
| F11 | 14 | Total overdue, Harbourline: 10,211.79 | `figures.csv`: C001 rows in bands 1-30, 31-60 and 61-90 (5 rows) | These all match figures.csv, I checked them myself |
| F12 | 15 | Not yet due, all customers: 18,028.55 | `figures.csv`: band not yet due (24 rows) | my-checks.md: I checked this file, the figures match |
| F13 | 15 | Not yet due, Harbourline: 0.00 | `figures.csv`: no C001 row has the band not yet due | These all match figures.csv, I checked them myself |
| F14 | 16 | Disputed, all customers: 1,084.06 | `figures.csv`: band disputed (1 row, INV-4199) | my-checks.md: I checked this file, the figures match |
| F15 | 16 | Disputed, Harbourline: 0.00 | `figures.csv`: no C001 row has the band disputed | These all match figures.csv, I checked them myself |
| F16 | 17 | Total owed, Harbourline: 10,211.79 | `figures.csv`: all C001 rows (5 rows) | These all match figures.csv, I checked them myself |
| F17 | 19 | Nothing is more than 90 days overdue | `figures.csv`: the highest `days_overdue` is 72 (INV-4141) | The largest number in days_overdue is 72 |
| F18 | 19 | The disputed amount is one invoice, 33 days past its due date | `figures.csv`: line 6, "INV-4199,C004,Brickyard Bistro,2026-08-31,2026-09-30,1084.06,33,disputed" | There is 1 disputed invoice, and it is 33 days overdue |
| F19 | 19 | It is shown separately and not counted in the overdue total | `figures.csv`: INV-4199 has the band disputed, so it is in none of the three overdue bands | In the summary, the three overdue bands total 17765.64, and the disputed amount is not included in it |
| F20 | 19 | Payments not yet matched to an invoice are not deducted | `rosas-decisions.md`, lines 12, 17 and 18: "Hold the extra 120.00 as unallocated (policy 8.1)."; "**PAY-9037** (Riverside Deli): until Ben confirms with the customer what it pays."; "**PAY-9039**, **PAY-9040**, **PAY-9041** and **PAY-9042**: until the customer is contacted (policy 8.2)." In `figures.csv`, INV-4220 (Riverside Deli) is still open: line 10, "INV-4220,C010,Riverside Deli,2026-09-16,2026-10-16,495.46,17,1-30" | Line 12: **PAY-9036** (Station Square Kiosks, 401.05): apply 281.05 to INV-4242. Hold the extra 120.00 as unallocated (policy 8.1)., - **PAY-9037** (Riverside Deli): until Ben confirms with the customer what it pays. - **PAY-9039**, **PAY-9040**, **PAY-9041** and **PAY-9042**: until the customer is contacted (policy 8.2). |
| F21 | 23 | Harbourline Hotels Group owes the most: 10,211.79 | `figures.csv`: C001 rows add up to 10,211.79; the next highest customer is The Lantern Room (C015), 6,484.91 | These all match figures.csv, I checked them myself |
| F22 | 23 | Credit limit of 25,000 | `customers.csv`, line 2: "C001,Harbourline Hotels Group,Hotel group,25000" | Harbourline is in customers.csv, the credit limit is 25000, the account status is Active-under review |
| F23 | 23 | All of it is overdue | `figures.csv`: all 5 C001 rows are in bands 1-30, 31-60 or 61-90 | These all match figures.csv, I checked them myself |
| F24 | 23 | The only customer with an invoice more than 60 days overdue: 1,414.76, at 72 days | `figures.csv`: only one row has `days_overdue` over 60: line 2, "INV-4141,C001,Harbourline Hotels Group,2026-07-23,2026-08-22,1414.76,72,61-90" | These all match figures.csv, I checked them myself |
| F25 | 5 | All amounts are in US dollars (USD) | No file names a currency. `copperleaf/README.md`, line 222: "Amounts have no currency symbol. Treat them as Copperleaf's local currency, whatever yours is." USD is your decision of 25 December 2026 | accepted currency USD |

## Policy claims (16 lines)

| No. | Summary line | Claim | Exactly where it comes from | Confirmed by me |
| --- | ---: | --- | --- | --- |
| P1 | 5 | Overdue means past the due date and not fully paid | Appendix B: line 148, "**Overdue:** past the due date and not fully paid." | Every quote is in the policy, I have checked |
| P2 | 5 | Standard payment terms are 30 days from the invoice date | Section 2.1: line 25, "Our standard payment terms are **30 days from the invoice date**." | Every quote is in the policy, I have checked |
| P3 | 19 | Reminders stop on a disputed invoice until the dispute is settled | Section 6.2: line 78, "Reminders stop for a disputed invoice until the dispute is settled." | Every quote is in the policy, I have checked |
| P4 | 23 | A hold is due under section 4.1 | Section 4.1: line 47, "An account is placed **on hold** when either:"; line 49, "any invoice is more than **60 days overdue**". The invoice is INV-4141, at 72 days (`figures.csv`, line 2) | Every quote is in the policy, I have checked |
| P5 | 27 | counted in days after the due date | Section 5.1: line 60, "Overdue invoices are chased on this schedule, counted in days after the due date:" | Every quote is in the policy, I have checked |
| P6 | 27 | a friendly reminder email at 7 days | Section 5.1: line 64, "Friendly reminder email" (row 7 of the schedule) | Every quote is in the policy, I have checked |
| P7 | 27 | a second reminder, with a statement of the account, at 21 | Section 5.1: line 65, "Second reminder, with a statement of the account" (row 21 of the schedule) | Every quote is in the policy, I have checked |
| P8 | 27 | a phone call to the customer's accounts contact at 35 | Section 5.1: line 66, "Phone call to the customer's accounts contact" (row 35 of the schedule) | Every quote is in the policy, I have checked |
| P9 | 27 | a final notice, signed by the Finance Manager, at 45 | Section 5.1: line 67, "Final notice, signed by the Finance Manager" (row 45 of the schedule) | Every quote is in the policy, I have checked |
| P10 | 27 | the account placed on hold, under the rules below, at 60 | Section 5.1: line 68, "Account placed on hold (section 4)" (row 60 of the schedule) | Every quote is in the policy, I have checked |
| P11 | 29 | an account is placed on hold when any invoice is more than 60 days overdue | Section 4.1: line 47, "An account is placed **on hold** when either:"; line 49, "any invoice is more than **60 days overdue**, or" | Every quote is in the policy, I have checked |
| P12 | 29 | or when the balance is more than 10 percent over the credit limit | Section 4.1: line 50, "the balance is more than **10 percent over** the credit limit." | Every quote is in the policy, I have checked |
| P13 | 29 | While an account is on hold, no new orders are delivered on credit | Section 4.2: line 52, "While an account is on hold, no new orders are delivered on credit." | Every quote is in the policy, I have checked |
| P14 | 29 | The Credit Controller proposes a hold and the Finance Manager approves it | Section 4.3: line 54, "The Credit Controller proposes a hold. The Finance Manager approves it." | Every quote is in the policy, I have checked |
| P15 | 29 | If the customer's credit limit is above 10,000, the Owner is told the same day | Section 4.3: line 54, "For a customer whose limit is above 10,000, the Owner is told the same day." | Every quote is in the policy, I have checked |
| P16 | 33 | The policy is version 4.0 | Policy header, line 5: Version 4.0; line 9: Effective from 1 March 2026 | Every quote is in the policy, I have checked |

## Sentences with no line

One: "Approval is not confirmed." (summary line 23). No source file says whether the hold has been approved. The wording is what you asked for on 24 December 2026. To confirm it, ask Rosa.

Headings, table labels and the Sources line's list of files aren't claims, so they have no line.

## Rules in sections 4 and 5 that the summary leaves out

| Section | Exact line in the policy | Matters to the bank? (your decision) |
| --- | --- | --- |
| 4.4 | Line 56: "Only the Finance Manager may lift a hold, and only when the cause in 4.1 has been cleared or a written payment plan has been agreed." | Leave out the 4.4 and 5 rules |
| 5.2 | Line 70: "Reminders are drafted from the approved templates and checked against the ledger before they are sent." | Leave out the 4.4 and 5 rules |
| 5.2 | Line 70: "A reminder is never sent for an invoice that has been paid, credited or disputed." | Leave out the 4.4 and 5 rules |
| 5.3 | Line 72: "No reminder may be sent by any tool automatically. A person reads and sends every customer message." | Leave out the 4.4 and 5 rules |
| 5.1, "Who" column | Lines 64 to 66: "Credit Controller" does the 7, 21 and 35 day steps. Lines 67 and 68: "Finance Manager" does the 45 and 60 day steps. The summary names a person only for the 45 day notice. | Leave out the 4.4 and 5 rules |

Checked by: Muhammad Amir, Date 25 Dec 2026

## Rule test: before and after

- **Before (`bank-note.md`):** the note had no fact-check list, only the names of the files. I would have had to find the source of every figure myself.
- **After (`bank-note-2.md`):** the note came with its own fact-check list: 11 lines, each with its exact source, and an empty "Confirmed by me" column.
