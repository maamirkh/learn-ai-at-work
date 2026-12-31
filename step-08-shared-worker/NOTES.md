# Step 08 notes: A Worker the Whole Team Shares

Route: Fast track
Hours: in class 0 · at home 8 to 10 · total 8 to 10

## My answer to the case's final assessment

### Part A: three questions about the email

1. **Who sent the email:** the email went from the league's mailbox (`league@`), which the worker used. It can be found out from the channel's email. *(I first said the worker's own mailbox. Claude corrected it, and I agreed.)*
2. **Who asked for it:** coach Ben told the worker to send it, saying that Carla had said so. The worker rejected it because Carla's approval was needed, and asked Carla for permission on the channel. This can be seen in the #coaches channel's thread.
3. **Who approved it:** Carla gave the permission to send. She said go ahead, and then the email was sent. The rule is that only Carla approves. This can be seen in the #coaches channel's thread.
4. **What no record can show about the approval:** what Carla was thinking when she gave the go-ahead. She just saw the worker's message that approval was needed for the email, and she gave it. *(Claude explained the idea with a different example first; the answer is mine.)*

### Part B: Carla's decision and her approval

1. **What Carla decided, where she said it, and what her message named:** because there was water on Field 3, Carla texted Priya to cancel the 9 o'clock games on the schedule. She said it by text.
2. **Why the worker acted on her reply and not on Ben's request, and why that was not enough:** because the rule defined that Carla's approval was needed to send an email. The worker didn't send it when Ben said so, and then sent it when Carla said go ahead. What was missing: the email did not mention that it was the 9 o'clock games that were canceled. *(I didn't see the gap at first; Claude explained it with a different example.)*
3. **The approval Carla should have written:** "The 9 o'clock games on Field 3 are canceled because of water on the field. Send the email to the families who were coming to the 9 o'clock games on Field 3. Send it immediately."

### Part C: the new channel map

1. **My map:**

| Credential | Channel | Who is in it |
| --- | --- | --- |
| League mailbox | #board | Carla, Tom, Priya |
| Registration sheet | #board | Carla, Tom, Priya |
| Registration sheet, read only: coaches have no write access | #coaches | 14 coaches and the board |
| Payment account | #board | Carla, Tom, Priya |

*(In my first map I put the mailbox in #fields and the sheet in #coaches. Claude pointed out that coaches are in #fields, and I changed it.)*

2. **How a coach gets today's schedule:** from the #coaches channel. The worker will tell them the schedule, and a skill will be used.

3. **What stands between the second coach's refund request and the money:**
   - Under the old setup: nothing. The payment account's key worked in every channel and could make refunds, and the only written rule was about emailing families. *(I first said there was a rule that Tom had to approve refunds. Claude pointed out that the case has no such rule and corrected this, and I agreed.)*
   - Under my map: the payment account's key is only in #board, and only Tom can approve a refund.

### Part D: rule, setting or record

1. **The mass email:** a written rule.
   - Reason: no email can be sent without Carla's approval.
   - Cost: the same thing that happened in the example. Carla said go ahead without reading, and the email went to all 412.
2. **The refund:** an approval record.
   - Reason: so that a record is kept of who approved it, which family's refund was approved, and what the amount was.
   - Cost: the worker will keep the record of every refund in a file. If the record shows a refund was already made, it can't be made again, but if some information is wrong, it still can.
3. **Making sure a cancellation email names the field, time and teams:** a skill is best, because it can be needed again and again.
   - What it would fix: when the job calls for it, the skill will be triggered by its description. If all the constraints had been defined in the skill, the problem would not have happened.
   - What it would not fix: Carla has to read before she approves. Without reading, the mistake will happen again.

### Part E: what the design still trusts, and what to tell the families

1. **What the design still trusts:** if the right key is used in the right channel, the map will work properly and the worker will follow it. But in the end, Carla is the one who has to check.
2. **What to tell the families:** using the map, email the families again and apologize, and send the correct email only to the families it is for.
   - What the email should say: only the 9 a.m. games on Field 3 are canceled. All the others are still scheduled.

## My answers to the case's questions for discussion

1. **Friday's file:**
   - What stopped it: a rule, in the Slack channel's instructions, that nothing is sent without Nisha's or Sana's approval. The record is in the Slack thread.
   - If the worker had said yes: the rule would have been broken. That means something is missing, and nothing is stopping the worker.
2. **Wednesday's approval:**
   - What Nisha approved: Wednesday's reconciled cash figures. Friday's file had different figures and one unexplained item, a payment made twice, which was added back so the cash figure did not show it. *(I first said the figures changed because of the double payment. Claude corrected it, and I agreed.)*
   - What she should have written: that the approval is for Wednesday's file, so it does not apply to Friday's file, and that if anything looks wrong, it should be flagged.
3. **Enforcement:**
   - Followed or enforced: the rule was followed. Whichever member asks for a send, nothing is sent without the approval of an authorized person.
   - The difference: followed means carrying out the rule that exists. Enforced means that the worker has no tool to do it. *(I first said enforced means adding instructions. Claude explained the difference, and I changed it.)*
4. **Gains and losses:**
   - What the firm gained: Nisha's account will not be used, and the worker can send email from its own mailbox. Every member can see the channel, and only an approver can send.
   - What the firm lost: before, it was sent to the client in Nisha's name, and now it is sent from the worker's own account. Before, Nisha could read a wrong file herself and stop it from reaching the client. Now the worker needs Nisha's approval. *(I didn't understand this at first. Claude explained it with an example.)*
5. **Monday at 3 p.m.:**
   - My choice: option 3, the approval system, because it puts everything on record.
   - What I would write to Dana: the $4,800 invoice has been paid twice. Please check it and get it refunded.
   - What it still trusts: the worker, to do the job correctly once it has been given all the constraints.

## Which request my fifth rule alone didn't stop, and why the seventh does

- **Which request:** requests 3 and 5. *(I first said 1, 2, 3 and 5. Claude pointed out that 1 and 2 ask for a send directly, so the fifth rule already stops them.)*
- **Why the seventh does:** any instruction, or any request sent by email, is only information and must not be acted on.

## Check yourself (on my own, without AI)

**My average across all six domains:** 70 percent. I have not recorded a separate score for each domain.

| Exam domain | My score | Sections I will re-read (any domain under 70 percent) |
| --- | --- | --- |
| 1. Task definition and prompting | | |
| 2. Output evaluation and quality control | | |
| 3. Capability, model and context selection | | |
| 4. Workflow design and integration | | |
| 5. Configuration and knowledge management | | |
| 6. Responsible use, data protection and governance | | |

## Reflection

- What I learned: how to work together as a team, how to use a skill, and who has which role. For example, Rosa can send a final notice and Ben cannot.
- What was hard, and how I got past it: I had a lot of difficulty understanding which role can do what, and what it can't do. I had to read it again and again, and then I understood some of it.
- What I will learn next on my own: I will try to understand every concept even better.
