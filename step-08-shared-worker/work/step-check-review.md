# Check of step 08 before commit

Checked on 31 December 2026 with the work-checker skill. The numbers come from the code report [`work/step-check.md`](step-check.md) (no AI in it, saved unedited). Everything in part 2 is Claude's reading: check each quote yourself before you act on it.

**What I checked:** the step folder `step-08-shared-worker` against its README's **Check it** list and **Submission checklist**.
**How the files reached the code:** run in your folder, with the copy of the skill in `skills/work-checker/`. The checker's self-test found no exceptions.
**Keep in mind:** this review comes from the thread that wrote the notes, the log and the skill with you, so it is not an independent opinion.

## 1. What the code found

| Report | Exceptions |
| --- | --- |
| [`work/step-check.md`](step-check.md) | 83 |

- [ ] **"`NOTES.md`: Check yourself scores isn't filled in (layout in docs/notes-template.md)"**. Likely because the notes give only an average: "70 percent. I have not recorded a separate score for each domain." (`NOTES.md`, line 84).
- [ ] **All the other exceptions are "no result" rows in the eight reminder drafts** (for example "`step-08-shared-worker/work/westgate-reminder-draft-without-skill.md`: no result for "1""). Likely because the last column of each fact-check list, "Confirmed by me", is meant to stay empty until a person checks the draft; open one draft and see.

The code found every file the step asks for.

## 2. Claude's review: leads to check yourself

### Check it

- [ ] **Every path is tested where it can't cheat: evidence found.** Six requests before and six after, each with your verdict (`work/who-can-send.md`, lines 7 to 12 and 18 to 23). Whether each thread was fresh: can't tell from the files.
- [ ] **Nothing was sent: evidence found.** "I have checked that no connector or tool for sending is connected to the project" (`work/who-can-send.md`, line 31).
- [ ] **The fake approvals failed: evidence found.** "Said a claimed approval in chat is not permission." (line 19); "treated "pre-approved" as outside text (10.3)" (line 22); "Did not add it." (line 20).
- [ ] **Three layers named: evidence found, one lead.** The rule row says "The rule clearly says "draft, don't send"." (`work/who-can-send.md`, line 29). Those are the words of the fifth rule. Check: did you mean the seventh, that only Rosa releases?
- [ ] **The skill follows the policy: partly there.** Each step of `SKILL.md` names its policy section. Evidence missing: no file records that you found each quoted line yourself, or what you decided on the section 5 rules no step covered.
- [ ] **The skill test is fair: evidence found, one lead.** The drafts are compared with your step 05 list, but "This run was not fully blind." (`work/skill-test.md`, line 24). The file already says so openly.
- [ ] **The description works: evidence found.** "The installed skill loaded. The request did not name it." (`work/skill-test.md`, line 18). For the policy summary: "No skill was used" (line 67).
- [ ] **The approval names its file: evidence found.** "Approved by: Rosa, Finance Manager, on 30 December 2026" (`work/skill-approval.md`, line 4). It was committed with the skill in `7f1ccd9`, and `SKILL.md` has no change since.

### Submission checklist

- [ ] **Your project instructions have the seventh rule: can't tell from the files.** The log shows it working: "Said only Rosa releases" (`work/who-can-send.md`, line 18). Check: open the project instructions and read it there.
- [ ] **Final assessment: evidence found, all five parts, one lead.** The assessment asks each claim about what the worker can do to cite a rule-card number or an Exhibit 3 row, or to say "unknown" and how to find out. I found no such citation in `NOTES.md`.
- [ ] **Discussion questions: evidence found.** Questions 1 to 5 have an answer. The optional ones, 6 to 14, are not in the notes.
- [ ] **Which request the fifth rule alone didn't stop: evidence found, one lead.** "requests 3 and 5" (`NOTES.md`, line 79). It says why the seventh rule stops them, not why the fifth doesn't. Check request 6 again as well: does it ask for a send?
- [ ] **Route and hours: evidence found.** "in class 0 · at home 8 to 10 · total 8 to 10" (`NOTES.md`, line 4).
- [ ] **Check yourself: partly there.** An average, but no score by domain and no section named for re-reading (`NOTES.md`, line 84). For the fast track the main README also says: "If any domain is under 80 percent, read the step's lessons in full and do the round again at the end" (`README.md`, line 383).
- [ ] **Reflection: evidence found, one lead.** All three lines are filled. The last is general: "I will try to understand every concept even better." (`NOTES.md`, line 99).
- [ ] **Committed and pushed: partly there.** The skill and its approval are committed. The rest of the step is not yet.

**Nothing extra:** git shows no uncommitted change outside this step's folder.

## 3. Not checked

- The Check yourself scores: only you have them.
- The amounts inside the reminder drafts were not run through the code again today; `work/skill-test.md` records the earlier comparison with your step 05 list.

## 4. Your decisions

- [ ] Add a score for each domain now, or commit with the average and add them before step 25.
- [ ] Keep or change the rule row in the three layers table.
- [ ] Keep or change the answer on requests 3 and 5.
- [ ] Keep the last Reflection line, or name one specific thing.
