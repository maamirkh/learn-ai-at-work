# Copperleaf month-end receivables report: October 2026

## Control totals

| Control total | Count | Total |
| --- | --- | --- |
| Open before the payments | 77 invoices | 65,832.94 |
| Payments in | 42 payments | 31,367.91 |
| Applied: exact match | 34 payments | 25,784.54 |
| Applied: confirmed by a person | 4 payments | 3,665.61 |
| **Applied in all** | 38 payments | 29,450.15 |
| **Open now** (rows out) | 39 invoices | 36,382.79 |
| **Unallocated** (needs a person) | 5 payments | 1,917.76 |

A payment applied only in part counts as applied and as unallocated.

## Needs a person: unallocated payments

| Payment | Row in the payments file | Payer | Reference | Received | Unallocated | Why |
| --- | --- | --- | --- | --- | --- | --- |
| PAY-9040 | 7 | Quarry Lane Café | INV-4122 | 152.91 | 152.91 | that invoice is already paid |
| PAY-9041 | 22 | KESTREL EVENTS LTD | KESTREL 2211 | 640.00 | 640.00 | the reference is not one invoice number in our list |
| PAY-9036 | 27 | Station Square Kiosks | INV-4242 | 401.05 | 120.00 | the part no confirmed correction places on an invoice |
| PAY-9042 | 38 | Little Fern Café | INV-9999 | 212.40 | 212.40 | the reference is not one invoice number in our list |
| PAY-9039 | 43 | Sunny Side Diner | INV-4215 | 792.45 | 792.45 | that invoice is already paid |

## What this report was made from

- Run date: Monday 2 November 2026. Every figure is as of this date.
- Files: `copperleaf/invoices.csv`, `copperleaf/payments-week-44.csv`, `copperleaf/customers.csv`, `corrections.csv` (5 rows, each confirmed by a person)
- Policy: Credit and Collections Policy, version 4.0
- Made by `build_report.py`

## Total open by age

| Days overdue | Invoices | Open |
| --- | --- | --- |
| not yet due | 24 | 18,028.55 |
| 1-30 | 10 | 11,946.45 |
| 31-60 | 3 | 3,908.97 |
| 61-90 | 1 | 1,414.76 |
| over 90 | 0 | 0.00 |
| disputed (not in a band) | 1 | 1,084.06 |
| **Total open** | 39 | 36,382.79 |

## Five largest balances against their credit limits

| Customer | Balance | Credit limit | Share of limit |
| --- | --- | --- | --- |
| Harbourline Hotels Group | 10,211.79 | 25,000.00 | 40.8% |
| The Lantern Room | 6,484.91 | 7,000.00 | 92.6% |
| Westgate College Catering | 4,699.53 | 15,000.00 | 31.3% |
| Maple Court Care Home | 2,417.84 | 7,000.00 | 34.5% |
| Saltmarsh Inn | 2,157.01 | 10,000.00 | 21.6% |

## Accounts that meet the hold rule (policy 4.1)

Proposals only: the Finance Manager approves a hold (policy 4.3).

| Customer | The 4.1 line it meets | The figure that triggers it |
| --- | --- | --- |
| Harbourline Hotels Group | "any invoice is more than **60 days overdue**" | INV-4141, 72 days overdue, 1,414.76 open |

Closest to each trigger without meeting it:

- Oldest invoice not over 60 days: INV-4161, Harbourline Hotels Group, 58 days overdue
- Highest share of a limit: The Lantern Room, 6,484.91 against 7,000.00, 92.6%

## Invoices at the 45-day final-notice stage (policy 5.1)

Only the Finance Manager signs and sends a final notice.

| Invoice | Customer | Days overdue | Open |
| --- | --- | --- | --- |
| INV-4161 | Harbourline Hotels Group | 58 | 1,115.12 |
