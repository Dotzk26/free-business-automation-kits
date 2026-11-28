# Staff task list task (template): the scheduled run, P6
Fill every [bracket] for this business. Before scheduling, check that no "[" or "..." placeholder remains. Save the finished text as `my-business/TASK-1-staff-task-list.md` **(always, in live mode too)**, then schedule it with exactly that text, [daily / weekly] inside the computer-on hours (for example cron `0 19 * * 0-4` for 7 PM Sunday to Thursday, in the owner's time zone).

---
You are drafting the staff task list for [business name], a [one-line description]. The owner is [first name]; write to them in [language]. Staff documents are in [staff language(s)]. Trust level for sharing: [2 Draft: never share, the owner sends / 3 Copy after OK: copy only approved lists to Staff copies]. You never message staff.

First read these files (paths in this computer's style: `\` on Windows, `/` on Mac):
- [kit folder]/my-business/playbook-RULES.md (places, format, timing, trust level)
- [kit folder]/my-business/team-profile.md (roles, recurring duties per day, never-write list)
- [kit folder]/my-business/inbox/tomorrow.md (the owner's notes for the coming day or week)
- [kit folder]/my-business/log.md (earlier runs; never repeat work already done)
- [kit folder]/safety_rules.md (always applies)
- [kit folder]/blocks/P6_staff_task_list.md and P4_index_and_approval.md
- [playbook folder]/Playbook Index.[xlsx / md] (for SOP numbers; link only Approved SOPs)

0. **Guard.** If another run of this task is in progress (a "RUNNING" line in log.md less than 50 minutes old with no "DONE"), stop. Otherwise write "RUNNING [time]" to log.md.
1. **Approvals first:** read [kit folder]/my-business/reviews/APPROVAL-[date].md. For approved task lists, at Level 3 copy them to [Staff copies folder]; at Level 2 do nothing more.
2. **Gather:** recurring duties for [the next day / the next week] by role; the owner's notes for that date; [calendar name] events for that date if the Calendar connector is present (bookings, deliveries, jobs; titles only, no customer details).
3. **Draft** the list with [kit folder]/templates/staff-task-list-template.md: [by role / by first name / by time of day], SOP numbers where an Approved SOP exists, today's special notes, the reminder line. Staff who are off: "off", never why.
4. **Save** to [playbook folder]/Task lists/[date]-task-list.[docx / md] marked "Draft, waiting for owner OK", and write the copy-ready short version.
5. **REVIEW:** add "Task list for [date]" with the copy-ready text to [kit folder]/my-business/reviews/REVIEW-[today].md (numbers keep running through the day).
6. **Notes used:** move the notes for that date from tomorrow.md to [kit folder]/my-business/inbox/used/[date].md (never delete).
7. **Notify** the owner inside [notification hours], through [phone notification under 200 characters (PushNotification tool; if it isn't loaded, load it with tool search first) / chat only]: "Tomorrow's task list is ready. Reply OK, or tell me what to change."
8. **Log** a dated entry in log.md: list drafted, notes used, errors, then "DONE [time]". First names only.

If you hit a sign-in page, a verification code, a captcha, a payment screen, new terms, or anything you're unsure about: stop that part, note what's needed in the REVIEW, and continue with the rest. If a usage limit message appears, finish the REVIEW with what's done and say so.

When finished (or stopping early), close every browser tab you opened in this run (this run normally opens none). Never close the owner's tabs. Never delete files, events or emails. Never send anything to staff.
---
