"""Build Copperleaf's month-end receivables report. Follows instructions.md.

Run it with the run date:  python build_report.py 2026-11-02
It only reads the client files. It writes one report and never sends anything.
"""
import argparse
import csv
import re
from datetime import date, timedelta
from decimal import Decimal
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
BANDS = ["not yet due", "1-30", "31-60", "61-90", "over 90"]
# Money stays in Decimal, because ordinary computer fractions can lose a cent.
ZERO = Decimal("0.00")


def read(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def money(x):
    return f"{x:,.2f}"


def total(values):
    return sum(values, ZERO)


def band(days):
    for limit, name in ((0, BANDS[0]), (30, BANDS[1]), (60, BANDS[2]), (90, BANDS[3])):
        if days <= limit:
            return name
    return BANDS[4]


def table(heads, rows):
    if not rows:
        return ["None.", ""]
    lines = ["| " + " | ".join(heads) + " |", "|" + " --- |" * len(heads)]
    return lines + ["| " + " | ".join(str(c) for c in r) + " |" for r in rows] + [""]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("run_date", type=date.fromisoformat)
    ap.add_argument("--payments", default="copperleaf/payments-week-44.csv")
    ap.add_argument("--out", help="save the report somewhere else")
    args = ap.parse_args()
    run = args.run_date

    policy = (ROOT / "copperleaf/policies/credit-and-collections-policy.md").read_text(encoding="utf-8")
    version = re.search(r"\| Version \| (.+?) \|", policy).group(1)
    customers = {c["customer_id"]: c for c in read(ROOT / "copperleaf/customers.csv")}
    payments = read(ROOT / args.payments)
    corrections = read(HERE / "corrections.csv")

    invoices = {}
    for i in read(ROOT / "copperleaf/invoices.csv"):
        i["open"] = Decimal(i["amount"]) - Decimal(i["amount_paid"])
        i["name"] = customers[i["customer_id"]]["name"]
        i["days"] = (run - date.fromisoformat(i["due_date"])).days
        invoices[i["invoice_no"]] = i
    before = [i["open"] for i in invoices.values() if i["open"] > 0]

    by_id = {}
    for row, p in enumerate(payments, start=2):  # row 1 of the file is the heading
        p.update(row=row, left=Decimal(p["amount"]), exact=ZERO, confirmed=ZERO)
        if p["payment_id"] in by_id:
            raise SystemExit(f"{p['payment_id']} is in the payments file twice. A person must look.")
        by_id[p["payment_id"]] = p

    # Confirmed corrections go first, because a person's decision beats a match.
    # A correction that can't be right stops the run, so it is never half applied.
    for c in corrections:
        p, i = by_id.get(c["payment_id"]), invoices.get(c["invoice_no"])
        amount = Decimal(c["amount"])
        if not c["confirmed_by"].strip() or not p or not i or not ZERO < amount <= min(p["left"], i["open"]):
            raise SystemExit(f"Correction {c['payment_id']} to {c['invoice_no']} doesn't fit. A person must look.")
        i["open"] -= amount
        p["left"] -= amount
        p["confirmed"] += amount

    held = []
    for p in payments:
        i = invoices.get(p["reference"].strip())
        if p["confirmed"]:
            reason = "the part no confirmed correction places on an invoice"
        elif not i:
            reason = "the reference is not one invoice number in our list"
        elif i["name"] != p["payer_name"].strip():
            reason = "the payer is not the customer on that invoice"
        elif i["open"] == 0:
            reason = "that invoice is already paid"
        elif i["status"] == "Disputed":
            reason = "that invoice is disputed"
        elif i["open"] != p["left"]:
            reason = f"the amount is not the {money(i['open'])} open on that invoice"
        else:
            p["exact"], p["left"], i["open"] = p["left"], ZERO, ZERO
        if p["left"] > 0:
            held.append((p, reason))

    still_open = [i for i in invoices.values() if i["open"] > 0]
    disputed = [i for i in still_open if i["status"] == "Disputed"]
    aged = [i for i in still_open if i["status"] != "Disputed"]
    exact = [p["exact"] for p in payments if p["exact"]]
    confirmed = [p["confirmed"] for p in payments if p["confirmed"]]
    applied = total(exact + confirmed)
    paid_in = total(Decimal(p["amount"]) for p in payments)
    open_now = total(i["open"] for i in still_open)
    unallocated = total(p["left"] for p, _ in held)

    # The report is not written unless the money adds up both ways.
    if total(before) - applied != open_now or applied + unallocated != paid_in:
        raise SystemExit("The control totals don't add up. No report written.")

    accounts = []
    for cid, c in customers.items():
        mine = [i for i in still_open if i["customer_id"] == cid]
        balance, limit = total(i["open"] for i in mine), Decimal(c["credit_limit"])
        if mine:
            accounts.append(dict(name=c["name"], id=cid, mine=mine, balance=balance, limit=limit,
                                 share=balance / limit * 100 if limit else Decimal("Infinity")))
    accounts.sort(key=lambda a: -a["balance"])

    holds = []
    for a in accounts:
        for i in a["mine"]:
            if i["days"] > 60:
                holds.append((a["name"], '"any invoice is more than **60 days overdue**"',
                              f"{i['invoice_no']}, {i['days']} days overdue, {money(i['open'])} open"))
        if a["share"] > 110:
            holds.append((a["name"], '"the balance is more than **10 percent over** the credit limit"',
                          f"{money(a['balance'])} against {money(a['limit'])}, {a['share']:.1f}%"))
    near_days = max((i for i in still_open if i["days"] <= 60), key=lambda i: i["days"], default=None)
    near_share = max((a for a in accounts if a["share"] <= 110), key=lambda a: a["share"], default=None)
    # From 45 days until the hold rule takes over; reminders stop for disputed invoices (policy 6.2).
    final = [i for i in aged if 45 <= i["days"] <= 60]

    # The report is for the month that ended before the run date.
    month = run.replace(day=1) - timedelta(days=1)
    out = [f"# Copperleaf month-end receivables report: {month:%B %Y}", "", "## Control totals", ""]
    out += table(["Control total", "Count", "Total"], [
        ["Open before the payments", f"{len(before)} invoices", money(total(before))],
        ["Payments in", f"{len(payments)} payments", money(paid_in)],
        ["Applied: exact match", f"{len(exact)} payments", money(total(exact))],
        ["Applied: confirmed by a person", f"{len(confirmed)} payments", money(total(confirmed))],
        ["**Applied in all**", f"{len(exact) + len(confirmed)} payments", money(applied)],
        ["**Open now** (rows out)", f"{len(still_open)} invoices", money(open_now)],
        ["**Unallocated** (needs a person)", f"{len(held)} payments", money(unallocated)]])
    out += ["A payment applied only in part counts as applied and as unallocated.", "",
            "## Needs a person: unallocated payments", ""]
    out += table(["Payment", "Row in the payments file", "Payer", "Reference", "Received", "Unallocated", "Why"],
                 [[p["payment_id"], p["row"], p["payer_name"], p["reference"], money(Decimal(p["amount"])),
                   money(p["left"]), why] for p, why in held])
    out += ["## What this report was made from", "",
            f"- Run date: {run:%A} {run.day} {run:%B %Y}. Every figure is as of this date.",
            f"- Files: `copperleaf/invoices.csv`, `{args.payments}`, `copperleaf/customers.csv`, "
            f"`corrections.csv` ({len(corrections)} rows, each confirmed by a person)",
            f"- Policy: Credit and Collections Policy, version {version}",
            "- Made by `build_report.py`", "", "## Total open by age", ""]
    rows = [[b, sum(band(i["days"]) == b for i in aged),
             money(total(i["open"] for i in aged if band(i["days"]) == b))] for b in BANDS]
    rows += [["disputed (not in a band)", len(disputed), money(total(i["open"] for i in disputed))],
             ["**Total open**", len(still_open), money(open_now)]]
    out += table(["Days overdue", "Invoices", "Open"], rows)
    out += ["## Five largest balances against their credit limits", ""]
    out += table(["Customer", "Balance", "Credit limit", "Share of limit"],
                 [[a["name"], money(a["balance"]), money(a["limit"]), f"{a['share']:.1f}%"] for a in accounts[:5]])
    out += ["## Accounts that meet the hold rule (policy 4.1)", "",
            "Proposals only: the Finance Manager approves a hold (policy 4.3).", ""]
    out += table(["Customer", "The 4.1 line it meets", "The figure that triggers it"], holds)
    out += ["Closest to each trigger without meeting it:", ""]
    if near_days:
        out.append(f"- Oldest invoice not over 60 days: {near_days['invoice_no']}, {near_days['name']}, "
                   f"{near_days['days']} days overdue")
    if near_share:
        out.append(f"- Highest share of a limit: {near_share['name']}, {money(near_share['balance'])} against "
                   f"{money(near_share['limit'])}, {near_share['share']:.1f}%")
    out += ["", "## Invoices at the 45-day final-notice stage (policy 5.1)", "",
            "Only the Finance Manager signs and sends a final notice.", ""]
    out += table(["Invoice", "Customer", "Days overdue", "Open"],
                 [[i["invoice_no"], i["name"], i["days"], money(i["open"])] for i in final])

    path = Path(args.out) if args.out else HERE / f"{month:%B}-report.md".lower()
    path.write_text("\n".join(out).rstrip() + "\n", encoding="utf-8")
    print(f"Saved {path}")


if __name__ == "__main__":
    main()
