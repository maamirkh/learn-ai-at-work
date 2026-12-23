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

- [ ] **The figures tie out: evidence found.** "checker-figures.md ko mai ne figures.csv se match kiya hai … Sum of `amount_open` 36,878.25" (`work/my-checks.md`, line 5), and "total step-03 checker-payment.md se match karte hain" (line 9).
- [ ] **The edges are right: evidence found.** "INV-4197 figures.csv mai nahi hai" (line 6), "INV-4247 ki baqi raqam rosa ki file se match karte hain" (line 7), "INV-4199 disputed hi hai" (line 8).
- [ ] **Every age, and the rule behind them: evidence found.** "exceptions 0 hain. INV-4245 check ki hai, due date 10-31-2026 hai aur overdue 2 days hain" (line 10). On the rule (line 38): "baqi dono theek hain".
- [ ] **The sheet uses formulas: evidence found.** "yeh formula show hota hai B12 par click karne par" (line 11), and Harbourline's 10,211.79 against Step 00 (line 12).
- [ ] **Each deliverable matches the checked figures: evidence found.** "memo ke owe aur overdue figures my-checks.md ki 1st row se match karte hain" (line 17), "slides 2,3 aur 4 ke figure bilkul theek han mai ne check karliye hain" (line 25).
- [ ] **The memo's policy claims hold: evidence found.** "credit-and-collection-policy.md mai yeh ssab mojod hai" with five phrases from section 5 (line 18), and point 3 on section 4.3 (line 35).
- [ ] **All three private, and the copies match: evidence found.** "share par click karke "only you" hai" (line 28) and "files check karli hain, total owed bilkul theek hain" (line 29). For the two copies saved again later: "dono files mai figure 36878.25 hai" (line 37).
- [ ] **The rule works: evidence found in the log; the instructions themselves can't be seen from the files.** Before (line 32), after (line 33), and after tightening: "source line mai "2 November 2026" mojood hai" (line 34).

### Submission checklist

- [ ] **`work/claude/` with `figures.csv` and the three copies: evidence found** (`work/step-check.md`, Files the step asks for).
- [ ] **`my-checks.md`, every check and change with your result: evidence found.** No row is without a result. Rows to read again:
  - Lines 38 and 39 share one short result, "baqi dono theek hain", for the age rule and for F1. Check that you meant these two.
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
