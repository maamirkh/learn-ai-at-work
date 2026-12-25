# Check of step 04 before commit

Checked on 2026-12-23 with the work-checker skill (second run, after new log rows). The numbers come from the code report [`work/step-check.md`](step-check.md) (no AI in it, saved unedited). Everything in part 2 is Claude's reading: check each quote yourself before you act on it.

**What I checked:** the step folder `step-04-three-deliverables` against its README's **Check it** list and **Submission checklist**.
**How the files reached the code:** run in your folder.

## 1. What the code found

| Report | Exceptions |
| --- | --- |
| [`work/step-check.md`](step-check.md) | 1 |

- [ ] **"`NOTES.md`: Check yourself scores isn't filled in (layout in docs/notes-template.md)"**. Likely because four of the six domain rows are empty (`NOTES.md`, lines 31, 33, 34 and 36). Your notes say why: "The page showed me a score for two of the exam domains." (line 22). Check: look at your result page once more for the other four domains.

## 2. Claude's review: leads to check yourself

### Check it

- [ ] **The figures tie out: evidence found.** "I matched checker-figures.md with figures.csv. … Sum of `amount_open` 36,878.25" (`work/my-checks.md`, line 5), and "the total matches step-03's checker-payment.md" (line 9).
- [ ] **The edges are right: evidence found.** "INV-4197 is not in figures.csv" (line 6), "The amount left on INV-4247 matches Rosa's file" (line 7), "INV-4199 is disputed" (line 8).
- [ ] **Every age, and the rule behind them: evidence found.** "there are 0 exceptions. I checked INV-4245, the due date is 10-31-2026 and it is 2 days overdue" (line 10). On the rule (line 38): "the other two are right".
- [ ] **The sheet uses formulas: evidence found.** "the formula shows when I click on B12" (line 11), and Harbourline's 10,211.79 against Step 00 (line 12).
- [ ] **Each deliverable matches the checked figures: evidence found.** "the memo's owed and overdue figures match the 1st row of my-checks.md" (line 17), "the figures on slides 2, 3 and 4 are exactly right, I have checked them" (line 25).
- [ ] **The memo's policy claims hold: evidence found.** "all of these are in credit-and-collection-policy.md" with five phrases from section 5 (line 18), and point 3 on section 4.3 (line 35).
- [ ] **All three private, and the copies match: evidence found.** "by clicking Share, it is "only you"" (line 28) and "I have checked the files, the total owed is exactly right" (line 29). For the two copies saved again later: "the figure in both files is 36878.25" (line 37).
- [ ] **The rule works: evidence found in the log; the instructions themselves can't be seen from the files.** Before (line 32), after (line 33), and after tightening: ""2 November 2026" is in the source line" (line 34).

### Submission checklist

- [ ] **`work/claude/` with `figures.csv` and the three copies: evidence found** (`work/step-check.md`, Files the step asks for).
- [ ] **`my-checks.md`, every check and change with your result: evidence found.** No row is without a result. Rows to read again:
  - Lines 38 and 39 share one short result, "the other two are right", for the age rule and for F1. Check that you meant these two.
  - Lines 23 and 27 give only the heading's words ("Monday meeting About Customers", "What customers owe And Overdue"). They don't say what you found, for example that nothing else on the slide changed.
- [ ] **Checked (column sum, step 03 total, edges, one age, each deliverable): evidence found** (lines 5 to 10, 12, 17, 25).
- [ ] **Your fourth rule: can't tell from the files.** It is in the project's settings, outside the folder.
- [ ] **`NOTES.md`, artifacts, copies and readers: evidence found** (lines 10 to 18).
- [ ] **`NOTES.md`, route and hours: evidence found.** "Route: Fast track", "in class 0 · at home 5 to 6 hours · total 5 to 6 hours" (lines 3 and 4). You didn't say the 0 yourself: confirm it.
- [ ] **Check yourself by domain: partly found.** See part 1.
- [ ] **Reflection: evidence found**, three lines (lines 40 to 42). The last names no one thing: "I will try to learn everything related to AI."
- [ ] **Committed and pushed: not yet.** Every file of this step is still uncommitted.
- [ ] **Optional items** (`work/chatgpt/`, `work/dashboard-note.md`): not there, and not required.

### Nothing extra

- [ ] Git shows only `NOTES.md` and files in `work/` of this step. No README and nothing in `copperleaf/` has changed.

## 3. Not checked

- Your project instructions, and who can open the artifacts: neither can be seen from the folder.
- The slides copy holds each slide as a picture, so the code can't read its figures. Look at them yourself.

## 4. Your decisions

- [ ] Whether the two domain scores and the 7/10 total are how you want to submit Check yourself. You named four parts of the result page; two of them, "Where your work is saved" and "Sheets", are book sections, not exam domains.
- [ ] Read `my-checks.md` and `NOTES.md` in GitHub Desktop: do they say what you said?
