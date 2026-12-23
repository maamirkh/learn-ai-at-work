# Claude's review of checker-ages.md: leads to check yourself

Checked on 2026-12-22 with the work-checker skill. The numbers come from `checker-ages.md` (code, no AI, saved unedited). The leads in part 2 are Claude's reading: check each quote yourself before you act on it.

**What I checked:** `claude/figures.csv`, with `days_overdue` and `age_band` worked out again from `due_date`, as of 2026-11-02. No filters.
**How the files reached the code:** run in your folder. The checker's self-test passed first.
**Keep in mind:** Claude also made `figures.csv`, so this review is not an independent opinion. The code report and your own checks are what count.

## 1. What the code found

| Report | Exceptions |
| --- | --- |
| [`work/checker-ages.md`](checker-ages.md) | 0 |

No row's days or band differ from what the code worked out. The report has no "over 90" line because no row falls in that band.

## 2. Claude's review: leads to check yourself

- [ ] **The rows closest to a band's edge.** No row sits exactly on 0, 30, 60 or 90 days. The closest, one or two days away, are "INV-4206,C009,Pocket Espresso Bar,2026-09-04,2026-10-04,129.15,29,1-30" (`claude/figures.csv`, line 7), "INV-4207,C001,Harbourline Hotels Group,2026-09-04,2026-10-04,2852.39,29,1-30" (line 8), "INV-4161,C001,Harbourline Hotels Group,2026-08-06,2026-09-05,1115.12,58,31-60" (line 3), "INV-4245,C025,Fig & Honey Patisserie,2026-10-01,2026-10-31,521.27,2,1-30" (line 17) and "INV-4247,C016,Bluebell Tea House,2026-10-05,2026-11-04,50.50,-2,not yet due" (line 18). Check: count one of these on a calendar.
- [ ] **Harbourline is past the policy's 60 days.** "INV-4141,C001,Harbourline Hotels Group,2026-07-23,2026-08-22,1414.76,72,61-90" (`claude/figures.csv`, line 2). The policy's hold rule includes "any invoice is more than **60 days overdue**" (`copperleaf/policies/credit-and-collections-policy.md`, line 49). Check: read section 4 for what happens next and who decides.
- [ ] **The disputed invoice still has an age.** "INV-4199,C004,Brickyard Bistro,2026-08-31,2026-09-30,1084.06,33,disputed" (`claude/figures.csv`, line 6). The code keeps the row on its own line because the file marks it disputed. The policy says "Reminders stop for a disputed invoice until the dispute is settled" (`copperleaf/policies/credit-and-collections-policy.md`, line 78). Check: no deliverable puts it in the 31-60 band or lists it for a reminder.
- [ ] **Negative days.** Invoices not yet due show a negative number, for example "INV-4247,C016,Bluebell Tea House,2026-10-05,2026-11-04,50.50,-2,not yet due" (`claude/figures.csv`, line 18). That follows your rule, 2 November minus the due date. Check: would a reader of the sheet understand it?

## 3. Not checked

- Whether each `due_date` is right. The code takes the due dates in `figures.csv` as given: it doesn't compare them with `copperleaf/invoices.csv` or with each customer's payment terms in `copperleaf/customers.csv`.
- Whether an invoice is missing from `figures.csv`, since a missing row has no age to check.

## 4. Your decisions

- [ ] Whether one age you count yourself agrees with the file. Log it in `my-checks.md` (type `Log:`).
- [ ] Whether the sheet should show negative days or just "not yet due".
