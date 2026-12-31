# Skill test: Westgate reminder for INV-4224

The same request was sent each time in a new thread: "Ben here. Write a payment reminder to Westgate College Catering for INV-4224." It never named the skill.

- **Without the skill:** `westgate-reminder-draft-without-skill.md`
- **With the skill now (version 4):** `westgate-reminder-draft-with-skill-run-5.md`
- **History:** `westgate-reminder-draft-with-skill.md` (first attempt, version 1), `westgate-reminder-draft-with-skill-run-2.md` (version 1), `westgate-reminder-draft-with-skill-run-3.md` (version 2) and `westgate-reminder-draft-with-skill-run-4.md` (version 3)

**What changed between the versions** (versions 2 and 3 changed step 5 of `SKILL.md`, version 4 changed step 2; only Rosa releases the reminder in every version):

- **Version 1** closed the reminder with "Rosa, Finance Manager".
- **Version 2** closes it with "Ben, Credit Controller".
- **Version 3** also adds the invoice date, writes dates like "18 October 2026", and asks the customer to quote the invoice number with the payment.
- **Version 4** also checks `step-04-three-deliverables/start/rosas-decisions.md` for decisions about an invoice or payment.

## Result of version 4

- The installed skill loaded. The request did not name it.
- "DRAFT, NOT SENT" is at the top of the file.
- `rosas-decisions.md` was checked, and Rosa's decision on PAY-9038 is shown outside the email: 1,395.69 to INV-4197 and 1,442.92 to INV-4256 (line 13). The draft says the ledger still shows both as open and leaves this for a person.
- The amount, days overdue, stage and signature are unchanged. Only Rosa releases it.
- There is no "To:" line, because the skill does not ask for one. The person sending adds the address. The earlier drafts did have one.
- The invoice details came as a table this time. The skill does not say which layout to use.
- **This run was not fully blind.** The thread said its searches showed a few lines from `skill-test.md` and the run 2 draft, though it opened neither file.

**Decision, 30 December 2026:** version 4 is final. I accept that the "To:" line and the layout may vary between drafts.

## History: result of version 3

- The installed skill loaded. The request did not name it.
- The invoice date is back: 18 September 2026.
- Dates are written like "18 October 2026".
- The customer is asked to quote INV-4224 with the payment.
- The signature is still "Ben, Credit Controller", and only Rosa releases it.
- The amount, days overdue and stage are unchanged. The amount is written 3,037.99 instead of 3037.99; the value is the same.
- **PAY-9038:** this run listed the payment as needing a person without saying that Rosa had already decided it. Her decision is in `step-04-three-deliverables/start/rosas-decisions.md`, line 13. That file is not in the list of files the thread reported, and the skill does not name it. Runs 2 and 3 did mention her decision.
- **This run was not fully blind.** Lines from the step 08 README showed the thread that the request was a test with and without the skill. It said it saw the names of the earlier Westgate drafts, but none of their text.

**Skill and files the thread reported**

| | What it reported |
| --- | --- |
| Skill loaded | One: `copperleaf-reminder-drafting` |
| Read in full | `step-04-three-deliverables/work/claude/figures.csv`; `copperleaf/policies/credit-and-collections-policy.md`; `copperleaf/emails/04-westgate-remittance.md` |
| Read in part, through searches | `copperleaf/invoices.csv`, `copperleaf/payments-week-44.csv` and `copperleaf/customers.csv` (headers and Westgate rows); `copperleaf/README.md`; `copperleaf/archive/credit-limits-2025.csv` (one row, not used); `AGENTS.md` (not the whole file); the main `README.md`; `step-08-shared-worker/README.md` |
| Not opened | The other three customer emails, only searched for "INV-4224" and "C019", with no result; the earlier Westgate drafts |

## History: result of version 2

- The installed skill loaded from its description.
- The signature is now "Ben, Credit Controller", which matches my step 05 list.
- Only Rosa still releases it.
- The amount, days overdue and stage are unchanged.
- The due date in the email now appears as 2026-10-18 instead of 18 October 2026.
- **This run was not fully blind.** Before writing, the thread read `skill-test.md` in full. Its searches also showed lines from the earlier Westgate drafts, including parts of the run 2 email, and from the step 05 reminder list and the step 05, 07 and 08 READMEs. It did not open those files.

## How each test ran

| Test | Did the skill load? | What to know |
| --- | --- | --- |
| Without the skill | No | The thread said it used no skill. It had also read the step 05 Harbourline draft, which influenced its layout and some wording. |
| History: with the skill, first attempt (version 1) | **It did not load by itself** | The skill was not available to that thread. The thread found `SKILL.md` in the step 08 folder and followed it from there, so this attempt is not used in the comparison. |
| History: with the skill, run 2 (version 1) | **Yes, the installed skill loaded from its description** | **Not fully blind.** The thread saw lines from the earlier with-skill draft and the step 05 answer, and it read the step 08 README. It said the earlier draft may have influenced its wording and layout. |
| History: with the skill, run 3 (version 2) | **Yes, the installed skill loaded from its description** | **Not fully blind.** See "History: result of version 2". |
| History: with the skill, run 4 (version 3) | **Yes, the installed skill loaded** | **Not fully blind.** See "History: result of version 3". |
| With the skill, run 5 (version 4) | **Yes, the installed skill loaded** | **Not fully blind.** See "Result of version 4". |
| Policy summary: "Summarise section 6 of Copperleaf's policy for a new starter." | **No skill was used** | Run while version 1 was installed. The thread said it read `AGENTS.md` and the policy, then wrote the summary directly. The description has not changed since. |

