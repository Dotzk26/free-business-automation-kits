# Block N7: Weekly health check

**What it does:** at the start of every Monday run, a short read-only check that the setup still works: folders, sheet, connectors, sources, backups and scheduled tasks. Problems go at the bottom of the report, so they're fixed before they cause a wrong number.
**Good for:** catching a changed export, a disconnected connector or a full disk early.
**Starting trust level:** 1 (Report). Read-only. Fixes only simple things that don't change what the automation does.

## How it runs
1. Run the short version of SUPPORT.md L0:
   - `Inbox/`, `Done/`, `Reports/`, `Backups/` exist; files older than 8 days in `Inbox/`;
   - the sheet opens, isn't locked, and formulas are still formulas (spot check Weeks B and M to Q, Dashboard B8);
   - no duplicate Monday in column A; no missing week between the first and the latest;
   - each source in RULES.md produced a number last week or has a reason; a source missing 2 weeks in a row is flagged;
   - Gmail and Calendar connectors answer (if used);
   - the last backup is from the last run; backups older than 6 months can be listed for the owner to tidy (Claude never deletes them);
   - the month-in-review task is enabled and ran last month;
   - TASK files have no leftover "[" placeholders and RULES.md paths still exist.
2. **Fix** simple things with SUPPORT.md L1 to L3 only if they don't change behavior (for example create a missing `Reports/` folder). Record fixes in `my-business/support/support-log.md`.
3. **List** anything else for the owner at the bottom of the report: "Setup check: the ads export has had a new column layout for 2 weeks, please confirm the spend column."
4. **Trust:** never raise a level. If the owner has been sharing reports by draft for a while, just keep going; there is no sending level.
5. **Bonuses:** after the 2nd weekly report in log.md, if the bonuses haven't been offered (setup-status.md), add one line offering them (best sellers and slow movers; busy times vs staff hours).

## Safety
- Read-only except the simple fixes above.
- Never delete old backups, exports or reports. List them; the owner decides.
