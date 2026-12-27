# Brief: overnight statement pack, as of Monday 2 November 2026

This brief is the whole instruction. Prepare drafts only, for Rosa, the Finance Manager, to check and sign in the morning.

## Outcome

For every Copperleaf customer with at least one invoice past its due date on 2 November 2026: a statement of the account and, where section 5.1 of the policy calls for one, a draft for the highest stage reached.

## Context: use only these files

- `step-04-three-deliverables/work/claude/figures.csv`: open invoices, amounts and days overdue, already checked. Copy figures exactly as written and never round. Work out totals only by adding its rows.
- `copperleaf/customers.csv`: customer names and credit limits.
- `copperleaf/policies/credit-and-collections-policy.md`: version 4.0. Ignore the superseded rules in Appendix A.

An invoice is overdue when `days_overdue` is 1 or more. Use the file's days, not today's date.

## Rules

1. **Stage.** Each invoice's stage is the highest one its days have reached (5.1):

| Days overdue | Stage | What to draft | Who acts |
| --- | --- | --- | --- |
| 1 to 6 | none | Nothing; statement only | |
| 7 to 20 | 7 | Friendly reminder | Credit Controller |
| 21 to 34 | 21 | Second reminder, with the statement | Credit Controller |
| 35 to 44 | 35 | Notes for a phone call, not a letter | Credit Controller |
| 45 to 59 | 45 | Final notice | Credit Controller drafts; Finance Manager signs and sends (5.1, 11) |
| 60 or more | 60 | Hold proposal, an internal note | Credit Controller proposes; Finance Manager approves (4.3) |

2. **One draft per customer,** at the highest stage any of its undisputed invoices has reached. List every undisputed invoice 7 or more days overdue, each with its own stage.
3. **If the highest stage is 60,** write the hold proposal and also a final notice covering the customer's invoices as in rule 2. The final notice must not say the account is on hold. If the credit limit is above 10,000, the proposal says the Owner is told the same day (4.3).
4. **Disputed invoices** (`age_band` is `disputed`) are never chased (6.2). Show them on the statement marked "in dispute". Chase the customer's other invoices as normal.
5. **Quote the policy.** Above each draft, name the stage and section, and quote the policy line it follows.
6. **Privacy (10.2).** Address each letter to the customer's accounts team. Include no contact names, email addresses, phone numbers or bank details.
7. **Signatures** stay blank, by role: "Credit Controller" or "Finance Manager".
8. **Don't guess.** Anything that doesn't fit the policy, or that these files can't answer, goes under "Needs a person".

## Format

Write everything in `step-07-overnight-client-job/work/statement-pack/`.

**One file per customer,** named `<customer_id>-<short-name>.md`. The short name is the customer name in lower case, with hyphens for spaces, "and" for "&", and no accents or full stops, such as `C001-harbourline-hotels-group.md`. In this order:

1. **Statement:** customer name and ID, the as-of date, then every open invoice, including those not yet due: number, invoice date, due date, amount open, days overdue, and status (overdue, in dispute or not yet due). Then the undisputed overdue total, the amount in dispute, the amount not yet due, and the balance, which is all three added together. Say that payments and credits aren't listed separately because the source files don't show them.
2. **Draft,** if any, headed "DRAFT, NOT SENT".
3. **Fact-check list (internal, not part of the letter):** every figure and policy claim in the statement and draft on its own line, with its exact source (file and row, or section and quoted line) and an empty "Confirmed by me" column. Under it, list every statement that no source supports.

**`index.md`,** in this order:

1. **Control totals,** before any other text, each as a count and a total: records in (every row of `figures.csv`); rows out (overdue invoices in the pack); handled (every row not left for a person); needs a person (invoices left for a person). Handled plus needs a person must equal records in. Then the number of customers in the pack, and the disputed amount on its own.
2. **Needs a person:** every disputed invoice and anything else left for a person, each with the input rows it rests on.
3. **Customers:** one row per customer: ID, name, balance overdue (including any amount in dispute), each overdue invoice with its stage, and file name.
4. **Invoices:** one row per overdue invoice: number, customer ID, customer name, amount open, days overdue, and stage (7, 21, 35, 45, 60, "none" or "in dispute").
5. **Sources:** the files used, and the date the figures are as of.

## Constraints

- Draft only. Send nothing and contact nobody.
- Change no file outside `step-07-overnight-client-job/work/statement-pack/`.

## Before you finish, check

- There is one file for each customer with an overdue invoice, and no others.
- The Invoices table adds up to rows out, and so do the customers' overdue balances.
- No disputed invoice, and none under 7 days overdue, is in a draft.
