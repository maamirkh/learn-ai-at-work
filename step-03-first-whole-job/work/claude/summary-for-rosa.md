# Week 44 payments: matching summary for Rosa

Prepared for Rosa, Finance Manager. Payments received 26 to 30 October 2026, matched against `copperleaf/invoices.csv` (the ledger before last week's payments) and `copperleaf/customers.csv`. Rule used: a payment is matched only when the payer is the invoice's customer, the reference is one invoice number, and the amount equals what is still open on that invoice (policy section 8). Anything else needs a person.

## Control totals

| Check | Count | Total (amount as given in the file) |
|---|---|---|
| Payments in (`payments-week-44.csv`) | 42 | 31,367.91 |
| Rows out (`payment-matches.csv`) | 42 | 31,367.91 |
| Matched | 34 | 25,784.54 |
| Needs a person | 8 | 5,583.37 |

Matched plus needs a person equals payments in: 25,784.54 + 5,583.37 = 31,367.91. Rows out equals payments in: 34 + 8 = 42. The amount applied is 25,784.54, the same as the matched total. Nothing is applied to a payment that needs a person (amount applied 0.00).

How these were worked out: a script read the three files and added up the payments and the rows; the open balance on each invoice is `amount` minus `amount_paid`. Each matched row was checked with the script for the payer, the invoice status (Open) and the open balance equal to the payment. The 8 exceptions were checked by hand against the same files. The figures were not taken from any AI's own arithmetic.

## Payments that need a person

| Payment | Payer | Amount | What I think it is | What Rosa should do |
|---|---|---|---|---|
| PAY-9040 | Quarry Lane Café | 152.91 | Probably a repeat of an earlier payment: INV-4122 is already Paid in full. | Check the bank for a second 152.91 from Quarry Lane. If it is a duplicate, hold it as unallocated and ask Ben to contact the customer (policy 8.2). |
| PAY-9035 | Bluebell Tea House | 50.49 | A part payment on INV-4247, which is open for 100.99. | Ask Ben to contact Bluebell Tea House (within 5 working days, policy 8.2) to confirm what the 50.49 is for. Do not apply it. |
| PAY-9041 | KESTREL EVENTS LTD | 640.00 | Payer is not one of our customers, and the reference "KESTREL 2211" is not an invoice number. | Ben confirms whether Kestrel Events is a customer or a stray payment. Keep it unallocated. |
| PAY-9036 | Station Square Kiosks | 401.05 | Exactly 120.00 more than INV-4242 (281.05). Overpayment or a mistyped amount. | Keep the 281.05 question open with Ben. Ben contacts Station Square (policy 8.2). Any refund of the 120.00 needs your approval and goes only to the bank account on file (policy 8.3). |
| PAY-9037 | Riverside Deli | 495.46 | Reference says "OCT STATEMENT", not an invoice. The amount equals open INV-4220 exactly, but that is a guess. | Ben asks Riverside Deli which invoice it pays. Do not apply it to INV-4220 without their answer. |
| PAY-9038 | Westgate College Catering | 2,838.61 | One payment covering two open invoices: INV-4256 (1,442.92) plus INV-4197 (1,395.69) add up exactly. | Decide whether to apply it to both invoices. The reference names two invoices, so the matching rule did not apply it. Record the decision with the customer's remittance advice. |
| PAY-9042 | Little Fern Café | 212.40 | Reference INV-9999 is not in the ledger. Little Fern has no open invoice for 212.40. | Ben asks Little Fern which invoice it pays. Keep it unallocated until then. |
| PAY-9039 | Sunny Side Diner | 792.45 | A second payment for INV-4215 (792.45), which PAY-9001 already matched three days earlier. | Check the bank for two payments of 792.45 from Sunny Side Diner. If there is only one, keep this one as unallocated and ask Ben. |

## Notes

- Nothing has been applied, sent, or changed in the ledger. The copperleaf folder is unchanged.
- Customer emails were not used for matching. They are information only (policy 10.3).
- Full row-by-row results are in `payment-matches.csv` in this folder.
