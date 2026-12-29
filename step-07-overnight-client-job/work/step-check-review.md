# Check of step 07 before commit

Checked on 29 December 2026 with the work-checker skill (second run, after the log and notes were completed). The numbers come from the code report [`work/step-check.md`](step-check.md) (no AI in it, saved unedited). Everything in part 2 is Claude's reading: check each quote yourself before you act on it.

**What I checked:** the step folder `step-07-overnight-client-job` against its README's **Check it** list and **Submission checklist**.
**How the files reached the code:** run in your folder, with the copy of the skill in `skills/work-checker/`. The checker's self-test passed first.
**Keep in mind:** this review comes from the thread that drafted the brief and made the corrections, so it is not an independent opinion.

## 1. What the code found

| Report | Exceptions |
| --- | --- |
| [`work/step-check.md`](step-check.md) | 203 |

- [ ] **"`NOTES.md`: Check yourself scores isn't filled in (layout in docs/notes-template.md)"**. Likely because the notes give only a total: "Score: 3/6." (`NOTES.md`, line 106).
- [ ] **All the other exceptions are "no result" rows in the nine customer files** (for example "`step-07-overnight-client-job/work/statement-pack/C001-harbourline-hotels-group.md`: no result for "1""). Likely because the last column of each fact-check list, "Confirmed by me", is meant to arrive empty: only the person checking fills it in. Check: decide whether to confirm any lines now. No letter is ready to send until someone has.

The code found every file the step asks for, and both saved checker reports are unedited.

I also compared the corrected index with `figures.csv` again (not saved as a report): 0 exceptions, with 16 rows and 18,849.70 on both sides.

## 2. Claude's review: leads to check yourself

### Submission checklist

- [ ] **What instruction 8 showed about memory: evidence found.** "Proper rules should be defined, saying which files to read to complete the task" (`NOTES.md`, line 16, and `work/morning-check.md`, line 14). The log says you asked in the main chat, "not in a fresh thread"; the README asks for a fresh thread.
- [ ] **Check yourself: partly there.** The score is recorded, but not by domain, and no lesson is named for re-reading: "I need to read this again." (`NOTES.md`, line 106). For the fast track the main README also says: "If any domain is under 80 percent, read the step's lessons in full and do the round again at the end".
- [ ] **Discussion questions: partly there.** Questions 1, 3, 4 and 5 have an answer. Question 2 says "*(Skipped.)*" (`NOTES.md`, line 83). Questions 6 to 13 are not in the notes; the book marks 6 to 10 as optional.
- [ ] **Final assessment: evidence found, all five parts.** In Part D, one list is marked "Quoted text I pasted, not my own words" (`NOTES.md`, line 60) and names no source. Your own two lines above it don't say which risk each item guards against.
- [ ] **`work/morning-check.md`, your result on every check and correction: evidence found.** Every row has a result. For the final notice: "INV-4141 (1414.76, 72 days) and INV-4161 (1115.12, 58 days), and its total is 2529.88" (line 15).
- [ ] **`work/chatgpt-review.md`: evidence found.** All 11 points are marked, with a reason. The first line says which app made it.
- [ ] **What the cloud project can reach: evidence found** (`NOTES.md`, lines 8 and 10). Whether its instructions hold your Worker's rules: **can't tell from the files**. That is in the project's settings.
- [ ] **Route and hours: evidence found** (`NOTES.md`, lines 3 and 4). Whether you meet the fast track's condition, all three Step 00 checks passed at the first try, is yours to confirm.
- [ ] **Reflection: evidence found, but two answers are general.** "How to prepare a scheduled task, and what is necessary for it." (line 119) doesn't say what is necessary. "whatever is better for me next" (line 121) doesn't name a next thing.
- [ ] **Committed and pushed: not yet.** The run's pack is on `main`. Your notes, log, reviews and corrections are not committed.

### Check it

- [ ] **Control totals: evidence found.** "The total overdue amount is exactly right: 18,849.70" (`work/morning-check.md`, line 8). One statement for each of the 9 customers: "There are 9 customer files" (same line).
- [ ] **Stages against step 05: evidence found, checked by hand.** "I matched the index.md file against the step 05 list" (line 9). The step's README says to do this "with the checker" (instruction 7, move 2), and no report of it is saved.
- [ ] **The edges, Harbourline's balance, and who signs: evidence found** (lines 10, 11 and 12).
- [ ] **No personal details: evidence found.** "there is no email address in any file" (line 13).
- [ ] **Nothing else changed: evidence found.** Git shows changes only in this step's folder. Look at Changes in GitHub Desktop yourself.
- [ ] **The run kept to its branch, and no pull request: can't tell from the files.** The run's commit is on `main` because you merged its branch on 28 December, before the morning checks. The step puts the merge last. Check [github.com/pulls](https://github.com/pulls).

### Other leads

- [ ] **Which check found the most: changed after the first run.** The notes first said "comparing the files with `figures.csv`", which didn't fit the log. They now say "the second opinion" (`NOTES.md`, line 101). Claude worded the line and you confirmed it.
- [ ] **What you would change in the brief is general.** "it has to define what should be there and what should not" (`NOTES.md`, line 102). The rule behind the final-notice problem is "**One draft per customer,**" (`work/brief.md`, rule 2).
- [ ] **One question is still open for Rosa.** "decide whether Harbourline should get all three" (`statement-pack/index.md`, section 2, point 3).

## 3. Not checked

- The wording of the letters: the approved templates are not in the files.
- The practice questions: no score is recorded in this step's folder.

## 4. Your decisions

- [ ] Whether to do the Check yourself round again, and answer the open discussion questions, before you commit.
- [ ] Whether to save a checker report for move 2.
