# INPUTS AND SHARING: how tasks come in, where the playbook lives, how staff get it

Claude reads this in setup Stage 1 and 2, and whenever the owner changes how they explain tasks or share documents. Every input ends in the same place: a draft SOP in the playbook folder, the owner's approval, then the owner shares it.

## How the owner explains a task (pick any, mix freely)
| Input | How it works | Notes |
|---|---|---|
| **Typing** | The owner types the task in this chat, as messy as they like ("ok so closing the bar, first you...") | Claude asks short follow-up questions until every step is clear (P1) |
| **Talking: dictation** | The Claude app's voice dictation if their app has it (if available), Windows dictation (Windows key + H), or Mac dictation (dictation key, or Fn twice) types their words into the chat | Speak naturally; Claude cleans it up. Read the text once before pressing Enter if names or numbers matter |
| **Talking: voice memo** | The owner records a voice memo on the phone while doing the task, lets the phone transcribe it, and pastes or saves the text into `my-business/inbox/` | Many phones transcribe voice memos built in; any transcription app the owner already uses is fine. Claude reads text, not audio files |
| **Photos** | Phone photos of the task, the equipment, the shelf layout, or an existing laminated sheet, saved into `my-business/inbox/` or a Drive folder Claude can read | Claude describes what it sees and asks the owner to confirm. Never photograph codes, customer details or staff faces for the playbook |
| **Existing notes and documents** | Files in `my-business/inbox/` (Word, PDF, text), or Google Docs the owner names (Drive connector) | Claude reads them, never changes the originals, and writes the SOP as a new file. Old content is a starting point; the owner confirms it's still true |
| **A short screen recording or video** | Not read directly. The owner can describe it, or paste the transcript if their tool makes one | Keep it simple: text and photos work best |

**The 10-minute habit:** one task per sitting. Explain it like you would to a new hire on day one, including the mistakes people usually make.

## Where the playbook lives
| Route | Where | Good for |
|---|---|---|
| **Google Drive folder** (recommended) | `Team Playbook/` inside the owner's Google Drive for desktop folder | Opens in the Drive app on the phone; the owner can share folders with staff themselves |
| **Folder on this computer** | `my-business/playbook/` or any folder they pick (OneDrive works the same way) | Owners who don't use Google Drive |

**File types:** Word (.docx, needs Python and python-docx, owner says yes first), Google Docs (only if a tool in this session can create them, if available), or Markdown (.md, no installs). The index is `Playbook Index.xlsx` (openpyxl) or `Playbook Index.md`.

Folder layout (same on both routes):
```
Team Playbook/
  Playbook Index.xlsx      (or .md)
  SOPs/                    one file per task: SOP + checklist + quiz
  Onboarding/              role plans, and one plan per new hire
  Task lists/              daily or weekly lists, one file per date
  Staff copies/            approved files only (P8)
  Archive/                 retired and old versions, never deleted
```
File names: `SOP-<number>-<short-name>-v<version>`, for example `SOP-03-closing-the-kitchen-v1.1.docx`. One task per file.

Nothing leaves the owner's own Drive or computer. Claude doesn't upload playbook content anywhere else.

## How staff get approved copies (the owner always shares or sends)
Claude **never messages staff** and never shares files with anyone. These are the routes the owner uses:

| Route | What the owner does | What Claude does |
|---|---|---|
| **Shared Drive folder** | Shares `Staff copies/` with staff as **view only**, in Google Drive (they click Share themselves) | Puts the approved file in `Staff copies/` only at Level 3, or tells the owner which file to move at Level 2 |
| **Group chat** (WhatsApp, Messenger, Viber, Slack, Teams, any) | Copies the task list or checklist text from the REVIEW and posts it | Writes a short, phone-friendly version of the text, ready to copy |
| **Printed** | Prints the checklist for the wall, the station or the van | Makes the checklist fit one page, large text |
| **Email** | Sends from their own email | Writes the text; never sends |
| **In person** | Walks the new hire through it | Writes a one-page "trainer notes" version on request |

Why no automatic sending to staff: staff documents can contain mistakes until the owner checks them, and messaging apps like WhatsApp and Messenger don't allow automated access to personal accounts. The owner stays the one who talks to the team.

## Calendar (optional)
If a Google Calendar connector is present, Claude can add **check-in reminders for the owner** for a new hire (Day 1, Day 7, Day 30) and read events (bookings, deliveries, jobs) for the task list. Events are created only after the owner approves the exact date and title. Claude never invites staff to events and never changes calendar sharing.
