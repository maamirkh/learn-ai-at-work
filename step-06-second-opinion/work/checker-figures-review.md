| Control totals (rows of `figures.csv`) | Count | Total |
| --- | ---: | ---: |
| Records in | 40 | 36,878.25 |
| Rows out (counted in the summary) | 40 | 36,878.25 |
| Handled (no code exception rests on them) | 35 | 26,666.46 |
| Needs a person (Harbourline Hotels Group, exceptions 1 to 4 below) | 5 | 10,211.79 |

**Left for a person, with the input rows (`figures.csv`):**

- 5,098.13 rests on INV-4207 (2852.39) and INV-4238 (2245.74).
- 3,698.90 rests on INV-4161 (1115.12) and INV-4193 (2583.78).
- 10,211.79 rests on those four and INV-4141 (1414.76).
- 0.00 (twice) rests on there being no C001 row marked "not yet due" or "disputed".

# Check of bank-summary.md

Checked on 2026-12-24 with the work-checker skill. The numbers come from the code (no AI in it): `checker-figures.md`, saved unedited, and runs of the skill's `total` command on the same file. The leads in part 2 are Claude's reading: check each quote yourself before you act on it.

**What I checked:** `step-06-second-opinion/work/bank-summary.md` against `step-04-three-deliverables/work/claude/figures.csv`, no filters, as of 2 November 2026.
**How the files reached the code:** run in your folder. The checker's self-test passed first.
**Keep in mind:** this review comes from the thread that wrote the summary, so it is not an independent opinion. The code report and your own checks are what count.
**Other files used:** `copperleaf/policies/credit-and-collections-policy.md` (version 4.0), `copperleaf/customers.csv`, `copperleaf/payments-week-44.csv`, `step-04-three-deliverables/start/rosas-decisions.md` and `step-06-second-opinion/work/chatgpt-review.md`.

## 1. What the code found

| Report | Exceptions |
| --- | --- |
| [`work/checker-figures.md`](checker-figures.md) | 4 |

All four are Harbourline figures. The `figures` command looks for single amounts, column totals and group totals, and doesn't add up one customer's rows. The skill's `total` command, kept to `customer_id=C001`, gives the results below.

- [ ] **"5,098.13 in the document doesn't match any figure, total or group total in the checked files"**. Likely because it is one customer's part of a band. `total` gives 5,098.13 for C001 in band 1-30 (2 rows). Check: filter `figures.csv` to C001.
- [ ] **"3,698.90 in the document doesn't match any figure, total or group total in the checked files"**. Likely the same cause. `total` gives 3,698.90 for C001 in band 31-60 (2 rows). Check: the same filter.
- [ ] **"10,211.79 in the document doesn't match any figure, total or group total in the checked files"**. Likely because it is one customer's total. `total` gives 10,211.79 for C001 (5 rows). Check: compare it with the Harbourline row in `step-04-three-deliverables/work/my-checks.md`.
- [ ] **"0.00 in the document doesn't match any figure, total or group total in the checked files"**. Likely because Harbourline has no invoice not yet due or disputed. `total` lists only bands 1-30, 31-60 and 61-90 for C001. Check: the same filter shows no such row.

## 2. Claude's review: leads to check yourself

- [ ] **Payments received but not yet matched.** The summary says "Customers owe Copperleaf Supply **36,878.25**" (`bank-summary.md`, line 5), and doesn't say that some payments are held as unallocated. One may pay an overdue invoice: "PAY-9037,2026-10-28,Riverside Deli,495.46,OCT STATEMENT,Bank transfer" (`payments-week-44.csv`, line 28) is for the same amount as INV-4220, "495.46,17,1-30" (`figures.csv`, line 10). Rosa holds it "until Ben confirms with the customer what it pays" (`rosas-decisions.md`). Check: does the bank need a line saying unmatched payments are not deducted?
- [ ] **The hold's status.** "A hold is due under section 4.1. Approval is not confirmed." (`bank-summary.md`, line 23). The policy says "The Finance Manager approves it" (line 54). Check: ask Rosa, because a bank may ask too.
- [ ] **The credit limit.** "against a credit limit of **25,000**" (`bank-summary.md`, line 23). The customer list reads "C001,Harbourline Hotels Group,Hotel group,25000" (`customers.csv`, line 2). The code report has no line for this figure. Check: find the row yourself.
- [ ] **No currency.** No amount in the summary has one. Your mark in `chatgpt-review.md`, point 1, is "Not decided yet". Check: decide before Rosa signs.
- [ ] **60 days, or more than 60.** The summary has the hold "at 60" (line 27) and "more than 60 days overdue" (line 29). The policy has both: "| 60 | Account placed on hold (section 4) |" (line 68) and "more than **60 days overdue**" (line 49). You rejected this point in `chatgpt-review.md`. No account changes: Harbourline's oldest invoice is at 72 days and its next is at 58.

## 3. Not checked

- Whole numbers and day counts (25,000, 10,000, 72 days, 33 days, 10 percent): the code report has no line for them.
- Whether `figures.csv` itself agrees with Copperleaf's invoices and payments. That was step 04's check.
- The policy claims, line by line. That is the next part of the human check, `fact-check.md`.
- The PDF, which isn't made yet.

## 4. Your decisions

- [ ] Whether the four Harbourline figures are confirmed.
- [ ] Whether the summary should mention payments not yet matched.
- [ ] The currency, and the hold's status with Rosa.
