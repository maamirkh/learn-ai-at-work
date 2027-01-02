# Standing instructions: Copperleaf's month-end receivables report

## Inputs

- `copperleaf/invoices.csv`
- `copperleaf/payments-week-44.csv`
- `copperleaf/customers.csv` (the only source of credit limits, policy 3.2)
- `copperleaf/policies/credit-and-collections-policy.md`, version 4.0
- `step-09-month-end-setup/work/month-end/corrections.csv`
- The run date, given at each run

## Rules

1. **Apply a payment** only when its payer, reference and amount match one open invoice exactly, or when `corrections.csv` confirms it (policy 8.1). Never guess.
2. **Hold everything else as unallocated**, including any part of a confirmed payment that `corrections.csv` doesn't place on an invoice. List each one.
3. **Age every open invoice** as of the run date: days overdue = run date minus due date. Zero or less is not yet due. The bands are not yet due, 1-30, 31-60, 61-90 and over 90.
4. **Keep disputed invoices out of the bands.** Show them on their own line. They still count in the total open.
5. **Propose a hold** only when an account meets policy 4.1. The Finance Manager approves it (policy 4.3).
6. **Draft only.** Never send, pay or delete anything, and never contact a customer.

## The top of the report, in this order

1. The control totals: open before the payments, applied, open now, and unallocated, each as a count and a total. Then every item left for a person, with its input row.
2. The run date, the files used and the policy version.
