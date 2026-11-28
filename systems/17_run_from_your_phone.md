# SYSTEM: Run everything from your phone

**What the owner gets:** all automations run on their own computer, and they control them from the Claude app on their phone with Remote Control: read the brief, approve drafts, fix something or say "stop everything" from anywhere. Long overnight jobs get checked and nudged if they stall, with a short morning summary.
**Built from:** Remote Control (Claude app) + scheduled tasks + push notifications.
**Starting trust level:** 1 (Report).

## How Claude sets it up
1. Turn on Remote Control for the sessions that run automations, and show the owner how to open them in the Claude phone app (they sign in themselves).
2. Phone notifications for: briefs, drafts waiting for approval, anything that failed, and questions only the owner can answer.
3. Overnight checks (optional): at set times, check that long jobs are progressing; if one is stuck, nudge it within its approved job only; write a morning summary of what finished and what didn't.
4. Show the owner the emergency stop: "stop everything" pauses every scheduled task (see `SUPPORT.md`).

## What the computer needs
- Stays on during the hours tasks run (plan for power interruptions), with sleep turned off during those hours.
- 8 GB of memory or more; heavy jobs (video) one at a time.

## Safety
- Sign-ins stay on the computer, done by the owner, never through a chat.
- Approvals should be short and clear enough to answer on a phone: yes, no, or one fix.
