# Goal: one-page summary for Copperleaf's bank

**Goal.** On one page, the bank can see what Copperleaf's customers owed as of Monday 2 November 2026, how much of it is late, who owes the most, and what Copperleaf does about late accounts. Rosa can sign it because every figure and policy statement matches its source.

**Reader.** A lender deciding whether to renew the overdraft, who knows finance but not Copperleaf.

**Sources.** `step-04-three-deliverables/work/claude/figures.csv` and `copperleaf/policies/credit-and-collections-policy.md` (version 4.0). One figure only, the largest customer's credit limit, comes from `copperleaf/customers.csv`.

**Finished when** every criterion is graded 2 or 3, or after three rounds. A wrong figure must be fixed, whatever the grades. A person then checks every fact before Rosa signs.

| Criterion | 1: not yet | 2: meets | 3: exceeds |
| --- | --- | --- | --- |
| **1. Total owed and overdue** | The total owed, the overdue total or an age band is missing, or the disputed invoice is counted in a band. | Gives the total owed, the overdue total, and the amounts 1 to 30, 31 to 60 and 61 to 90 days overdue. Not yet due and disputed amounts have their own lines. | Also laid out so the bank can add the lines up to the total owed, with a few words on why the disputed amount is separate. |
| **2. Largest single exposure** | Missing, the wrong customer, one large invoice instead of everything the customer owes, or no credit limit. | Names the customer that owes the most, its full balance and its credit limit. | Also splits that balance by age band, adding up to the full balance. |
| **3. What the policy does about late accounts** | Leaves out the reminders or the hold, uses a superseded rule (Appendix A), or says a hold is in place when it is only due. | Covers the reminder steps (5.1), both hold tests (4.1), no new deliveries on credit during a hold (4.2), and who approves it and who is told (4.3). Each rule shows its section. | Also names any account with an invoice more than 60 days overdue, and says its hold is due but not yet approved. |
| **4. True to the sources** | Any figure is wrong, rounded or not traceable, or any policy statement says more or less than the policy. | Every figure is in `figures.csv` or adds up from it, to the penny, except the largest customer's credit limit, which matches `customers.csv`. Every policy statement matches a rule in force. The page gives the 2 November 2026 date and names its sources, including `customers.csv`. | Also has no unsupported sentence at all, including opinions such as "low risk" or promises about when customers will pay. |
| **5. Clear to a bank without help** | Runs over one page, or uses an internal term, code or staff first name without explaining it. | Fits on one page. Uses job titles and plain words, and says what "overdue" means. File names appear only in the Sources line. | Also opens with the total owed and the overdue total, and every other answer can be found from its heading alone. |
