# Claude's review of checker-report.md: leads to check yourself

Checked on 2026-12-31 with the work-checker skill. The numbers come from the code reports listed below (no AI in them, saved unedited). The leads in part 2 are Claude's reading: check each quote yourself before you act on it.

**What I checked:** `month-end/october-report.md` (the first run, before the Riverside Deli correction) against `step-04-three-deliverables/work/claude/figures.csv`, `copperleaf/payments-week-44.csv` and `copperleaf/customers.csv`, as of 2 November 2026.
**How the files reached the code:** run in your folder. The checker's self-test passed first.
**Keep in mind:** Claude also wrote the script that made this report, so this review is not an independent opinion. The code reports and your own checks are what count.

## 1. What the code found

| Report | Exceptions |
| --- | --- |
| [`work/checker-report.md`](checker-report.md) | 11 |
| [`work/checker-customers.md`](checker-customers.md) | 0 |

The code placed the total open, payments in, every band that holds an invoice, and the disputed total. "Not found" means that no one file holds the figure, not that it is wrong. The 11, by likely cause:

- [ ] **65,832.94, 28,954.69 and 2,413.22** (open before, applied, unallocated). Likely because each is worked out from more than one file. Check: the two sums of the roll-forward, which are your test 1.
- [ ] **25,784.54 and 3,170.15** (the two parts of applied). Likely because the script splits applied into exact matches and confirmed ones. Check: the two add up to applied, and the second is the total of the `amount` column in `month-end/corrections.csv`.
- [ ] **120.00.** Likely the rest of PAY-9036. Check: "Hold the extra 120.00 as unallocated" (`step-04-three-deliverables/start/rosas-decisions.md`, line 12).
- [ ] **0.00.** Likely the "over 90" band, which holds no invoice.
- [ ] **10,211.79, 6,484.91, 4,699.53 and 2,417.84** (customer balances). Likely because the checker doesn't add up by customer when a file has many customers. Check: the same four customers in `checker-customers.md`.

## 2. Claude's review: leads to check yourself

- [ ] **The hold at its edge.** The policy says "any invoice is more than **60 days overdue**" (`copperleaf/policies/credit-and-collections-policy.md`, line 49). The report names one invoice over 60 days and the oldest one that isn't. Check: both, by sorting `figures.csv` by `days_overdue`.
- [ ] **The limit at its edge.** The policy says "the balance is more than **10 percent over** the credit limit" (line 50). Check: the highest share the report names against that line.
- [ ] **A payment that a person may still place.** "PAY-9037 | 28 | Riverside Deli | OCT STATEMENT" is unallocated in the report. Rosa holds it "until Ben confirms with the customer what it pays" (`rosas-decisions.md`).

## 3. Not checked

- Counts, days overdue and percentages in the report: this command reads only amounts with two decimals.

## 4. Your decisions

- [ ] Whether the roll-forward, the bands and the hold list pass. Log each in `work/test-and-approval.md`.
