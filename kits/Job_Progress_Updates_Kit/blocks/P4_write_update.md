# Block P4: Write the progress update

**What it does:** writes one short, honest update per client from the owner's facts, in the owner's voice and the client's update language.
**Good for:** the 20 minutes each Friday nobody has, and the awkward delay message everyone puts off.
**Starting trust level:** 2 (Draft). Nothing is sent until the owner approves (P6, P7).

## Ask the owner
1. Greeting and sign-off you use with clients, and the name to sign with.
2. How long? (default 80 to 160 words for the email body, plus captions in the PDF)
3. Anything you always add? (for example "site access next week: Mon to Thu, 7 AM to 3 PM")

## The update has 5 parts (from `templates/update-weekly-TEMPLATE.md`)
1. **Done this week:** 2 to 4 short lines from the Done facts.
2. **Next week:** 1 to 3 lines from the Next facts. "Planned" or "we expect", never "will definitely".
3. **Your decisions:** each decision the client must make, with the owner's needed-by date if given, and what happens if it's late only if the owner's note says so. If none: "Nothing needed from you this week."
4. **Schedule:** On track / Behind / Ahead, in one sentence, exactly as the owner's notes say. If Behind: the owner's reason and the owner's new date, or "we'll confirm the new timing by [owner's date]". If notes are silent: "[owner to confirm schedule status]".
5. **Sign-off** in the owner's voice, with "the photos are in the attached PDF" (or "below" for inline photos).

Milestone updates use `templates/update-milestone-TEMPLATE.md` (one milestone, what it means for the client, what comes next). Monthly summaries are P9.

## How it runs
1. Read the job card (client name, how to address them, language, scope, target finish as given), the business brief (voice, never-say list), RULES.md (approved examples) and this run's facts and picks.
2. Write the update in the job's update language. Plain words, short sentences, no trade jargon unless the client uses it. Put a delay or problem **near the top**, not hidden at the end.
3. **Subject line:** "[Job short name]: progress update, week of [date]" (or the owner's own pattern).
4. **Check every sentence** against the facts list. Delete anything that isn't backed by a fact. Keep every "[owner to confirm: ...]" visible.
5. **Paste version** for WhatsApp or Messenger clients: the same facts in under about 120 words, no subject line.
6. Save to `my-business/jobs/<id>/<date>-update.md`: subject, email body, captions, paste version (if needed), and a "Facts used" list showing which note each sentence came from.

## Wording for hard news (adapt to the owner's voice)
- "This week we lost [2 days] because [owner's reason]. The [task] is now planned for [owner's date]."
- "We found [owner's words]. [Owner] will call you about it." (when the note says so; otherwise Needs owner)
- "We don't have a confirmed date for [task] yet. We'll let you know by [owner's date]."
Never: "slight delay" for a long one, "minor issue" for something the owner called serious, or no mention at all.

## Test
In setup Stage 6, write the first real update with the owner watching. Save the approved version as "Approved example 1" in RULES.md.

## Safety
- Facts only from the owner (safety_rules.md, "Facts rules"). No dates, costs or promises beyond the notes.
- No legal, insurance or code opinions. No blame the owner didn't write.
- Only to the client(s) in the job card.
