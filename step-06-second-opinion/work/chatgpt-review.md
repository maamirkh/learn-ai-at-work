# Made by: Claude incognito chat
# Second review: bank-summary.md

**No figure is wrong.** I recalculated every total in the summary from `figures.csv`, and all match to the penny. The due dates, days overdue and age bands are also right, and every section reference points to a rule in force. The points below concern wording, gaps and things I couldn't check.

## Fix or decide before signing

### 1. No currency is given

> "Customers owe Copperleaf Supply **36,878.25**."

No amount on the page has a currency, including the credit limit. Neither source states one, so someone at Copperleaf must supply it. *Certain it's missing.*

**Decision:** *accepted*: currency USD. The summary now says "All amounts are in US dollars (USD)."

### 2. The definition of "overdue" doesn't match the overdue total

> "Overdue means past the due date and not fully paid; disputed invoices are shown separately."

The disputed invoice is 33 days past due and unpaid, so it meets this definition (also the policy's, Appendix B), but 17,765.64 leaves it out. Everything past due comes to 18,849.70. Your goal requires the separate line, so the treatment is right. However, the opening never says the total excludes a past-due invoice; that only comes below the table. *Very sure of the mismatch; fairly sure it could mislead a lender.*

**Decision:** *accepted*

### 3. The policy doesn't support the reason given for the disputed amount

> "...not counted in the overdue total, because reminders stop on a disputed invoice until the dispute is settled (section 6.2)."

Section 6.2 only stops reminders. It doesn't say disputed invoices are left out of overdue totals, so this is a presentation choice credited to the policy. *Very sure.*

**Decision:** *accepted*

### 4. The status of the hold is unclear

> "A hold is due under section 4.1 and needs the Finance Manager's approval (section 4.3)."

- **Not explicit:** this implies the hold isn't approved, but doesn't say so. Criterion 3 needs "due but not yet approved" for a grade of 3. *Very sure.*
- **Not evidenced:** neither source I have records whether a hold has been proposed or approved. *Certain.*
- **Likely question:** the invoice is at 72 days, while the schedule puts the hold at 60. The page doesn't explain the delay, so the bank may ask. *Fairly sure.*

**Decision:** *accepted*: the summary now says "Approval is not confirmed."

## Check against something I don't have

### 5. The credit limit

> "against a credit limit of **25,000**"

`customers.csv` wasn't included, so I can't confirm this. *Certain it's unverified; no sign that it's wrong.*

**Decision:** *checked, not a problem*: `customers.csv` gives 25000 for Harbourline Hotels Group.

### 6. One-page length

I can't judge this from the text file. Check the printed or PDF version. *Probably fits.*

**Decision:** *checked, not a problem*: fits one A4 page at 11 point, 2 cm margins and 4 point spacing; check again in the PDF.

## Minor

### 7. Two different hold triggers

> "...and the account placed on hold, under the rules below, at 60."

The next paragraph says "more than 60 days". The policy has the same inconsistency (5.1 and 4.1), and "under the rules below" only partly resolves it. *Sure of the inconsistency; low impact.*

**Decision:** *rejected*: the policy itself is worded this way in 5.1 and 4.1.

### 8. The Owner's role isn't linked to Harbourline

> "If the customer's credit limit is above 10,000, the Owner is told the same day (section 4.3)."

At a 25,000 limit this applies to Harbourline, but the reader has to work that out. *Sure; optional.*

**Decision:** *rejected*: the rule is already in the summary, and the point is optional.

### 9. The date

> "**As of Monday 2 November 2026**"

This is correct and matches the goal, but it is now 24 December. If the page is going out now, the balances and hold status may have changed. *Certain of the gap; whether it matters depends on when it is sent.*

**Decision:** *checked, not a problem*: `goal.md` asks for the position as of 2 November 2026.

## Against the goal

I see nothing that forces a grade of 1, provided the credit limit checks out. Points 3 and 4 count against a 3 on criteria 4 and 3 respectively. Points 1 and 2 weaken criterion 5, though its wording doesn't mention currency.