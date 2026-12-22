# Claude's review of checker-allocations.md: leads to check yourself

Reviewed on 2026-12-21 with the work-checker skill. The numbers come from `checker-allocations.md` (code, saved unedited). The leads below are Claude's reading. Check each quote with Ctrl+F before you act on it.

**Files used:** the copies in your folder, as listed in `checker-allocations.md`.

## 1. What the code found

- **Exception (1):** "INV-4256 + INV-4197 isn't in the invoices file". This is the PAY-9038 row. Its `invoice_no` holds two invoice numbers joined with "+", which the checker reads as one unknown invoice. It is the same issue as lead 1 below, not a new error in the invoices file.
- Payments in the payments file: 42, totalling 31,367.91 (code). Matches file: 25,784.54 applied (code).

## 2. Claude's review: leads to check yourself

- [ ] **The count of payments with nothing applied.** The report says "Payments with nothing applied: 0: none". But the matches file has 8 rows with `amount_applied` 0.00 and result "needs a person". For example PAY-9040 (`amount_applied` 0.00, result "needs a person"). The report's count and the file don't agree. Ask: how does the checker count "something applied"? Don't change the report. Re-run it after you've looked at the logic, or raise it with the step's grader.
- [ ] **The duplicate is not caught here.** PAY-9039 applies 0.00 in the matches file, so the allocations check can't see that it duplicates PAY-9001. The check passes it. The duplicate is caught only by reading the reasons (`checker-matches-review.md`, lead 1).
- [ ] **Overpayment on PAY-9036.** The matches file applies 0.00 and says it is an overpayment of 120.00 on INV-4242. The checker didn't flag it, because nothing was over-applied. Quote the reason: "Overpayment, so unallocated (policy 8.1)." Check it against policy 8.1 in `copperleaf/policies/credit-and-collections-policy.md`.

## 3. Not checked

- Whether the reason text in each row is accurate. The code checks numbers and ids, not wording.
- Whether the invoice open balances used here are right. The checker uses amount minus amount_paid from `invoices.csv`, as the report says.

## 4. Your decisions

- [ ] How to treat the count mismatch in section 2 (lead 1): ask the grader or raise it in the step.
- [ ] PAY-9038 and PAY-9039 (see the matches review).
