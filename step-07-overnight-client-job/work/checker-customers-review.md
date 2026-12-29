| Control totals | Count | Total |
| --- | ---: | ---: |
| Records in: every row of `figures.csv` | 40 | 36878.25 |
| Rows out: rows with `days_overdue` of 1 or more, grouped by customer | 16 | 18849.70 |
| Handled: customer totals that agree with the index | 9 | 18849.70 |
| Needs a person: customer totals that differ | 0 | 0.00 |

**Left for a person by this check:** none.

# Check of the overdue totals by customer

Checked on 28 December 2026 with the work-checker skill. The numbers come from the code report listed below (no AI in it, saved unedited). The leads in part 2 are Claude's reading: check each quote yourself before you act on it.

**What I checked:** `step-04-three-deliverables/work/claude/figures.csv`, keeping only rows with `days_overdue` of 1 or more, totalled by customer, as of 2 November 2026. The file has no `customer_name` column, so I grouped by `customer`, which holds the names.
**How the files reached the code:** run in your folder, with the copy of the skill in `skills/work-checker/`. The skill's self-test ran first, and every test passed.

## 1. What the code found

| Report | Exceptions |
| --- | --- |
| [`work/checker-customers.md`](checker-customers.md) | 0 |

The report lists 9 customers, and the folder holds 9 statement files. I also compared the 9 totals with the "Balance overdue" column of the index's Customers table (table 3): all 9 names and amounts agreed. That run was not saved as a report.

## 2. Claude's review: leads to check yourself

- [ ] **Brickyard's overdue total is all in dispute.** Quote: "INV-4199,C004,Brickyard Bistro,2026-08-31,2026-09-30,1084.06,33,disputed" (`figures.csv`, row 6). Policy 6.2: "Reminders stop for a disputed invoice until the dispute is settled." Check: `C004-brickyard-bistro.md` shows it "in dispute" and has no reminder.
- [ ] **These are overdue totals, not balances.** The policy's Appendix B: "**Balance:** everything a customer owes, due or not yet due." So a statement's balance can be higher than the total here, such as Riverside Deli's "| **Balance** | **1144.43** |" (`C010-riverside-deli.md`, line 22), against 495.46 overdue.
- [ ] **Harbourline has written to you, and the run couldn't see it.** Quote: "On 29 October they asked for a possible two-part payment plan and for deliveries to continue." (`step-05-behind-the-screen/work/harbourline-reminder-draft.md`, line 64). The brief left the emails out. Check: read `copperleaf/emails/01-harbourline-payment-delay.md` before the hold or the final notice goes ahead.

## 3. Not checked

- The balances in the statements, apart from quoting Riverside's. Harbourline's is move 4.
- Whether each statement file lists the right invoices. The check covers the index and the number of files.

## 4. Your decisions

- [ ] Whether there is one statement for every customer in the report, and no more. Open the folder and compare the names.
- [ ] What to do about Harbourline's request, with Rosa.

**Files used:** `step-04-three-deliverables/work/claude/figures.csv` (figures as of 2 November 2026), `statement-pack/index.md`, `C004-brickyard-bistro.md`, `C010-riverside-deli.md`, `step-05-behind-the-screen/work/harbourline-reminder-draft.md` and `copperleaf/policies/credit-and-collections-policy.md`, version 4.0.
