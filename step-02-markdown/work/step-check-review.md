# Check of step-02-markdown before commit

Checked on 19 December 2026 (second run, after the fixes) with the work-checker skill. The numbers come from the code report listed below (no AI in it, saved unedited). The leads in part 2 are Claude's reading: check each quote yourself before you act on it.

**What I checked:** the step folder `step-02-markdown` against the step's README (Check it and Submission checklist) and `copperleaf/policies/credit-and-collections-policy.md`.
**How the files reached the code:** run in your folder.

## 1. What the code found

| Report | Exceptions |
| --- | --- |
| [`work/step-check.md`](step-check.md) | 0 |

The code found all three files, every NOTES.md part filled in, and no row of `policy-check.md` without a result. `selftest` passed.

## 2. Claude's review: leads to check yourself

### Check it

- [ ] **Every row has your verdict and how you know.** Evidence found. 36 rows now end "How I know: I found the quote in the policy." (`work/policy-check.md`). Rows 31 and 32 say "Yes (after fix): now includes …"; those two verdicts were written by Claude at your request, so check the two quotes in section 9 yourself.
- [ ] **No superseded rule.** Evidence found. The summary has no "Appendix" and no old figure: the only "45" is the reminder day, "45 days overdue: final notice, signed by the Finance Manager. (5.1)" (`work/credit-policy-summary.md`, line 37), which is a rule in force. Bullet 4 says "30 days from the invoice date" (2.1, 2.2).
- [ ] **Every condition is whole.** Evidence found. Row 12: "An account is placed on hold when any invoice is more than 60 days overdue, or the balance is more than 10 percent over the credit limit. | 4.1" (`work/policy-check.md`).
- [ ] **Nothing needed is left out.** Evidence found, with a lead. Under the list of sections with no bullet: "My verdict on these: 1.1 only states the purpose of the policy and holds no rule, so it is fine to leave out. Section 11 repeats who approves what…" (`work/policy-check.md`, last line). This wording was Claude's suggestion, which you asked for; read it and change it if you disagree.
- [ ] **One page, with the version, effective date and owner at the top.** Evidence found: "Version 4.0 · Effective from 1 March 2026 · Owner: Rosa, Finance Manager" (`work/credit-policy-summary.md`, line 3).
- [ ] **It works alone.** Evidence found: NOTES.md, section 2, "The page-only answers were completely right, and they came from the attached page."
- [ ] **The rule works.** Evidence found, with a lead. NOTES.md, "Rule test": "After the rule: every line now ends with its section. But line 3 mentions the old 1,000 credit-note limit". So you can say what changed, but the second reply was not fully clean. Decide whether to tighten the rule and test again.

### Submission checklist

- [ ] `work/credit-policy-summary.md`, each rule marked with its section: evidence found (every bullet ends with a section mark).
- [ ] `work/policy-check.md`, every row with your verdict and how you know, and the list of sections with no bullet: evidence found (see Check it above).
- [ ] Optional ChatGPT summary: not done (core path, so it doesn't apply).
- [ ] Checked by you, no Appendix A rule used: evidence found in NOTES.md section 3 ("I checked every row of `work/policy-check.md` (38 rows) against the original policy").
- [ ] Project instructions have the new line: can't tell from the files. NOTES.md "Rule test" says it was added; check it is there in your project instructions.
- [ ] NOTES.md: page-only test and reply to Rosa: evidence found (sections 2 and 3).
- [ ] NOTES.md: route and hours: evidence found ("Route: Core path", "Hours: in class 0 · at home 2.5 · total 2.5").
- [ ] Check yourself scores by domain: evidence found, with a lead. All six domains say "100 percent". If the book's round did not cover all six domains, change the ones it didn't cover to "not in the round".
- [ ] Reflection: evidence found, with a lead. "What I will learn next on my own: Whenever something new comes up, I will try my best to learn it. I have not decided on one specific thing yet." The guide asks for answers specific to this step; one named thing would be stronger.
- [ ] Committed and pushed: not yet.

### Other leads

- [ ] **Instruction 1 result.** NOTES.md section 1 says the table looked the same in the email, with the marks showing. The README expects the first table, selected on screen (not the code block), to paste into an email as a table. If you pasted the code block both times, you may want to try again and update the answer.

## 3. Not checked

- Your project instructions (they are in the Claude app, not in the folder).
- What you saw in Notepad and the email (done in other apps).
- Files outside the step folder: GitHub Desktop's Changes should show only `step-02-markdown/NOTES.md` and files in `step-02-markdown/work/`; that is what `git status` showed when this check ran.

## 4. Your decisions

- [ ] Confirm the verdict under the list of sections with no bullet is yours.
- [ ] Confirm the Check yourself domains, and whether to name one thing to learn next.
- [ ] Decide whether to tighten the project-instructions rule after the rule test.
