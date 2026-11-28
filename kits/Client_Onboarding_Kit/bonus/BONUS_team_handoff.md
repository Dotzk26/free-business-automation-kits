# BONUS: Team handoff brief

**What the owner gets:** when a new client's kickoff is booked, a one-page internal brief for the owner's team, assistant or contractors (designer, developer, junior bookkeeper, second coach, venue coordinator): who the client is, the service, the confirmed dates, what has arrived from intake and what is still missing, the client folder link, and the owner's notes. Drafted as an email to the team member for the owner's OK, plus a copy saved in the client folder's admin area.
**How it works:** reads the tracker, the intake items and the owner's notes after the kickoff is confirmed (O6), drafts the brief, and lists it in the REVIEW. Same "draft, approve, then send" flow as client emails.
**Starting trust level:** 2 (Draft). Level 3 (Claude sends approved briefs) only when the owner asks. Never Level 4.

## When to offer it
- After the first 2 clients, or when the owner mentions a team, an assistant, freelancers or contractors, "I keep forwarding things", or briefing someone before a kickoff.
- Solo owners can use it as their own pre-kickoff page (saved in the folder, no email).

## The rules that matter
- **Only people the owner named** as team members, each with their email and role, saved in RULES.md. Never anyone else, never the client.
- **Need to know:** each team member gets only what their role needs (the owner sets this per role). No sensitive client details (ID, tax, bank or health information) in briefs, ever; sensitive items show only "Received in the portal".
- Facts only from the tracker, the brief and the owner's notes. No guesses about the client, no opinions.
- Never share or change sharing on the client folder; the brief links it, and the owner gives team members access themselves.

## Set it up
1. **Ask the owner:** Who should get a handoff brief? (name, email, role) What does each role need to know? When should it go out: when the kickoff is booked, or the day before? Anything that must never be in a brief?
2. Create `my-business/automations/team-handoff/` with `RULES.md` (team list with roles and what each sees, timing, voice, never-say list, change log), `log.md`, and a brief layout `TEMPLATE.md`: Client and service · Key dates (confirmed only) · Intake: received / still missing · Folder link · Kickoff time and link · Owner's notes · What I need from you before the kickoff.
3. It runs as a step inside the onboarding check (after O6 confirms a kickoff), so no new schedule is needed.

## How it runs
1. At each onboarding check, list clients whose kickoff became confirmed since the last run (or whose kickoff is tomorrow, if the owner chose "the day before"), without a handoff yet.
2. Draft one brief per team member who works on that service, from `TEMPLATE.md`, with only what their role may see. Gmail draft to the team member; a copy saved as `Team handoff - [Client name]` in the client folder's admin subfolder.
3. Add to the REVIEW as "Team handoff" items. Send only what the owner approves (O8 rules). Tracker Notes: "Handoff sent to [first names]".
4. If the kickoff moves or the client pauses, add a one-line update draft for the same team members (for the owner's OK).

## Test
Draft a handoff for the last client with a booked kickoff, don't send. Check with the owner what each role should and shouldn't see, and save it in RULES.md.

## Safety
- Only the team members the owner listed. Need-to-know only. No sensitive client details.
- Nothing is sent without the owner's OK. Never changes sharing.
