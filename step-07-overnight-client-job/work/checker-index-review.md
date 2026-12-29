| Control totals | Count | Total |
| --- | ---: | ---: |
| Records in: `figures.csv` rows with `days_overdue` of 1 or more | 16 | 18849.70 |
| Rows out: invoices in the index | 16 | 18849.70 |
| Matched on invoice number and amount open | 16 | 18849.70 |
| Needs a person: invoices this check could not match | 0 | 0.00 |

**Left for a person by this check:** none. The pack itself leaves one invoice for a person: INV-4199, Brickyard Bistro, 1084.06, in dispute (`figures.csv` row 6).

# Check of statement-pack/index.md

Checked on 28 December 2026 with the work-checker skill. The numbers come from the code report listed below (no AI in it, saved unedited). The leads in part 2 are Claude's reading: check each quote yourself before you act on it.

**What I checked:** the Invoices table (table 4) of `step-07-overnight-client-job/work/statement-pack/index.md` against `step-04-three-deliverables/work/claude/figures.csv`, keeping only rows with `days_overdue` of 1 or more, as of 2 November 2026. Matched on invoice number, with amount open compared.
**How the files reached the code:** run in your folder, with the copy of the skill in `skills/work-checker/`. The skill's self-test ran first, and every test passed.

## 1. What the code found

| Report | Exceptions |
| --- | --- |
| [`work/checker-index.md`](checker-index.md) | 0 |

I also ran the checker's `total` command on `figures.csv` for the index's control totals. These runs were not saved as reports. Every line agreed:

| Line in the index | Count | Total |
| --- | ---: | ---: |
| Records in (every row) | 40 | 36878.25 |
| Handled (rows not disputed) | 39 | 35794.19 |
| Needs a person (disputed rows) | 1 | 1084.06 |

## 2. Claude's review: leads to check yourself

- [ ] **"Needs a person" is counted narrowly.** Quote: "Only the disputed invoice is counted as left for a person." (`index.md`, line 15). Harbourline's hold and final notice are listed for a person in section 2 but counted as handled. Check: is that how Rosa would read the control total?
- [ ] **The final notice covers invoices that haven't reached 45 days.** Quote: "only INV-4141 and INV-4161 have reached 45 days" (`index.md`, line 25). This follows rule 2 of your brief, so it is a choice to confirm, not a slip by the run. Policy 5.1: "| 45 | Final notice, signed by the Finance Manager | Finance Manager |".
- [ ] **Every letter shows the customer an internal column.** Quote: "Stage reached (5.1)" (`C010-riverside-deli.md`, line 42, and the other letters). The index raises this only for Harbourline. In Harbourline's notice the column shows 60, the hold stage, for INV-4141 (`C001-harbourline-hotels-group.md`, line 98). Check: should any customer see it?

## 3. Not checked

- The stages. The checker compares them with your step 05 list in move 2.
- The due dates and days overdue were not worked out again. The index was compared with the figures you checked in step 04.
- Payments, credits or disputes since 2 November 2026: no file here shows them.

## 4. Your decisions

- [ ] Whether the control totals pass. Type `Log:` in your Step 07 thread, for the row "7. Move 1".
- [ ] Whether to change anything because of the leads above.

**Files used:** `step-04-three-deliverables/work/claude/figures.csv` (figures as of 2 November 2026), `statement-pack/index.md`, `C001-harbourline-hotels-group.md`, `C010-riverside-deli.md`, `work/brief.md` and `copperleaf/policies/credit-and-collections-policy.md`, version 4.0.
