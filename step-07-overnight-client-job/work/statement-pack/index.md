# Statement pack, as of Monday 2 November 2026

## 1. Control totals

| Control | Count | Total |
| --- | ---: | ---: |
| Records in (every row of `figures.csv`) | 40 | 36878.25 |
| Rows out (overdue invoices in the pack) | 16 | 18849.70 |
| Handled (every row not left for a person) | 39 | 35794.19 |
| Needs a person (invoices left for a person) | 1 | 1084.06 |
| Handled plus needs a person | 40 | 36878.25 |
| Customers in the pack | 9 | |
| Disputed amount, on its own | 1 | 1084.06 |

Only the disputed invoice is counted as left for a person. The other points in section 2 are questions about accounts or letters, and their invoices are still handled in the pack.

## 2. Needs a person

Row numbers count the header as row 1, as a spreadsheet does.

| # | What | Why, and who decides | Input rows |
| ---: | --- | --- | --- |
| 1 | **INV-4199, Brickyard Bistro (C004), 1084.06, in dispute** | Not chased (section 6.2). The files don't say what the dispute is about or whether it was logged within 2 working days (section 6.1). The Credit Controller to settle or progress it. | `figures.csv` row 6 |
| 2 | **Harbourline (C001): approve the hold or not** | The proposal is ready. The Finance Manager decides, and the Owner is told the same day, because the limit is above 10,000 (section 4.3). | `figures.csv` row 2; `customers.csv` row 2 |
| 3 | **Harbourline (C001): the final notice** | The Finance Manager signs and sends it (section 11). It covers only INV-4141 and INV-4161, the two at 45 days or more. INV-4193 has its own call notes and INV-4207 its own second reminder. Section 5.1 doesn't say how to combine stages for one customer: decide whether Harbourline should get all three. | `figures.csv` rows 2, 3, 4, 8 |
| 4 | **Harbourline (C001): account status** | The customer list shows "Active - under review". The files don't say who is reviewing it or why. Find out before the hold or the notice goes ahead. | `customers.csv` row 2, `account_status` |
| 5 | **Earlier reminders** | The files don't show which reminders or calls were already made. The drafts don't claim any were. Check the history, above all before the final notice. | `figures.csv` rows 2, 3, 4, 5, 7, 8, 9, 10, 11, 12, 13, 14 |
| 6 | **Payments since 2 November 2026** | The figures stop at that date. Check each invoice against the ledger before anything is sent (section 5.2). | `figures.csv` rows 2, 3, 4, 5, 7, 8, 9, 10, 11, 12, 13, 14 |
| 7 | **Letter templates** | Section 5.2 asks for "the approved templates", which are not in the files. Compare the wording with them. | `figures.csv` rows 2, 3, 8, 9, 10, 11, 12, 13, 14 |
| 8 | **Currency** | No file names a currency, so the letters show plain amounts. Add it before sending. | `figures.csv`, `amount_open`, all rows |

## 3. Customers

| ID | Name | Balance overdue (including any in dispute) | Overdue invoices and stages | File |
| --- | --- | ---: | --- | --- |
| C001 | Harbourline Hotels Group | 10211.79 | INV-4141: 60; INV-4161: 45; INV-4193: 35; INV-4207: 21; INV-4238: none | [C001-harbourline-hotels-group.md](C001-harbourline-hotels-group.md) |
| C004 | Brickyard Bistro | 1084.06 | INV-4199: in dispute | [C004-brickyard-bistro.md](C004-brickyard-bistro.md) |
| C005 | Morning Tide Coffee | 202.72 | INV-4237: none | [C005-morning-tide-coffee.md](C005-morning-tide-coffee.md) |
| C009 | Pocket Espresso Bar | 339.22 | INV-4196: 35; INV-4206: 21 | [C009-pocket-espresso-bar.md](C009-pocket-espresso-bar.md) |
| C010 | Riverside Deli | 495.46 | INV-4220: 7 | [C010-riverside-deli.md](C010-riverside-deli.md) |
| C019 | Westgate College Catering | 3978.99 | INV-4224: 7; INV-4231: 7 | [C019-westgate-college-catering.md](C019-westgate-college-catering.md) |
| C024 | Maple Court Care Home | 1487.44 | INV-4221: 7 | [C024-maple-court-care-home.md](C024-maple-court-care-home.md) |
| C025 | Fig & Honey Patisserie | 708.88 | INV-4234: 7; INV-4245: none | [C025-fig-and-honey-patisserie.md](C025-fig-and-honey-patisserie.md) |
| C030 | Seven Bridges Hostel | 341.14 | INV-4217: 7 | [C030-seven-bridges-hostel.md](C030-seven-bridges-hostel.md) |

