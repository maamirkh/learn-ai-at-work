# Claude's review of checker-figures.md: leads to check yourself

Checked on 2026-12-22 with the work-checker skill. The numbers come from `checker-figures.md` (code, no AI, saved unedited). The leads in part 2 are Claude's reading: check each quote yourself before you act on it.

**What I checked:** `claude/figures.csv`, the total of `amount_open` by `age_band`, with duplicates checked on `invoice_no`. No filters.
**How the files reached the code:** run in your folder. The checker's self-test passed first.
**Keep in mind:** Claude also made `figures.csv`, so this review is not an independent opinion. The code report and your own checks are what count.

## 1. What the code found

| Report | Exceptions |
| --- | --- |
| [`work/checker-figures.md`](checker-figures.md) | 0 |

40 rows, 40 distinct `invoice_no` values, and a sum of `amount_open` of 36,878.25. The report has no "over 90" line because no row carries that band.

## 2. Claude's review: leads to check yourself

- [ ] **The part payment.** Rosa's file says "50.50 stays open on INV-4247" (`start/rosas-decisions.md`, line 11). The row reads "INV-4247,C016,Bluebell Tea House,2026-10-05,2026-11-04,50.50,-2,not yet due" (`claude/figures.csv`, line 18). Check: the two amounts agree.
- [ ] **Invoices that should be gone.** Rosa's file applies "281.05 to INV-4242" (line 12) and "1,395.69 to INV-4197 and 1,442.92 to INV-4256" (line 13). I searched `claude/figures.csv` for all three numbers and found none of them. Check: search for each one yourself.
- [ ] **The disputed invoice is in the total.** "INV-4199,C004,Brickyard Bistro,2026-08-31,2026-09-30,1084.06,33,disputed" (`claude/figures.csv`, line 6) has its own line, but the 36,878.25 includes it. Check: any deliverable that gives an overdue total says whether the dispute is in or out.
- [ ] **An open invoice that a held payment may pay.** "INV-4220,C010,Riverside Deli,2026-09-16,2026-10-16,495.46,17,1-30" (`claude/figures.csv`, line 10). The held payment reads "PAY-9037,2026-10-28,Riverside Deli,495.46,OCT STATEMENT" (`copperleaf/payments-week-44.csv`, line 28). Rosa holds it "until Ben confirms with the customer what it pays". Check: is this worth a note wherever Riverside Deli is shown as overdue?

## 3. Not checked

- Whether each `amount_open` agrees with `copperleaf/invoices.csv` after the payments. This report reads only `figures.csv`: it can't show an invoice that is missing or a payment applied wrongly.
- Whether applied plus unallocated equals last week's payments. Compare Claude's figures with your step 03 control total in `checker-payments.md`.

## 4. Your decisions

- [ ] Whether the totals here equal the ones Claude gave you: the open total, each band and the disputed line. Log it in `my-checks.md` (type `Log:`).
- [ ] Whether the edges (INV-4197, INV-4247, INV-4199) are right. Log it too.
