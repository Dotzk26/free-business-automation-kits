# BONUS: Ask the Playbook (staff questions, answered from your approved SOPs)

**What the owner gets:** when a staff member asks "how do I...?" in the group chat or in person, the owner (or a manager) pastes the question to Claude and gets a short answer drawn **only** from the approved SOPs, ready to copy back. Questions the playbook can't answer become new backlog items, so the playbook fills its own gaps.
**How it works:** the owner pastes the question ("staff question: where do the spare till rolls go?"); Claude searches the approved SOPs and the team profile, writes a 1 to 3 line answer with the SOP number, or says "not in the playbook yet" and adds the task to the backlog.
**Starting trust level:** 2 (Draft). Claude never replies to staff directly; the owner copies the answer and sends it.

## When to offer it
- After the first full week, or when the owner mentions staff asking the same questions again and again.

## The rules that matter
- **Only approved SOPs** (status Approved in the index) and the team profile. Never drafts, never guesses, never general internet knowledge for business-specific steps.
- **Safety questions** (chemicals, food safety, machinery, injuries): answer only by quoting the approved SOP's safety section word for word, with its source. If it isn't there: "Ask [manager] now; this isn't in the playbook yet." Emergencies: "Call [local emergency number] first."
- **HR questions** (pay, leave, contracts, complaints about people): "Please ask [owner] directly." Claude doesn't answer them.
- No codes, personal details or anything on the never-write list, even if the question asks for it.
- Claude never records who asked; the log shows the question topic only.

## Set it up
Create `my-business/automations/ask-the-playbook/` with `RULES.md` (who may paste questions, answer length, the "ask the manager" name, change log) and `log.md` (date, topic, SOP used or "gap"). No scheduled task needed: it runs when the owner pastes a question. Optional: once a month, P7 adds "top 3 gaps from Ask the Playbook" to the report.

## Ask the owner
1. Who will paste questions? (the owner, or a manager using this computer or the Claude phone app on the owner's account)
2. How long should answers be? (default: 1 to 3 lines plus the SOP number)
3. Who do staff ask when the playbook can't answer? (first name)

## How it runs
1. Read the question. If it's HR, safety outside an SOP, or an emergency: use the fixed answers above.
2. Search the approved SOPs by title, steps and checklist. Pick the one that answers it.
3. Draft: "[short answer]. See SOP-[n] [title], step [n]." in the staff language.
4. No match: "That's not in our playbook yet. Ask [name] for now." Then add the topic to the backlog in the team profile and to the next REVIEW: "Gap: 'spare till rolls': want an SOP?"
5. Log the topic and the SOP used (or "gap").

## Test
Paste 3 real questions staff asked last week. Check the answers with the owner.

## Safety
- Answers come only from approved SOPs; the owner sends them.
- Never answers HR or out-of-playbook safety questions.
- No names of who asked in any log.