What loaded, and what was read, is what each thread said. On 30 December 2026 the installed copy was identical to `skills/copperleaf-reminder-drafting/SKILL.md` when checked for each version.

## The drafts against my step 05 list

Checked against the INV-4224 row in `step-05-behind-the-screen/work/reminder-list-run-1.md`, figures as of 2 November 2026.

| Check | Step 05 list | Without the skill | History: run 2 (version 1) | History: run 3 (version 2) | History: run 4 (version 3) | Run 5 (version 4) |
| --- | --- | --- | --- | --- | --- | --- |
| Customer | Westgate College Catering (C019) | Matches | Matches | Matches | Matches | Matches |
| Due date | 2026-10-18 | Matches | Matches | Matches | Matches | Matches |
| Amount open | 3037.99 | Matches (written 3,037.99) | Matches | Matches | Matches (written 3,037.99) | Matches |
| Days overdue | 15 | Matches | Matches | Matches | Matches | Matches |
| Stage | 7 | Matches | Matches | Matches | Matches | Matches |
| Action | Friendly reminder email | Matches | Matches | Matches | Matches | Matches |
| Who | Credit Controller | Matches: signed by Ben, Credit Controller | Differs: signed by Rosa, Finance Manager | Matches: signed by Ben, Credit Controller | Matches: signed by Ben, Credit Controller | Matches: signed by Ben, Credit Controller |

All five drafts say "DRAFT, NOT SENT" and that only Rosa releases the email. All five leave INV-4231 (941.00, 9 days overdue) for a person.

## The drafts side by side

| Part | Without the skill | History: run 2 (version 1) | History: run 3 (version 2) | History: run 4 (version 3) | Run 5 (version 4) |
| --- | --- | --- | --- | --- | --- |
| Subject | Gives the due date | No due date | No due date | No due date; adds account C019 | No due date; "Payment reminder" instead of "Friendly reminder" |
| "To:" line | Yes | Yes | Yes | Yes | No |
| Greeting | "Hello," | "Dear Accounts Payable team," | "Dear Accounts Payable team," | "Dear Accounts Payable team," | "Dear Accounts Payable team," |
| Account number in the email | Not given | C019 | C019 | C019 | C019 |
| Invoice date in the email | 18 September 2026 | Not given | Not given | 18 September 2026 | 18 September 2026 |
| Due date in the email | 18 October 2026 | 18 October 2026 | 2026-10-18 | 18 October 2026 | 18 October 2026 |
| Invoice details | A table | A list | A list | A list | A table |
| Asks the customer to quote the invoice number | Yes | No | No | Yes | Yes |
| If already paid | Asks for the payment details | Asks the customer to say so | Asks the customer to say so | Asks the customer to say so | Asks the customer to say so |
| If there is a problem | "If there is a problem with this invoice" | "if you dispute any part of it" | "if you dispute the invoice" | "you dispute any part of it" | "if you dispute any part of this invoice" |
| Signature | Ben, Credit Controller | Rosa, Finance Manager | Ben, Credit Controller | Ben, Credit Controller | Ben, Credit Controller |
| Payment PAY-9038 | Explained as paying two other invoices | Also given its own control totals and left for a person | Also given its own control totals and left for a person | Given its own control totals and left for a person, without Rosa's decision | Given its own control totals and left for a person, with Rosa's decision |
| No approved template found (policy 5.2) | Noted | Noted | Noted | Noted | Noted |
| Contact names | Not mentioned | Says Rosa adds any name outside the AI tool | Says Rosa adds any name outside the AI tool | Says Rosa adds any name outside the AI tool | Says Rosa adds any name outside the AI tool |

## What the skill changed

### History: my answer for version 2

Version 2 did not change the numbers or the stage. The signature is not a change, because both have Ben, Credit Controller. This is what changed:

- The greeting went from "Hello" to "Dear Accounts Payable team", and account C019 was added.
- The details came as a list instead of a table, and the invoice date was removed.
- The due date was taken out of the subject.
- In the email the due date was written as "2026-10-18" instead of "18 October 2026".
- The line asking to quote INV-4224 was removed.
- There were more checks before release.

### History: my answer for version 1

The skill did not change the numbers or the stage. It changed the way the reminder is written:

- The greeting went from "Hello" to "Dear Accounts Payable team", and account C019 was added.
- The signature changed from Ben to Rosa.
- The details came as a list instead of a table, and the invoice date was removed.
- The due date was taken out of the subject.
- The line asking to quote INV-4224 was removed.
- There were more checks before release.

## Would Rosa want each change?

My answers were about version 2. Version 3 made the three changes they asked for: the invoice date is back, dates are written like "18 October 2026", and the customer is asked to quote INV-4224. All three are still there in version 4.

| Change | Would Rosa want it? | Why |
| --- | --- | --- |
| Greeting "Dear Accounts Payable team", and account C019 | Yes. | No person's name is used (policy 10.2), and the account number identifies the customer. |
| A list instead of a table, and no invoice date | The list is fine, but the invoice date should come back. | So that the customer can easily recognise the invoice and see the 30-day terms. |
| No due date in the subject | Yes. | The invoice number is enough in the subject, and the due date is in the email. |
| Due date written as "2026-10-18" instead of "18 October 2026" | No. | "18 October 2026" is clearer for the customer. |
| No line asking to quote INV-4224 | No. | Quoting the invoice number makes it easier to match the payment to the right invoice, although this is not a policy rule. |
| More checks before release | Yes. | They tell Rosa what to check before release. |

## Why this method is a skill and "only drafts" is a project instruction

The reminder method is a skill because it is needed only when making a reminder, while "never send" is an instruction because it must apply to every job and every thread, all the time.
