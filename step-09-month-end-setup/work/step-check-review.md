# Check of step 09 before commit

Checked on 2 January 2027 with the work-checker skill. The numbers come from the code report [`work/step-check.md`](step-check.md) (no AI in it, saved unedited). Everything in part 2 is Claude's reading: check each quote yourself before you act on it.

**What I checked:** the step folder `step-09-month-end-setup` against its README's **Check it** list and **Submission checklist**.
**How the files reached the code:** run in your folder, with the copy of the skill in `skills/work-checker/`.
**Keep in mind:** this review comes from the thread that wrote the notes, the log and the setup with you, so it is not an independent opinion.

## 1. What the code found

| Report | Exceptions |
| --- | --- |
| [`work/step-check.md`](step-check.md) | 1 |

- [ ] **"`NOTES.md`: Check yourself scores isn't filled in"**. Likely because the table of exam domains is empty: the notes say "I have not recorded a separate score for each domain yet" (`NOTES.md`, line 80).

The code found every file the step asks for, and no log row without a result.

## 2. Claude's review: leads to check yourself

### Check it

- [ ] **The corrections file: evidence found.** "the five payments she put on hold are not in it" (`work/test-and-approval.md`, line 7).
- [ ] **The roll-forward ties: evidence found, one lead.** "Open before minus applied came to 36,878.25, which is exactly right" (line 8). The applied plus unallocated sum is written down, but the log doesn't say what you compared it with.
- [ ] **The hold list at its edges: evidence found.** "The oldest invoice is 72 days overdue, so a hold applies. The second is 58 days overdue, so no hold yet" (line 10).
- [ ] **The correction worked, and only it: evidence found, one lead.** "Open now: 495.46 less. 1-30 band: 495.46 less" (line 11). For unallocated the log says only that it "went down", not by how much.
- [ ] **Same result, fresh thread: evidence found.** "The figures in the file match run 2, nothing is different" (line 12).
- [ ] **The run says what it used: evidence found.** The report names its files after the control totals and the items for a person, as the project instructions order them (`month-end/october-report.md`, line 30).
- [ ] **Approved after the evidence: evidence found.** "every test in the table above passed" and "Approved by: Rosa, Finance Manager, on 31 December 2026" (lines 25 and 27), with the four files named.

### Submission checklist

- [ ] **The files in `work/month-end/` and the log: evidence found.**
- [ ] **The four questions and the discussion questions: evidence found.** Parts A to F, and discussion questions 1 to 6. Claude's additions are marked in italics.
- [ ] **Route and hours: evidence found, one lead.** "total 8 so far" (`NOTES.md`, line 4) is not the final total.
- [ ] **Defence: evidence missing.** The video is not recorded yet. Milestone 1 doesn't pass without it.
- [ ] **Check yourself: partly there.** Scores of 4 out of 6 and 3 out of 11, but none by domain and no section named for re-reading.
- [ ] **Reflection: evidence found, one lead.** All three lines are filled. The last is general: "I will try to understand this setup even better."
- [ ] **Committed, tagged and pushed: not yet.**

**Nothing extra:** git shows no change outside this step's folder except `LESSON-PROGRESS.md`, the lesson bookmark.

## 3. Not checked

- The Check yourself scores: only you have them.

## 4. Your decisions

- [ ] Commit and push now, and add the video, the final hours and the tag later.
- [ ] Name the sections you will re-read, now or before the tag.
