# Check of reminder-list-run-1.md

Checked on 23 December 2026 (UTC) with the work-checker skill. The numbers come from the code (no AI in it). The saved report is unedited. The leads in part 2 are Claude's reading: check each quote yourself before you act on it.

**What I checked:** `work/reminder-list-run-1.md` (table 2) against `step-04-three-deliverables/work/claude/figures.csv`, keeping only rows with `days_overdue` of 7 or more that aren't disputed, as of 2 November 2026. Matched on invoice number and amount open.
**How the files reached the code:** run in your folder. The skill's self-test ran first, and every test passed.

## 1. What the code found

| Report | Exceptions |
| --- | --- |
| [`work/checker-run-1.md`](checker-run-1.md) | 0 |

The list and the filtered figures both have 12 rows and a total of 14,795.91, with all 12 invoices in both.

I also ran the checker's `total` command on `figures.csv` for the list's other tables. These runs were not saved as reports. Every count and amount agreed:

| Line in the list | Count | Amount open |
| --- | ---: | ---: |
| Handled | 39 | 35,794.19 |
| Needs a person | 1 | 1,084.06 |
| Stage 60 | 1 | 1,414.76 |
| Stage 45 | 1 | 1,115.12 |
| Stage 35 | 2 | 2,793.85 |
| Stage 21 | 2 | 2,981.54 |
| Stage 7 | 6 | 6,490.64 |
| Overdue, fewer than 7 days | 3 | 2,969.73 |
| Not yet due | 24 | 18,028.55 |

## 2. Claude's review: leads to check yourself

- [ ] **Harbourline is at several stages at once.** Quote: "INV-4141 | Harbourline Hotels Group (C001)" at stage 60, with INV-4161, INV-4193 and INV-4207 at stages 45, 35 and 21 (`reminder-list-run-1.md`, lines 20, 21, 22 and 25). The policy sets a stage for each invoice and doesn't say how to combine them for one customer. Check: would Rosa want one contact instead of several?
- [ ] **The hold note may leave out the Owner.** Quote: "the Credit Controller proposes it and the Finance Manager approves it (section 4.3)" (`reminder-list-run-1.md`, line 52). Section 4.3 goes on: "For a customer whose limit is above 10,000, the Owner is told the same day." Check: C001's `credit_limit` in `copperleaf/customers.csv`.
- [ ] **The final notice row names only one of the two people.** Quote: "Final notice, signed by the Finance Manager | Finance Manager" (`reminder-list-run-1.md`, line 21). That matches section 5.1. Section 11 also has the Credit Controller draft it, which line 53 of the list does say.
- [ ] **The disputed invoice is left out of the reminders.** Quote: "INV-4199, Brickyard Bistro (C004), 1084.06, 33 days overdue" (`reminder-list-run-1.md`, line 12), listed for a person. Section 6.2: "Reminders stop for a disputed invoice until the dispute is settled." Check: it has no row in the main table.

## 3. Not checked

- The due dates and days overdue were not worked out again here. The list was compared with the figures you checked in step 04.
- The compare covers invoice numbers and amounts. The stage totals agree, but reading each row's action and person against section 5.1 is yours to do.
- Neither file shows whether an earlier reminder was sent, or whether a payment has arrived since 2 November 2026.

## 4. Your decisions

- [ ] Whether the list passes Move 1. Log it in `work/run-check.md`.
- [ ] Whether any lead above should go to Rosa.
