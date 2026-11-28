# BONUS: Change order drafts (extra work during a job)

**What the owner gets:** when a client asks for something extra once a job has started ("can you also tile the hallway?", "can we add 2 more hours on the day?", "can you add TikTok to the plan?"), a short change order drafted from the price book: what's being added or removed, the price difference, the new total, and a line for the client to agree in writing. For the owner's OK before anything goes to the client.
**How it works:** the owner pastes or forwards the client's request (or Claude spots it in a thread for an accepted quote), Claude matches the change to the price book, calculates the difference with `quote_tool.py`, fills a one-page change order from the quote template, and adds it to the REVIEW.
**Starting trust level:** 2 (Draft). Level 3 (Claude sends approved change orders) only when the owner asks. Never Level 4.

## When to offer it
- After the first full week, or when the owner mentions scope creep, "extras I never got paid for", or clients asking for more mid-job.

## How it differs from the main kit
The main kit quotes new requests. This bonus handles changes to work that was already accepted, keeping a clear written record of each change and its price, linked to the original quote number (CO-1, CO-2 on Q-0015).

## The rules that matter
- Prices only from the price book or the owner's written instruction for this change. Missing price: `[PRICE NEEDED]`, and the change order can't be approved until the owner fills it.
- Removed work is credited only as the owner says (never assume a refund amount).
- The client's agreement is their own written reply ("yes, go ahead with CO-1"). Claude doesn't treat silence as agreement and doesn't tell the owner to start the extra work; the owner decides.
- Any change to terms, warranties, deadlines or payment schedules: Needs owner. Terms are never rewritten.
- If the owner's own process says changes must be signed on a specific form, use the owner's form.

## Set it up
Create `my-business/automations/change-orders/` with `RULES.md` (same layout as `templates/quote-RULES.md`, keeping only what applies: how change requests arrive, the change order layout, numbering, voice notes, never-say list, change log) and `log.md`. Add a one-page change order layout to `my-business/templates/` (a copy of the quote template with the title "Change order", fields for the original quote number, the change lines, the price difference and the new total, and an agreement line). Change orders run inside the existing quote check; no extra schedule needed.

## Ask the owner
1. How do clients usually ask for extras? (email, on site, by phone, WhatsApp: paste route)
2. Do changes need written agreement before you start them? (default yes)
3. How do you credit work that's removed? (owner's rule, or "ask me each time")
4. Any changes you never quote by change order? (big redesigns: a new quote instead)

## How it runs
1. Find change requests: client emails in threads of Accepted quotes that ask to add, remove or swap work, or the owner's message ("CO for Dana: add hallway tiling, about 6 m2").
2. Run Q3 on the change only: match each item to the price book; `[CHECK]` for missing sizes or quantities.
3. Calculate with `quote_tool.py`: change lines, the price difference (plus or minus), tax as the price book says, and the new job total (original approved total plus all approved change orders).
4. Fill the change order (`Q-0015 CO-1 DRAFT.docx`), and a short email: what changed, the difference and new total, "Please reply 'yes' to approve this change before we start it."
5. Add to the REVIEW as "Change order". Send only what the owner approves (Q6 rules). Tracker Notes: "CO-1 sent", then "CO-1 agreed [date]" when the client replies yes.

## Test
Make a change order for a real past extra (or a made-up one on a past quote), don't send. Check the math and wording with the owner.

## Safety
- Only for clients with an accepted quote. Price book prices only. Totals calculated by the tool and checked twice.
- Never write new terms. Never tell the client work will start; the owner decides.
- Nothing is sent without the owner's OK.
