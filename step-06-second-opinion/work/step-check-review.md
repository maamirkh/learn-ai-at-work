# Check of step 06 before commit

Checked on 2026-12-25 with the work-checker skill (second run, after the currency was added). The numbers come from the code report [`work/step-check.md`](step-check.md) (no AI in it, saved unedited). Everything in part 2 is Claude's reading: check each quote yourself before you act on it.

**What I checked:** the step folder `step-06-second-opinion` against its README's **Check it** list and **Submission checklist**.
**How the files reached the code:** run in your folder. The checker's self-test passed first.
**Keep in mind:** this review comes from the thread that wrote the summary, so it is not an independent opinion.

## 1. What the code found

| Report | Exceptions |
| --- | --- |
| [`work/step-check.md`](step-check.md) | 12 |

- [ ] **"`NOTES.md`: Check yourself scores isn't filled in (layout in docs/notes-template.md)"**. Likely because four of the six domain rows are empty. Your notes say: "The page showed a score for these two domains." (`NOTES.md`, line 82). Check: none. You have said that the page showed only these two domains, with 7/10 in all.
- [ ] **"`step-06-second-opinion/work/bank-note-2-fact-check.md`: no result for "F1""**, and the same for F2 to F10 and P1 (11 exceptions). Likely because this note was only the test of your sixth rule, and its column is meant to arrive empty. Check: decide whether to leave it as test evidence. The note itself hasn't been confirmed, so it must not go to a bank.

The code also lists 4 exceptions inside `work/checker-figures.md`. All four are Harbourline figures. You confirmed them in `work/fact-check.md`, lines F6, F8, F11, F13, F15 and F16.

## 2. Claude's review: leads to check yourself

### Check it

- [ ] **The goal came first, and no more than three rounds: evidence found.** `work/rounds.md` has the headings "Round 1", "Round 2" and "Round 3" (lines 3, 56 and 115). That the goal came before the draft can't be shown by a commit, because nothing in this step is committed yet.
- [ ] **Every second-opinion point is marked: evidence found.** Point 1 now reads "*accepted*: currency USD." (`work/chatgpt-review.md`, line 14). The currency rests on your word, not on a Copperleaf file (`work/fact-check.md`, line F25), so Rosa should confirm it.
- [ ] **Every line of the fact-check list has your result: evidence found.** The code finds no row without a result in `work/fact-check.md`.
- [ ] **Nothing untraced: one sentence is still open.** "Approval is not confirmed." No source file says whether the hold has been approved (`work/fact-check.md`, line 69). You chose the wording. The README asks for each untraced sentence to be "fixed or gone", so be ready to say why it stays.
- [ ] **Left-out rules decided: evidence found.** "Leave out the 4.4 and 5 rules" (`work/fact-check.md`, the table of left-out rules).
- [ ] **Signed: evidence found.** "Checked by: Muhammad Amir, Date 25 Dec 2026" (`work/fact-check.md`, line 83).
- [ ] **The PDF shows your confirmed figures: they are in the PDF, but your own look isn't recorded.** The PDF is one page and contains 36,878.25, 17,765.64 and 10,211.79. Check: open it and find all three yourself.
- [ ] **The rule works: evidence found for the test.** "the note came with its own fact-check list: 11 lines" (`work/fact-check.md`, line 88). The thread that wrote the first note said it had also read your finished summary and fact-check, so the test wasn't blind.

### Submission checklist

- [ ] **All files the step asks for: evidence found** (`work/step-check.md`, Files the step asks for).
- [ ] **`work/chatgpt-review.md`: evidence found, all nine points marked.** The first line says which app made it: "Made by: Claude incognito chat".
- [ ] **Sixth rule in your project instructions: can't tell from the files.** It is in the project's settings.
- [ ] **`NOTES.md`, discussion questions: all 14 have an answer.** Four leave part of the question open. You decided to keep them as they are:
  - Question 5 asks for a choice and the risks. The answer says "This lowers the risk" and names no risk.
  - Question 6 asks what would have happened. The answer says what is needed: "both are properly mentioned".
  - Question 12 asks which rules the tools enforced and which were only words. The answer doesn't sort them.
  - Question 14 asks how separate threads change the method. The answer covers only what she still does herself.
- [ ] **`NOTES.md`, one thing each reviewer caught: partly yours.** "Claude wrote the other two lines at my request, from the files and this thread." (line 78). The README says: "Ask me; don't answer for me."
- [ ] **Route and hours: evidence found.** "Route: Fast track", "in class 0 · at home 7 hours · total 7 hours" (lines 3 and 4).
- [ ] **Check yourself by domain: partly found.** See part 1. The domain under 70 percent has its two lessons to re-read (line 87).
- [ ] **Reflection: evidence found**, three lines. "What was hard" doesn't say how you got past it: "The grading step was hard, but I did it." (line 96).
- [ ] **Committed and pushed: not yet.**

### Nothing extra

- [ ] Git shows only `NOTES.md` and files in `work/` of this step. No README and nothing in `copperleaf/` has changed. The three `bank-note` files aren't on the step's list; they are the evidence for the rule test.

## 3. Not checked

- Your project instructions, and who can open the "Bank summary" doc: neither can be seen from the folder.
- Whether the discussion answers are right about the case. I only looked at whether each part of the question is answered.

## 4. Your decisions

- [ ] Whether to write the "Me" and second-opinion lines in your own words.
- [ ] Before Rosa signs: she confirms the hold's status and that USD is right.
- [ ] Read `fact-check.md` and `NOTES.md` in GitHub Desktop: do they say what you said?
