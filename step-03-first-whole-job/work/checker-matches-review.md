# Claude's review of checker-matches.md: leads to check yourself

Reviewed on 2026-12-21 with the work-checker skill. The numbers come from `checker-matches.md` (code, saved unedited). The leads below are Claude's reading of `claude/payment-matches.csv`. Check each quote with Ctrl+F before you act on it.

**Files used:** the copies in your folder (`checker-matches.md` lists the sha256 of `claude/payment-matches.csv`).

## 1. What the code found

- No exceptions in `checker-matches.md`. Rows: 42. Distinct `payment_id`: 42, so no payment is listed twice.
- Totals by `result` (code): matched 34 rows, 25,784.54 amount and 25,784.54 applied; needs a person 8 rows, 5,583.37 amount and 0.00 applied.

## 2. Claude's review: leads to check yourself

- [ ] **Same payment, two rows.** PAY-9039 and PAY-9001 are both Sunny Side Diner, 792.45, on INV-4215. The file's own reason says: "Duplicate: INV-4215 (792.45) is already matched by PAY-9001, same payer, same amount, received 3 days later." (`claude/payment-matches.csv`, PAY-9039 row.) The code can't tell a duplicate from a second real payment, so check the bank. Quote from the rows, not from my summary.
- [ ] **A combined payment in the invoice column.** PAY-9038's `invoice_no` reads "INV-4256 + INV-4197", not one invoice number. The rule in the step is one reference, one invoice. Quote: `PAY-9038 ... INV-4256 + INV-4197`. You decide whether to split it. The matches file has not split it.
- [ ] **Blank invoice column.** Three rows have no invoice number (PAY-9037, PAY-9041, PAY-9042). Each has a result of "needs a person", and each reason says why. Check the reasons match what the payments file shows.
- [ ] **Check the summary's wording against this file.** The summary says "Nothing is applied to a payment that needs a person (amount applied 0.00)". This file agrees for all 8 rows. Check the figures in `summary-for-rosa.md` against the code's table above, not against my reading.

## 3. Not checked

- Whether each matched row's payer name matches the customer's name in `customers.csv`. The code didn't run that check here. The matched rows were checked against the invoices in an earlier script, but that is not part of this report. You can check one or two by Ctrl+F on the payer name in `customers.csv`.
- Whether a "needs a person" reason is right. That is your call.

## 4. Your decisions

- [ ] PAY-9039: keep, or treat as a duplicate, after checking the bank.
- [ ] PAY-9038: apply to both invoices or hold, and record why.
- [ ] Whether the 8 "needs a person" rows go to Ben or Rosa, as policy 8.2 says.