Total overdue: 18849.70, for 9 customers and 16 invoices.

## 4. Invoices

| Invoice | Customer ID | Customer | Amount open | Days overdue | Stage |
| --- | --- | --- | ---: | ---: | --- |
| INV-4141 | C001 | Harbourline Hotels Group | 1414.76 | 72 | 60 |
| INV-4161 | C001 | Harbourline Hotels Group | 1115.12 | 58 | 45 |
| INV-4193 | C001 | Harbourline Hotels Group | 2583.78 | 38 | 35 |
| INV-4207 | C001 | Harbourline Hotels Group | 2852.39 | 29 | 21 |
| INV-4238 | C001 | Harbourline Hotels Group | 2245.74 | 5 | none |
| INV-4199 | C004 | Brickyard Bistro | 1084.06 | 33 | in dispute |
| INV-4237 | C005 | Morning Tide Coffee | 202.72 | 5 | none |
| INV-4196 | C009 | Pocket Espresso Bar | 210.07 | 37 | 35 |
| INV-4206 | C009 | Pocket Espresso Bar | 129.15 | 29 | 21 |
| INV-4220 | C010 | Riverside Deli | 495.46 | 17 | 7 |
| INV-4224 | C019 | Westgate College Catering | 3037.99 | 15 | 7 |
| INV-4231 | C019 | Westgate College Catering | 941.00 | 9 | 7 |
| INV-4221 | C024 | Maple Court Care Home | 1487.44 | 16 | 7 |
| INV-4234 | C025 | Fig & Honey Patisserie | 187.61 | 8 | 7 |
| INV-4245 | C025 | Fig & Honey Patisserie | 521.27 | 2 | none |
| INV-4217 | C030 | Seven Bridges Hostel | 341.14 | 19 | 7 |

Total overdue: 18849.70, for 16 invoices.

## 5. Sources

The figures are as of Monday 2 November 2026.

- `step-04-three-deliverables/work/claude/figures.csv`: open invoices, amounts and days overdue
- `copperleaf/customers.csv`: customer names and credit limits, and the account status of C001
- `copperleaf/policies/credit-and-collections-policy.md`: version 4.0, without the superseded rules in Appendix A

## 6. Finishing notes

- **Finished:** Sunday 27 December 2026, 20:02 UTC.
- **Files read for the pack:** `step-07-overnight-client-job/work/brief.md` and the three files in section 5.
- **Also opened, not used for any figure or claim:** `AGENTS.md`, `step-07-overnight-client-job/work/morning-check.md`, and the work-checker skill's instructions.
- **Not opened:** the customer emails, the invoice and payment files, and the archive, because the brief says to use only its three files.

**What I wasn't sure of:**

- **What counts as "needs a person".** I counted only the disputed invoice, so the control totals leave one row for a person. Harbourline's invoices are counted as handled, because their drafts are written, although a person must still approve the hold and sign the notice.
- **The hold day.** Section 5.1 says 60 days and section 4.1 says more than 60. It changes nothing here, because INV-4141 is 72 days overdue, but an invoice at exactly 60 days would need a decision.
- **The final notice.** I listed all four invoices, as rule 2 asks, although two haven't reached 45 days (section 2, point 3).
- **The points in section 2 that these files can't answer:** Harbourline's "under review" status, earlier reminders, payments since 2 November, the approved templates and the currency.

## 7. Corrections after the run

Made on 28 December 2026, after the second opinion in `work/chatgpt-review.md`. Section 6 is the run's own record and is unchanged, so its note on the final notice describes the pack before these corrections. No figure, stage or total in sections 1, 3 and 4 changed.

- **C001:** the final notice now covers only INV-4141 and INV-4161, total 2529.88 (it listed four invoices, total 7966.05). Added call notes for INV-4193 and a second reminder for INV-4207.
- **C001, C010, C019, C024, C025 and C030:** the internal column "Stage reached (5.1)" was removed from the customer letters. It stays in internal notes.
- **Section 2 above:** point 3 was rewritten, and `figures.csv` row 4 was taken out of point 7, to match.
