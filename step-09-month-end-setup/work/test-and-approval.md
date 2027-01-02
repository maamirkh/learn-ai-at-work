# Step 09 log

The tests this step asks for, in order. When you type `Log:` in your Step 09 thread, Claude fills in **How I checked** from your words and asks you for the **Result**. Claude never writes a result for you. A test this list doesn't name gets a new row at the bottom; a ➕ row you skip stays empty.

| Test | How I checked | Result |
| --- | --- | --- |
| 2. The two files the job needs | Compared the corrections table with `rosas-decisions.md`; the five payments she put on hold are not in it | Where less money came in than the invoice, the rest is the open amount. Where more came in than the invoice, the extra is unallocated. Westgate's remittance email is the reference. |
| 5. Test 1: the roll-forward ties to step 04 | Took the figures from `october-report.md` and worked out two sums on a calculator: open before minus applied, and applied plus unallocated. Compared the first with my step 04 total | Open before minus applied came to 36,878.25, which is exactly right. Applied plus unallocated came to 31,367.91 |
| 5. Test 2: the bands and the disputed total | Compared the "Total open by age" table in `october-report.md` with the first row of step 04's `my-checks.md` | All these figures match: not yet due 24, 18,028.55; 1-30 11, 12,441.91; 31-60 3, 3,908.97; 61-90 1, 1,414.76; over 90 0, 0.00; disputed (not in a band) 1, 1,084.06 |
| 5. Test 3: the hold list, at its edges | Sorted `figures.csv` by `days_overdue` and read the top two invoices; worked out 10 percent over The Lantern Room's limit of 7,000; searched the policy for the 4.1 line the report quotes | The oldest invoice is 72 days overdue, so a hold applies. The second is 58 days overdue, so no hold yet. A hold starts as soon as day 61 begins. For The Lantern Room it is from 7700. The policy says: "any invoice is more than 60 days overdue, or the balance is more than 10 percent over the credit limit" |
| 6. Riverside Deli fixed by hand, then run again | Added the PAY-9037 row to `corrections.csv` (INV-4220, 495.46, confirmed by Ben by phone), ran the script again, and compared run 1 with run 2, with a calculator for open now and the 1-30 band | Applied went up and unallocated went down. Open now: 495.46 less. 1-30 band: 495.46 less, with 11 invoices in the first run and 10 in the second. No difference in disputed |
| 7. The skill added to the project | Saved the skill, asked in the main chat for a fresh thread to run the month-end report for 2026-11-02 without naming the skill, compared its figures with run 2, and asked the thread which skill it used | The skill ran properly in the new thread. The figures in the file match run 2, nothing is different. The thread said it used the copperleaf-month-end skill, and only that one |

## Approval

Approval: Copperleaf month-end setup

Files, all in `step-09-month-end-setup/work/month-end/`:

- `instructions.md`
- `skill/copperleaf-month-end/SKILL.md`
- `build_report.py`
- `corrections.csv` (5 rows)

Evidence: every test in the table above passed.

Approved by: Rosa, Finance Manager, on 31 December 2026

Scope: making the month-end report only. It sends nothing. Any change to these files needs the tests again and a new approval.
