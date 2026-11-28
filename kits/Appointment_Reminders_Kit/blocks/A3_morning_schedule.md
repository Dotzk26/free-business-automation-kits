# Block A3: Morning "today's schedule" summary

**What it does:** every work morning, sends the owner one short summary on the phone: today's appointments in order, who confirmed, who hasn't, any gaps, anyone with no contact on file, yesterday's appointments that still need an attendance mark, and how many drafts are waiting in today's REVIEW.
**Good for:** starting the day knowing exactly who is coming, without opening three apps.
**Starting trust level:** 1 (Report). It goes to the owner only. Nothing goes to clients.

## Ask the owner
1. What time do you want it? (Before the first client; inside the computer-on hours.)
2. Phone notification, email to yourself, or both?
3. What helps most: confirmations, gaps you could fill, staff split, prep reminders for you (for example "set up the massage room for 9 AM")?
4. Days off: skip the summary, or send "no appointments today"?

## How it runs
1. After A1 and A2, take today's appointments (per staff member if there are several), in time order.
2. Build the summary from `message-templates/07_morning_summary.md`:
   - first line: "[N] appointments today, [N] confirmed, [N] not yet";
   - each appointment: time, first name, neutral service label, status mark (confirmed / not yet / change asked);
   - **gaps** of [gap length in RULES.md] or more inside work hours;
   - **no contact**: appointments with no email (the owner may want to call);
   - **yesterday:** "Mark attendance: reply 'all attended' or 'no-show 3'" for appointments still "Not marked";
   - **waiting for you:** "[N] reminders and [N] rebook drafts in today's REVIEW".
3. **Notify** in under 200 characters with the first line and the REVIEW count, for example: "8 today, 6 confirmed. 2 reminders and 1 rebook ready. Reply OK all or open Claude." (PushNotification tool; if it isn't loaded, load it with tool search first.) The full summary goes to `my-business/appointments/<date>/SCHEDULE-<date>.md` (and the owner's email if chosen in RULES.md, as a message to the owner's own address only).
4. If there are no appointments and the owner chose to skip empty days, send nothing.

## Test
Build today's (or tomorrow's) summary in setup and show it in the chat. Ask "Is this what you'd want to see at 7:30?" Cut anything they don't need.

## Safety
- Owner only. Never sent to staff or clients unless the owner sets a staff address in RULES.md, and then only that staff member's own appointments.
- Health settings: neutral service labels only, even in the owner's summary, because phone notifications show on lock screens.
- First names only in the notification.
