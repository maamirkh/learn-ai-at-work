# Step 06: review rounds

## Round 1

| Control totals (rows of `figures.csv`) | Count | Total |
| --- | ---: | ---: |
| Records in | 40 | 36,878.25 |
| Rows out (used in the summary's totals) | 40 | 36,878.25 |
| Handled (days overdue and age band worked out again, and agreed) | 40 | 36,878.25 |
| Needs a person: rows | 0 | 0.00 |

**Left for a person:** no row, but one statement. The summary says Harbourline Hotels Group's hold "is not yet approved". It rests on INV-4141 (1,414.76, 72 days overdue) and the C001 row of `customers.csv` (status "Active - under review"). Neither shows whether anyone has approved a hold, so Rosa needs to confirm it.

**Result: not finished.** Criterion 5 is graded 1, because the page runs over one page. No figure is wrong.

### Grades

| Criterion | Grade | Line that earns or loses it | Why |
| --- | :---: | --- | --- |
| 1. Total owed and overdue | **3** | "It is shown separately, and not counted in the overdue total, because reminders stop on a disputed invoice until the dispute is settled (section 6.2)." | The three bands, not yet due and disputed each have a line, the lines add up to the total owed, and this line says why the disputed amount is separate. |
| 2. Largest single exposure | **3** | "Harbourline Hotels Group owes the most: **10,211.79**, against a credit limit of **25,000**." | Right customer, full balance and limit. The table under it splits the balance by age band and adds up. |
| 3. What the policy does about late accounts | **3** | "A hold is due under section 4.1 but is not yet approved." | Sections 5.1, 4.1, 4.2 and 4.3 are all covered and shown, no superseded rule is used, and the one account over 60 days is named with its hold due, not in place. |
| 4. True to the sources | **2** | "A hold is due under section 4.1 but is not yet approved." | Every figure and policy rule matches its source. It misses a 3 because no source the page names supports "not yet approved". The Sources line says `customers.csv` was used for the "credit limit only". |
| 5. Clear to a bank without help | **1** | "**60 days:** the account is placed on hold, under the rules below." | This is where page 2 starts at Word's default-style layout (12 point, 1 inch margins). The page also ran to two pages at 11 and 10.5 point on A4 with 2 cm margins, and fitted on one only at 10 point with tightened spacing. Length alone sets this grade: the opening, headings, job titles and plain words are otherwise good. |

### The three changes that would most improve it

1. **Get it onto one page at a normal text size.** Fold "Account due for a hold" into "Largest single exposure", since both are about Harbourline, and put the five reminder steps in a shorter form. Keep the section number on every rule.
2. **Support "not yet approved", or change it.** Have Rosa confirm it, and name what it rests on in the Sources line. If it can't be confirmed, say only that a hold is due under section 4.1 and needs the Finance Manager's approval (section 4.3).
3. **Make the meaning of "overdue" fit the total.** The page says "Overdue means past the due date and not fully paid", but the disputed invoice is 33 days past due and unpaid, and is left out of 17,765.64. By that wording a bank would expect 18,849.70 (17,765.64 + 1,084.06). Add "disputed invoices are shown separately" to the opening.

### Figures checked

Checked against `step-04-three-deliverables/work/claude/figures.csv`, as of 2 November 2026. Every total was added up again from its rows.

| Figure in the summary | Worked out from the source | Result |
| --- | ---: | --- |
| Total owed 36,878.25 | 36,878.25 | Agrees |
| Total overdue 17,765.64 | 17,765.64 | Agrees |
| 1 to 30 days 12,441.91 | 12,441.91 | Agrees |
| 31 to 60 days 3,908.97 | 3,908.97 | Agrees |
| 61 to 90 days 1,414.76 | 1,414.76 | Agrees |
| Not yet due 18,028.55 | 18,028.55 | Agrees |
| Disputed 1,084.06, one invoice, 33 days past due | 1,084.06 (INV-4199, 33 days) | Agrees |
| Nothing more than 90 days overdue | Oldest is 72 days | Agrees |
| Harbourline owes the most, 10,211.79 | 10,211.79 (next is 6,484.91) | Agrees |
| Harbourline, all of it overdue | No row not yet due or disputed | Agrees |
| Harbourline 1 to 30 days 5,098.13 | 5,098.13 | Agrees |
| Harbourline 31 to 60 days 3,698.90 | 3,698.90 | Agrees |
| Harbourline 61 to 90 days 1,414.76 | 1,414.76 | Agrees |
| Only invoice more than 60 days overdue: 1,414.76, 72 days | 1,414.76 (INV-4141, 72 days) | Agrees |
| Harbourline credit limit 25,000 | Not in `figures.csv`; 25000 in `copperleaf/customers.csv` | Agrees |

Other files used: `goal.md` (criteria), `bank-summary.md` (the page reviewed), `copperleaf/policies/credit-and-collections-policy.md` version 4.0 (policy statements), and `copperleaf/customers.csv` (credit limit and account status).

## Round 2

| Control totals (rows of `figures.csv`) | Count | Total |
| --- | ---: | ---: |
| Records in | 40 | 36,878.25 |
| Rows out (used in the summary's totals) | 40 | 36,878.25 |
| Handled (days overdue and age band worked out again, and agreed) | 40 | 36,878.25 |
| Needs a person: rows | 0 | 0.00 |

**Left for a person:** no row, but one question. Has a hold on Harbourline Hotels Group already been approved? It rests on INV-4141 (1,414.76, 72 days overdue) and the C001 row of `customers.csv` (status "Active - under review"). The sources don't say, so Rosa needs to.

**Result: every criterion is graded 2 or 3, and no figure is wrong.** That meets the "finished when" test in `goal.md`. A person still checks every fact before Rosa signs.

### Grades

| Criterion | Round 1 | Round 2 | Line that earns or loses it | Why |
| --- | :---: | :---: | --- | --- |
| 1. Total owed and overdue | 3 | **3** | "It is shown separately, and not counted in the overdue total, because reminders stop on a disputed invoice until the dispute is settled (section 6.2)." | Every band, not yet due and disputed have a line, the lines add up to the total owed, and the disputed amount is explained. |
| 2. Largest single exposure | 3 | **3** | "Harbourline Hotels Group owes the most: **10,211.79**, against a credit limit of **25,000**." | Right customer, full balance and limit. The balance is now split by age band in its own column of the main table, and adds up. |
| 3. What the policy does about late accounts | 3 | **2** | "A hold is due under section 4.1 and needs the Finance Manager's approval (section 4.3)." | All the rules are still covered, with their sections. The top grade also asks the page to say the hold is "not yet approved", and it no longer does. This follows from the wording Round 1 suggested, not from a mistake by the writer. |
| 4. True to the sources | 2 | **3** | "A hold is due under section 4.1 and needs the Finance Manager's approval (section 4.3)." | The unsupported "not yet approved" is gone, and this sentence rests on the policy and INV-4141. Every figure and policy statement matches its source, and there are no opinions or promises. |
| 5. Clear to a bank without help | 1 | **2** | "It is the only customer with an invoice more than 60 days overdue: 1,414.76, at 72 days." | It now fits one page at 11 point (A4, 2 cm margins, 4 point paragraph spacing). It misses a 3 because the account due for a hold sits under "Largest single exposure", where the heading doesn't point to it. |

One-page test: it also fits at 10.5 point with default spacing, but still runs to two pages at 12 point with 2.54 cm margins, and at 11 point with default spacing. Set the layout when the page is made into a PDF or Word file, and check the page count.

### What changed since Round 1

- The Harbourline table became a second column in the main table.
- "Account due for a hold" was folded into "Largest single exposure".
- The five reminder steps became one paragraph, and the hold rules another.
- "Not yet approved" became "needs the Finance Manager's approval (section 4.3)".
- "Disputed invoices are shown separately" was added to the meaning of "overdue".

All of these answer the three changes Round 1 asked for.

### Changes that would still improve it (optional)

1. **Make the hold findable from a heading.** For example, "Largest single exposure, and the account due for a hold". This would lift criterion 5.
2. **State the hold's status once Rosa confirms it,** and name what it rests on in the Sources line. This would lift criterion 3 without lowering criterion 4.
3. **Fix the layout at 11 point with 2 cm margins and 4 point spacing,** so that the bank's copy stays on one page.

### Figures checked

Checked against `step-04-three-deliverables/work/claude/figures.csv`, as of 2 November 2026. Every total was added up again from its rows.

| Line in the summary's table | All customers | Harbourline Hotels Group | Result |
| --- | ---: | ---: | --- |
| 1 to 30 days overdue | 12,441.91 | 5,098.13 | Agrees |
| 31 to 60 days overdue | 3,908.97 | 3,698.90 | Agrees |
| 61 to 90 days overdue | 1,414.76 | 1,414.76 | Agrees |
| Total overdue | 17,765.64 | 10,211.79 | Agrees |
| Not yet due | 18,028.55 | 0.00 | Agrees |
| Disputed | 1,084.06 | 0.00 | Agrees |
| Total owed | 36,878.25 | 10,211.79 | Agrees |

Also agreed: the disputed invoice is INV-4199, 33 days past due. INV-4141 (1,414.76, 72 days) is the oldest invoice and the only one more than 60 days overdue. Harbourline's limit of 25,000 isn't in `figures.csv`, and matches `copperleaf/customers.csv`.

Other files used: `goal.md` (criteria), `bank-summary.md` (the page reviewed), `copperleaf/policies/credit-and-collections-policy.md` version 4.0 (policy statements), and `copperleaf/customers.csv` (credit limit and account status).

## Round 3

| Control totals (rows of `figures.csv`) | Count | Total |
| --- | ---: | ---: |
| Records in | 40 | 36,878.25 |
| Rows out (used in the summary's totals) | 40 | 36,878.25 |
| Handled (days overdue and age band worked out again, and agreed) | 40 | 36,878.25 |
| Needs a person: rows | 0 | 0.00 |

**Left for a person:** no row, but the same question as Round 2. Has a hold on Harbourline Hotels Group already been approved? It rests on INV-4141 (1,414.76, 72 days overdue) and the C001 row of `customers.csv` (status "Active - under review"). The sources don't say, so Rosa needs to.

**Result: finished.** Every criterion is graded 2 or 3, no figure is wrong, and this is the third and last round in `goal.md`. A person now checks every fact before Rosa signs.

### Grades

| Criterion | Round 1 | Round 2 | Round 3 | Line that earns or loses it | Why |
| --- | :---: | :---: | :---: | --- | --- |
| 1. Total owed and overdue | 3 | 3 | **3** | "It is shown separately, and not counted in the overdue total, because reminders stop on a disputed invoice until the dispute is settled (section 6.2)." | Every band, not yet due and disputed have a line, the lines add up to the total owed, and the disputed amount is explained. |
| 2. Largest single exposure | 3 | 3 | **3** | "Harbourline Hotels Group owes the most: **10,211.79**, against a credit limit of **25,000**." | Right customer, full balance and limit, split by age band in the main table and adding up. |
| 3. What the policy does about late accounts | 3 | 2 | **2** | "A hold is due under section 4.1 and needs the Finance Manager's approval (section 4.3)." | All the rules are covered, with their sections. The top grade also asks the page to say the hold is "not yet approved". It rightly doesn't, because nobody has confirmed that. |
| 4. True to the sources | 2 | 3 | **3** | "A hold is due under section 4.1 and needs the Finance Manager's approval (section 4.3)." | This sentence rests on the policy and INV-4141. Every figure and policy statement matches its source, and there are no opinions or promises. |
| 5. Clear to a bank without help | 1 | 2 | **3** | "## Largest single exposure, and the account due for a hold" | The heading now points to the hold, so every answer can be found from a heading. The page opens with the total owed and the overdue total, and fits one page in the layout below. |

One-page test: same result as Round 2. It fits one A4 page at 11 point with 2 cm margins and 4 point paragraph spacing, or at 10.5 point with default spacing. It runs to two pages at 11 point with default spacing, and at 12 point with 2.54 cm margins. The grade for criterion 5 depends on using a layout that fits.

### What changed since Round 2

One line: the heading "Largest single exposure" became "Largest single exposure, and the account due for a hold". Nothing else changed.

### What is left

1. **Rosa confirms whether the hold has been approved.** If it hasn't, the page can say "not yet approved" and name what that rests on in the Sources line. That would lift criterion 3 to a 3.
2. **Set the layout when the bank's copy is made,** and check that it is one page.

Only two of the three usual changes are listed, because nothing else on the page falls short of the criteria.

### Figures checked

Checked against `step-04-three-deliverables/work/claude/figures.csv`, as of 2 November 2026. Every total was added up again from its rows.

| Line in the summary's table | All customers | Harbourline Hotels Group | Result |
| --- | ---: | ---: | --- |
| 1 to 30 days overdue | 12,441.91 | 5,098.13 | Agrees |
| 31 to 60 days overdue | 3,908.97 | 3,698.90 | Agrees |
| 61 to 90 days overdue | 1,414.76 | 1,414.76 | Agrees |
| Total overdue | 17,765.64 | 10,211.79 | Agrees |
| Not yet due | 18,028.55 | 0.00 | Agrees |
| Disputed | 1,084.06 | 0.00 | Agrees |
| Total owed | 36,878.25 | 10,211.79 | Agrees |

Also agreed: the disputed invoice is INV-4199, 33 days past due. INV-4141 (1,414.76, 72 days) is the oldest invoice and the only one more than 60 days overdue. Harbourline's limit of 25,000 isn't in `figures.csv`, and matches `copperleaf/customers.csv`.

Other files used: `goal.md` (criteria), `bank-summary.md` (the page reviewed), `copperleaf/policies/credit-and-collections-policy.md` version 4.0 (policy statements), and `copperleaf/customers.csv` (credit limit and account status).
