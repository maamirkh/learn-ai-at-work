# Check of step 01 (What AI Actually Is)

Checked on 2026-12-18 with the work-checker skill. The numbers come from the code report listed below (no AI in it, saved unedited). The leads in part 2 are Claude's reading: check each quote yourself before you act on it.

**What I checked:** `step-01-what-ai-actually-is` (field-notes.md, model-choices.md, NOTES.md) against the step's README (Check it and Submission checklist), the credit and collections policy, and `step-00-readiness-check/NOTES.md`.
**How the files reached the code:** run in your folder (`selftest` passed every case first).

## 1. What the code found

| Report | Exceptions |
| --- | --- |
| [`work/step-check.md`](step-check.md) | 1 |

- [ ] **"No check log (a table with a Result, What I found, My verdict, Passed? or Confirmed by me column) was found in the step's folder"**. Likely because your log's verdict column is named "Right? and how I know", which the code does not recognise. Your verdicts are in `work/field-notes.md`; part 2 looks at them.

## 2. Claude's review: leads to check yourself

### Check it (second run, after instructions 2 to 7 were logged)

- [ ] **Every row has your verdict.** Evidence found: all 14 rows have both columns filled. Weak in places: rows 3 to 7 still say only "i verify", "i checked", "i checked file", "yes i read"; rows 9 and 10 say "I verified it." without naming the section where the quote was found.
- [ ] **The quote was found, and it's the right one (instruction 3).** Evidence found: row 9 quotes section 4.1 in full, both triggers, and row 10 names Appendix A's old 90-day rule as superseded. Your verdict: "I verified it."
- [ ] **A new chat forgets, and you can say why (instruction 5).** Partly: row 11 says "A new chat comes completely fresh; nothing from the previous chat comes; a new chat is empty." The Check it item asks for "stateless" and "empty context window"; your words cover the empty part.
- [ ] **Checked against Step 00 (instruction 6).** Evidence found: rows 12 and 13 sit next to "My checked C001 total (Step 00 NOTES.md): 10,211.79". Your verdict: "I also checked the totals myself." Lead: row 13 says code did not run ("there's no code execution tool here"); the step says to turn on Create and edit files and ask again in a *new* incognito chat.
- [ ] **The web sources were opened (instruction 7).** Evidence found: row 14 names two resolvepay.com pages you opened. Lead: the step also asks who wrote the page and whether you would cite it; both are Resolve Pay, which the answer itself said "has a commercial interest in the topic". You chose to leave that out.
- [ ] **The cheaper setting was tested, not guessed.** Evidence found: the grid in `work/model-choices.md`. Lead: every run was at medium effort, so only models were compared.
- [ ] **Your answer to Rosa is grounded.** Partly: it names the old rule; the fix ("update the policy and totally remove everything old from it") was not tested in this step. Tested here: attaching the policy and asking for the section and quote (rows 9, 10).
- [ ] **The rule works.** Can't tell from the files.

### Submission checklist

- [ ] `work/field-notes.md` with every answer and your verdict. Evidence found: 14 rows, instructions 2 to 7 and 9.
- [ ] `work/model-choices.md`, dated, with Tested section and grid. Evidence found: "Date: 2026-12-18" and "## Tested".
- [ ] Checked: every answer marked right or wrong with how you know. Partly (see "Every row has your verdict").
- [ ] Project instructions have the new line. Can't tell from the files.
- [ ] `NOTES.md`: answer to Rosa. Evidence found (see the grounded lead above).
- [ ] `NOTES.md`: route and hours. Evidence found: "Route: Full route", "Hours: in class 0 · at home 6 · total 6".
- [ ] Check yourself scores by exam domain. Weak: the checklist asks for "your score in each exam domain"; `NOTES.md` says "My scores are by book lesson, as I recorded them, not by exam domain."
- [ ] Reflection, three answers. Evidence found. Lead: "What I will learn next on my own" begins "It depends on practice and what new things come up", which is general rather than one thing to learn next.
- [ ] Committed and pushed. Not yet (you commit in GitHub Desktop).

### Nothing extra

GitHub Desktop will show changes outside this step's folder: `.claude/skills/practice-questions/scripts/practice.py`, `.claude/skills/work-checker/scripts/check.py`, `skills/practice-questions-skill.zip`, `skills/practice-questions/scripts/practice.py`, `skills/work-checker-skill.zip`, `skills/work-checker/scripts/check.py` (modified), and `copperleaf/emails.zip`, `step-00-readiness-check/NOTES.md` (new). Step 01 asks for none of these; decide which belong in this commit.

## 3. Not checked

- Whether each policy quote in rows 2, 4, 6 and 7 is word for word in the policy: that is your check, and your verdicts say you did it.
- Anything done only in the Claude app (project instructions, the fresh-thread test, the Check yourself round).

## 4. Your decisions

- [ ] Make each "how I know" name its evidence (rows 3 to 7).
- [ ] Find your Check yourself scores by exam domain, or keep the lesson scores.
- [ ] Decide whether your fix for Rosa should be one you tested.
- [ ] Add the new line to your project instructions and test it in a fresh thread.
- [ ] Choose which files outside step 01 to leave out of the commit.
