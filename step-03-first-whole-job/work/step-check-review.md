# Check of step 03 before commit

Checked on 2026-12-22 with the work-checker skill (third run). The numbers come from the code report [`work/step-check.md`](step-check.md) (no AI in it, saved unedited). Everything in part 2 is Claude's reading: check each quote yourself before you act on it.

**What I checked:** the step folder `step-03-first-whole-job` against its README's **Check it** list and **Submission checklist**.
**How the files reached the code:** run in your folder.

## 1. What the code found

| Report | Exceptions |
| --- | --- |
| [`work/step-check.md`](step-check.md) | 1 |

- [ ] **"`NOTES.md`: Check yourself scores isn't filled in (layout in docs/notes-template.md)"**. Likely because the six domain rows are empty. You added one row instead: "All domains together (the page did not show a score for each domain) | 8/10". The code looks for a score in each domain row, so it still flags this. Decide whether that row is what you want to submit.

The code also lists `checker-allocations.md` with "1 exception(s)". Your log has a row for it: "PAY-9038 allocations exception." (`work/my-checks.md`).

## 2. Claude's review: leads to check yourself

### Check it

- [ ] **The control totals agree: evidence found.** "In checker-matches.md, 42 rows and 31,367.91, no duplicate payment_id. Matched is 25,784.54 and needs a person is 5,583.37; both match Claude's summary and are the same as the totals from my instruction 3." (`work/my-checks.md`, row "Control totals.").
- [ ] **Nothing was guessed: evidence found.** "I sorted payment-matches.csv by result and then by invoice_no." (row "Nothing was guessed.").
- [ ] **Two matches stand up at the source: evidence found.** "I chose "PAY-9030" and "PAY-9025"." (row "Two matches at the source.").
- [ ] **Every "needs a person" stands up: partly found.** Rows for PAY-9035, PAY-9036, PAY-9038, PAY-9039, PAY-9040 and PAY-9042, and a row for policy section 8.1: "All of Claude's needs-a-person actions follow it." No row names PAY-9037 or PAY-9041 on its own; the 8.1 row covers them only in general.

### Submission checklist

- [ ] **The two files, the summary opening with control totals: evidence found.** "## Control totals" is the summary's first section (`work/claude/summary-for-rosa.md`, line 5).
- [ ] **`my-checks.md` with a row for the control totals and each check in Check it: evidence found** (see above).
- [ ] **Checked: evidence found** for the count and total, the sort, two matches and section 8.
- [ ] **Your third rule: evidence found in the log; the instructions themselves can't be seen from the files.** "This time the report started with the control totals … exactly equal to my checked run." (row "Instruction 8, after the rule (second try).").
- [ ] **`NOTES.md` (reply to Rosa, model and why, case score and re-read, route and hours): evidence found.**
- [ ] **Check yourself by domain: partly found.** One combined row, 8/10, no score for each domain (part 1).
- [ ] **Reflection: evidence found**, three lines. The last one names no one thing you will learn next: "As long as I have the courage, I will try to learn whatever new comes."
- [ ] **Committed and pushed: can't tell from the files.**

### Nothing extra

- [ ] Outside `NOTES.md` and `work/`, GitHub Desktop will show about 23 changed files (for example `AGENTS.md`, `README.md`, this step's `README.md`). Their only change is line endings. Nothing in `copperleaf/` has changed.

## 3. Not checked

- Your project instructions (the third rule) are outside the folder.

## 4. Your decisions

- [ ] Whether the combined 8/10 row is how you want to record Check yourself.
- [ ] Discard the line-ending changes in GitHub Desktop, and commit only `NOTES.md` and `work/`.
