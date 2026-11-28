# BONUS: Welcome packet in every client folder

**What the owner gets:** a short "How we work together" guide, personalised for each new client and saved in their client folder: who to contact and how, the owner's working hours and reply times, the timeline for their service, what the client is responsible for, how files and access are shared safely, and links to the owner's own terms and policies. Clients stop asking the same "how does this work?" questions, and the welcome email can stay short.
**How it works:** built once from the onboarding brief as a master guide the owner approves; then for each new client Claude makes a copy in their folder with their name, service and confirmed dates filled in, and the welcome email links to it.
**Starting trust level:** 1 (Report) for making the client copy in the owner's own Drive (it isn't sent anywhere by itself). The client sees it only through an approved welcome email (O8) and folder sharing the owner does.

## When to offer it
- After the first 2 clients went through the pipeline, or when the owner mentions "clients keep asking how this works", a welcome guide, a client handbook or a "how we work" PDF.

## How it differs from the main kit
The main kit's welcome email covers next steps, what we need and what happens when for this client. The packet is the longer reference the client keeps: contact rules, hours, responsibilities, how feedback rounds work, where everything lives. It never contains contract terms: it links the owner's own terms page or agreement and quotes the owner's own sentences only.

## The rules that matter
- Content only from the onboarding brief and the owner's approved master guide. No new promises, prices, dates or terms; no summaries of the agreement.
- Dates in a client's copy only if the owner confirmed them for that client.
- Never asks for passwords, ID, card or bank numbers; always points to the platform's invite feature or the owner's secure route.

## Set it up
1. **Ask the owner** (one at a time): How should clients contact you, and how fast do you reply? Your working hours and holidays? What does the client need to do during the project (feedback within X days, one person who decides)? How do feedback or revision rounds work, in your words? Anything you wish every client knew on day one?
2. Write `my-business/automations/welcome-packet/MASTER.md` (sections: Welcome · Your contact person · Hours and replies · Your timeline · What we need from you along the way · How we share files and access safely · Feedback and changes (owner's words) · Our terms and policies (links only) · What happens at the end). Show it to the owner and save their edits. The master is approved only when the owner says so.
3. Create `RULES.md` (same layout as `templates/onboarding-RULES.md`, keeping only what applies: master file, client copy name `How we work - [Client name]`, format: Google Doc if a Drive tool can create one, else Word via python-docx with the owner's yes, else PDF the owner exports once), and `log.md`. No separate schedule: it runs as a step inside the onboarding check after O3, which saves usage.

## How it runs
1. For each new client whose folder was just made (O3), copy the master into the folder as `How we work - [Client name]`, filling in name, service, contact person and confirmed dates only.
2. Add one line to the welcome draft (O4): "I've put a short guide on how we'll work together in your folder: [link]."
3. List it in the REVIEW under the new client ("Welcome packet saved in the folder").
4. Log it. If the owner changes the master later, new clients get the new version; existing copies stay as they were unless the owner asks.

## Test
Make the packet for the last new client (don't change their welcome if it was already sent). Open it with the owner on the phone and fix anything unclear in the master.

## Safety
- Never shared by Claude. Never contains contract terms beyond links and the owner's own quoted sentences.
- Nothing is sent without the owner's OK.
