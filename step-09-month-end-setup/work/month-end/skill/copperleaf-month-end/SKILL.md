---
name: copperleaf-month-end
description: Use when asked to run or rerun Copperleaf's month-end receivables report for a run date. Runs the checked script, checks the totals, lists what needs a person, and stops. Never sends.
---

# Copperleaf month-end report

All paths start at the top of the `learn-ai-at-work` folder. The job's files are in `step-09-month-end-setup/work/month-end/`.

1. **Get the run date.** If the request doesn't give one, ask for it. Never guess it.
2. **Read `instructions.md`.** Its rules apply to the whole run. If a file it names is missing, stop and say which.
3. **Run the script** with the run date, from the top folder: `python3 step-09-month-end-setup/work/month-end/build_report.py 2026-11-02` (use `python` where `python3` isn't found). Never change the script, the corrections file or the client files during a run. If the script stops with a message, show the message and stop. Never work out the figures another way.
4. **Check that the totals add up** in the report it wrote:
   - open before the payments, minus applied, equals open now;
   - applied, plus unallocated, equals payments in;
   - the bands, plus disputed, equal the total open.
5. **Report in the chat,** in this order: the control totals, every unallocated payment with its row, then the holds proposed, the final notices due, and the report's path.
6. **Stop.** Never send, pay or delete anything, and never contact a customer. A person decides every item on the list. A new correction goes into `corrections.csv` only after a named person has confirmed it.
