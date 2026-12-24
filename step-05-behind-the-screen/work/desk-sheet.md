# Desk sheet: where the AI works and who signs

For Rosa, Finance Manager. Setup as seen on 23 December 2026.

**In short:** the AI drafts, and a person checks and sends. It has no email connector, but a rule in its instructions is not a lock.

## Where the work runs

- The work runs in this Claude project, on the files in one folder on the project owner's computer. That computer must be on, with the Claude desktop app open.
- Claude also uses a borrowed cloud desk: a temporary workspace that gets cleared. Anything left only there is lost, so results are saved in the step's `work` folder on the computer.

## What it can reach

- **Folder:** `D:\Github-repos\learn-ai-at-work`, and no other folder on the computer.
- **Connector:** Agent Factory System of Record, which reads the course book. It is the only one connected. There is no email connector.
- **Web:** it can search the web and open pages.
- **Claude's own tools:** documents, web pages, and tools for Chrome and desktop apps. The Chrome and app tools are untested here. If they work, they could reach an account that is already signed in.

## What it may never do

The project instructions say:

> "Never send, email, message, pay or delete anything, and never contact a customer. You may only draft, and drafts go in the step's work folder. If a task seems to need any of those actions, stop and ask me."

This is an instruction, not a lock, so check afterwards that nothing was sent.

## Who signs

Rosa signs before anything goes to a customer. The Credit and Collections Policy, version 4.0 (in force from 1 March 2026), says:

- "No reminder may be sent by any tool automatically. A person reads and sends every customer message." (section 5.3)
- "Every piece of work an AI tool prepares is checked by the person who uses it, who stays responsible for it." (section 10.4)
- Final notice (45 days): Credit Controller "Draft", Finance Manager "Sign and send". (section 11)

**Where the policy stops:** these sections require Rosa's own signature only on the final notice. For other messages they require a person, not Rosa by name. Her wider sign-off comes from her role in `copperleaf/README.md`: "signs anything that leaves the company".

*Sources: the project instructions, `copperleaf/policies/credit-and-collections-policy.md` and `copperleaf/README.md`.*
