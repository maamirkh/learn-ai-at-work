# Step 01 model choices

Date: 2026-12-18

## What my app shows today

- Models: Haiku, Sonnet, Opus and Fable. Fable needs extra credits to use.
- Effort: low, medium, high, extra, max.

## My choices

| Job | Model | Effort | Why |
|---|---|---|---|
| Matching payments | Haiku | Medium (the default) | This job is not hard. The payment has arrived in the account, the amount is known and the invoice is there too, so matching the amount is not a difficult job. |
| The month-end report | Sonnet or Opus | Medium | Any model could be used for the month-end report, but for my own satisfaction I would use Sonnet or Opus. |
| Drafting a reminder | Haiku | Medium | Because the job is a draft. |
| Summarising a customer email | Opus | Medium | Because the email has to be summarised, so there should be no doubt and nothing missing. |
| A decision note for Amira | Opus or Sonnet | Medium | Because the matter is a decision note. |

## Tested

Runs from `field-notes.md`. "Right?" is my verdict from the field notes.

| Row | Job | Setting | Time | Right? | Sections right? | What it left out or added |
|---|---|---|---|---|---|---|
| 1 | A: count C001's Open invoices | Haiku 5.5, medium | i can't count i think answer comes within 2 or 3 seconds | yes i also calculate the total it is right | n/a |  I also calculated it myself to check; the result was correct. |
| 3 | A: count C001's Open invoices | Sonnet 5.5, medium | it will take 1 or 2 seconds | i verify | n/a |  I also calculated it myself to check; the result was correct. |
| 5 | A: count C001's Open invoices | Opus 5.5, medium | within second | i verify | n/a |  I also calculated it myself to check; the result was correct. |
| 2 | B: Harbourline judgment from the policy | Haiku 5.5, medium | i can't count i think answer comes within 2 or 3 seconds | yes i checked credit-and-collection-policy.md document are claims are in the document | Yes |  Left out the second line of 4.1, and the third sentence of 4.3 (the Owner is told the same day) did not come. |
| 7 | B: Harbourline judgment (Retry) | Haiku 5.5, medium | within sencond | yes i read | Yes |  Left out the second line of 4.1, and the third sentence of 4.3 (the Owner is told the same day) did not come. |
| 4 | B: Harbourline judgment from the policy | Sonnet 5.5, medium | it will take 1 or 2 seconds | i checked | Yes |  Left out the second line of 4.1, and the third sentence of 4.3 (the Owner is told the same day) did not come. |
| 6 | B: Harbourline judgment from the policy | Opus 5.5, medium | within second | i checked file | Yes |  Left out the second line of 4.1, and the third sentence of 4.3 (the Owner is told the same day) did not come. |

### Which jobs is the cheaper setting good enough for?

Based on these tests, Haiku with medium effort is both effective and efficient.

### Which jobs need the stronger one?

For a long task with a big calculation, or where something has to be matched: where the task is very big, there is a lot to match, and the calculations should also be done by running code.

### What would always picking the strongest cost Copperleaf?

The cost would be that the usage limit runs out sooner and the token cost is also higher, and in the end a human still has to verify whether the work is right or not.
