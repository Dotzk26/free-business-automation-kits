# CHANNELS: how photos and notes come in, and how updates reach clients

Claude reads this in setup Stages 3 and 4, and whenever the owner adds a crew member, a note route or a client who prefers a messaging app. Every route ends in the same place: one update draft per client, the owner's approval, and a row in the Job Sheet.

## Getting photos in
| Who | How | Where it lands |
|---|---|---|
| Owner or crew with the Google Drive app | Drive app, open `Job Updates`, the job folder, `Photos`, tap +, Upload, pick the photos | `Job Updates/J-<n> <name>/Photos/` |
| Crew without a Google account on the phone | The owner shares the job's `Photos` folder with the crew member's Google account themselves (Claude never changes sharing), or the crew sends photos to the owner who uploads them | same |
| Photos already in Google Photos | Owner saves the chosen ones into the job's `Photos/` folder (PHOTO_READING.md, route B) | same |
| Phone plugged into the computer | Owner drags photos into the job's `Photos/` folder (route C) | same |

Tips: one job folder per job, never mix jobs. A photo of a whiteboard or a delivery note is fine for the owner's records but goes in `Not for client/`.

## Getting notes in (the facts for each update)
Facts come only from the owner's notes, the job card and the Job Sheet. A good note is one line: what got done, what's next, any delay and why, any decision the client must make. Typed or dictated (the phone keyboard's microphone button turns speech into text).

| Route | How | How Claude reads it |
|---|---|---|
| **A. Tell Claude** (simplest) | In the Claude app (on the computer, or the phone app if it reaches this kit's chat): "note J-101: tiling done, grout Monday, client to pick pendant height by Wed" | Claude saves it word for word, with the date, to `my-business/jobs/J-101/notes.md` |
| **B. A Google Doc per job** | One Doc called `Site notes` in the job's `Notes/` folder. Crew add a dated line from the Docs phone app (typing or dictation) | Drive connector reads the Doc as text (if connected). Note: in the synced folder a Google Doc is only a shortcut file, so the connector route is needed. Test once in setup |
| **C. A text file** | A `.txt` file in `Notes/` (some phone apps can save one) | Read as a local file |
| **D. Voice memo audio** | An audio file dropped in `Notes/` | **Not transcribed by this kit.** Claude lists it in the REVIEW: "audio note found, please type or dictate it". Dictation (A or B) is the way to use your voice |

No note for a job this week: Claude writes **no "what was done" line from photos alone**. It drafts the update with the owner's last known facts marked "[owner to confirm: what was done this week?]" and flags it at the top of the REVIEW, or asks the owner for a one-line note before the update day if the run time allows.

## Sending updates to clients
| Client prefers | Route | Who sends |
|---|---|---|
| **Email** (default) | Gmail draft to the client, in the update language, with the PDF of photos attached if the Gmail tool can attach files (if available). If it can't: the PDF is saved in the job's `Updates/` folder and the owner attaches it in Gmail ("attach from Drive") before sending, or the photos go inline as described in RULES.md | Owner taps Send (Level 2) or Claude sends after OK (Level 3) |
| Email from another provider (Outlook, a hosting mailbox) | Claude writes the draft text in the REVIEW and saves the PDF; the owner copies them into their own mail app | Owner |
| **WhatsApp, Messenger, Instagram, SMS, Viber** | **Paste only.** Claude writes a short version of the update (under about 120 words) in the REVIEW and lists the 3 to 6 photo files (and the PDF) to attach | Owner sends from the phone |
| Printed (some clients like paper) | The PDF is saved in `Updates/`; the owner prints it | Owner |
| Property owner plus a tenant | Only the property owner (the client) gets updates unless the job card says otherwise. Tenants' belongings and faces never appear | Owner |

## Why Messenger, Instagram and WhatsApp are paste-only
Meta's Terms of Service (Facebook Terms, section 3.2, checked Nov 19, 2026) say you may not access or collect data from Meta Products using automated means without Meta's prior permission, even while logged in to your own account. Instagram's Terms of Use say the same about collecting information in an automated way without express permission. So this kit **does not** have Claude open or send in Messenger, Instagram, WhatsApp or Meta Business Suite through the browser, on a schedule or otherwise. Your accounts are worth more than a shortcut. If Meta offers an official connector in the future (if available on your account), Claude may use it with the owner signed in, approving each message.

## Sharing a Drive folder with a client (optional)
Some owners like a shared "Updates" folder per client so the client can see every PDF. **The owner shares it themselves** in Google Drive (Claude never changes sharing), only the `Updates/` subfolder, never `Photos/` or `Not for client/`. The update email can then include that folder's link, saved in the job card.

## Never
- Send an update to anyone except the client(s) named in the job card. No CC or BCC the owner didn't ask for.
- Post job photos on social media or a website. Marketing use of photos is the owner's decision and needs the client's permission; this kit doesn't do it.
- Use a client's email or number for anything other than that job's updates.
