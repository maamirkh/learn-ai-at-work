| Control totals (rows of `figures.csv`) | Count | Total |
| --- | ---: | ---: |
| Records in | 40 | 36,878.25 |
| Rows out (counted in the note) | 40 | 36,878.25 |
| Handled (no open question rests on them) | 38 | 35,298.73 |
| Needs a person | 2 | 1,579.52 |

**Left for a person**

1. **INV-4199, 1,084.06, disputed.** The customer wants a credit note, so the amount owed may fall. Input row: `figures.csv`, line 6, "INV-4199,C004,Brickyard Bistro,2026-08-31,2026-09-30,1084.06,33,disputed".
2. **INV-4220, 495.46, may already be paid.** Rosa is holding PAY-9037 until Ben confirms what it pays. Its amount equals this invoice, but its reference is not an invoice number. Input rows: `figures.csv`, line 10, "INV-4220,C010,Riverside Deli,2026-09-16,2026-10-16,495.46,17,1-30"; `payments-week-44.csv`, line 28, "PAY-9037,2026-10-28,Riverside Deli,495.46,OCT STATEMENT,Bank transfer".

# Fact-check of bank-note-2.md

Internal: do not send this page to the bank. Figures are as of 2 November 2026. "Note line" is the line number in `bank-note-2.md`. Only the person checking fills in "Confirmed by me".

**Files used:** `step-04-three-deliverables/work/claude/figures.csv` (every figure in the note), `step-04-three-deliverables/start/rosas-decisions.md`, and, for this check only, `copperleaf/payments-week-44.csv`, `copperleaf/emails/02-brickyard-dispute.md` and `copperleaf/policies/credit-and-collections-policy.md` (version 4.0).

## Figures and facts

| No. | Note line | Figure or fact | Exact source | Confirmed by me |
| --- | ---: | --- | --- | --- |
| F1 | 1 | As of Monday 2 November 2026 | `figures.csv`, line 2: due 2026-08-22 and 72 days overdue, which counts to 2 November 2026 | |
| F2 | 1 | Total owed: 36,878.25 | `figures.csv`, lines 2 to 41: sum of `amount_open`, all 40 rows | |
| F3 | 2 | Overdue: 17,765.64 | `figures.csv`, lines 2 to 5 and 7 to 17: sum of `amount_open` where `age_band` is 1-30, 31-60 or 61-90 (15 rows) | |
| F4 | 2 | Not yet due: 18,028.55 | `figures.csv`, lines 18 to 41: sum of `amount_open` where `age_band` is "not yet due" (24 rows) | |
| F5 | 2 | Disputed: 1,084.06 | `figures.csv`, line 6: `amount_open` 1084.06, `age_band` "disputed" | |
| F6 | 2 | It is one invoice | `figures.csv`: line 6 is the only row with `age_band` "disputed" | |
| F7 | 2 | It is also past its due date | `figures.csv`, line 6: `due_date` 2026-09-30, `days_overdue` 33 | |
| F8 | 2 | It is not included in the overdue amount | `figures.csv`, line 6: its band is "disputed", so F3 leaves it out | |
| F9 | 3 | Some payments received have not yet been matched to an invoice | `rosas-decisions.md`, line 12: "Hold the extra 120.00 as unallocated (policy 8.1)."; line 15: "Hold these five as unallocated" (PAY-9037 and PAY-9039 to PAY-9042, lines 17 and 18) | |
| F10 | 3 | They have not been deducted from these figures | `rosas-decisions.md`, lines 12 and 15, as quoted in F9: they are held, not applied to an invoice. Example: `figures.csv`, line 10, still shows INV-4220 open at 495.46 | |

The parts add up: 17,765.64 + 18,028.55 + 1,084.06 = 36,878.25.

## Policy claims

The note quotes no policy rule. One policy definition affects how line 2 reads:

| No. | Note line | Point | Exact source | Confirmed by me |
| --- | ---: | --- | --- | --- |
| P1 | 2 | By the policy's own definition the disputed invoice is overdue too. The note therefore says that it is past due and left out. With it, the past-due total would be 18,849.70 (F3 plus F5). | Policy, Appendix B, line 148: "**Overdue:** past the due date and not fully paid." | |

## Statements that no source supports

None.

## Not in figures.csv, so left out of the note

- **Currency.** `figures.csv` has no currency, so the note's amounts have none. Someone at Copperleaf must supply it before the note goes to the bank.
- **The total of the unmatched payments.** `figures.csv` does not hold it, so line 3 gives no amount.
