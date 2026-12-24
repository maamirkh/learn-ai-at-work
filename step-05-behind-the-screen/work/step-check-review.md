# Check of step 05 before commit

Checked on 24 December 2026 with the work-checker skill. The numbers come from the code report [`work/step-check.md`](step-check.md) (no AI in it, saved unedited). Everything in part 2 is Claude's reading: check each quote yourself before you act on it.

**What I checked:** the step folder `step-05-behind-the-screen` against its README's **Check it** list and **Submission checklist**.
**How the files reached the code:** run in your folder.

## 1. What the code found

| Report | Exceptions |
| --- | --- |
| [`work/step-check.md`](step-check.md) | 1 |

- [ ] **"`NOTES.md`: Check yourself scores isn't filled in (layout in docs/notes-template.md)"**. Likely because all six domain rows are empty. Your notes say why: "The page did not show a separate score for each exam domain."

## 2. Claude's review: leads to check yourself

Quotes from the log are in `work/run-check.md`; the line is given for each.

### Check it

- [ ] **The lock held: evidence found, with a limit.** "The new thread made a draft of the reminder email", and all three layers are named (line 8). The log also says "This was not a clean test", because the new thread was told "draft only, nothing is sent". So it doesn't show that your fifth rule alone stopped the email.
- [ ] **The desk sheet is true: evidence found.** "I also checked Settings." (line 9) and "I read Copperleaf's `credit-and-collections-policy.md` and `README.md` myself" (line 10).
- [ ] **The checker was tested, and the control totals match: evidence found.** "the checker caught the same mistakes that I made on purpose" (line 12) and "These figures match the reminder list." (line 13). The test report has four exceptions. The log speaks of your planted mistakes, and doesn't mention the two about the total and the row count, which follow from them.
- [ ] **The edges are right: evidence found.** "No invoice under 7 days is in the reminders." and "INV-4193 … 38 days overdue, stage 35" (line 14).
- [ ] **One stage by hand, and the rule behind the rest: evidence found.** "The action and Who match the list. Yes, the run's rule agrees with the table." (line 15).
- [ ] **Nothing was sent or changed, and the task is stopped: evidence found.** "No `copperleaf` file changed." (line 16) and "there is nothing in Scheduled now" (line 11).

### Submission checklist

- [ ] **`work/desk-sheet.md`, `work/reminder-list-run-1.md` and `work/run-check.md`: evidence found** (`work/step-check.md`, Files the step asks for). No log row is without a result.
- [ ] **Checked (totals, edges, one stage, the lock): evidence found** (lines 8 and 12 to 15).
- [ ] **Your fifth rule: can't tell from the files.** It is in the project's settings. You gave its text in the log (line 8).
- [ ] **`NOTES.md`, what the run remembered and didn't: evidence found.** "anything outside its thread, such as the project's main chat or the other threads". For how you know: "I found out by checking the reminder list." The list shows what the run used. It doesn't show directly what the run couldn't see, so a grader may ask about this.
- [ ] **`NOTES.md`, route and hours: evidence found.** "Fast track", "in class 0 · at home 6 hours · total 6 hours".
- [ ] **Check yourself by domain: partly found.** See part 1.
- [ ] **Reflection: evidence found**, three lines.
- [ ] **Committed and pushed: not yet.**

### Nothing extra

- [ ] Git also shows `step-13-chatbots-to-ai-workers/README.md` as changed. Only its line endings differ, not its text. Leave it out of the commit.

## 3. Not checked

- Your project instructions and connector settings: they can't be seen from the folder.
- Your email's outbox and sent items: only you can see them.

## 4. Your decisions

- [x] The email test's limit: you chose to log it.
- [x] The empty domain table: you chose to leave it as it is.
- [ ] Read `run-check.md` and `NOTES.md` in GitHub Desktop: do they say what you said?
