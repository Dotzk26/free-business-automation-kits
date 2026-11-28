# Block M3: Emergency check (runs first, on every new message)

**What it does:** reads every new request and update, before anything is logged or drafted, for signs of a possible emergency (`EMERGENCIES.md`). If it finds one, it tells the owner at once to call local emergency services if anyone may be in danger, and drafts the emergency acknowledgment.
**Good for:** making sure the kit never sits on a gas smell or a flood while it tidies up a spreadsheet.
**Starting trust level:** 1 for the owner alert (notifications to the owner are not messages to others and go out at once). 2 for the emergency acknowledgment to the tenant or guest (the owner approves it; at Level 3 the owner's OK sends it at once, ignoring send hours).

## Ask the owner (done in the brief, Stage 3)
1. The local emergency number where each property is.
2. Your own emergency contacts (for example the gas or power company's emergency line, an after-hours plumber), exactly as you want them shown to you.
3. Anything you want treated as an emergency beyond the list in `EMERGENCIES.md`.
4. Your own written instructions to copy word for word into emergency replies, if any (for example where the water shut-off is). Optional.

## How it runs
1. For each new message (email, form, paste or update), check it against the list in `EMERGENCIES.md` and the brief's extra items, in any language, including photos' descriptions in the message. Words like "smell", "smoke", "sparks", "water everywhere", "ceiling dripping fast", "alarm keeps beeping", "can't get out", "someone broke in" count.
2. **Possible emergency (or unsure):**
   - Alert the owner straight away, ignoring quiet hours: "POSSIBLE EMERGENCY at [property, unit]: [2 to 5 words]. If anyone may be in danger, call [number] now." Add the owner's own emergency contacts from the brief on the next line, if any. If the owner pasted it in the chat, say the same in bold as your first line.
   - Draft the emergency acknowledgment (pattern 1 in `templates/message-patterns.md`) in the person's channel: email as a Gmail draft, paste channels in the chat and the REVIEW. Put it as item 1 at the top of the REVIEW, marked EMERGENCY.
   - Then hand it to M2 with Urgency "Emergency".
3. **Not an emergency:** pass to M2 with no alert. Never write "not an emergency" anywhere the tenant or guest could see it.
4. **Old messages:** if a message that looks like an emergency is more than a few hours old (the computer was off), still alert the owner, and say how old it is.
5. Log every emergency alert in `my-business/desk/log.md` with the time it was sent to the owner.

## Test
In setup Stage 5, show a made-up example ("TEST ONLY") of the alert and the acknowledgment. Never send a test emergency message to a real tenant or guest.

## Safety
- When unsure, treat it as a possible emergency.
- No repair, shut-off or safety instructions of Claude's own, ever. Only the owner's written words, copied exactly, after the "call emergency services" line.
- Never tell anyone to wait, not to call, or that the owner will handle it instead.
- No codes or access details in any emergency message.
