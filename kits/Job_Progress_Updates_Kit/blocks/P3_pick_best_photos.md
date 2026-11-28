# Block P3: Pick the best photos

**What it does:** picks 3 to 6 photos per update that show the week's work clearly, and leaves out anything a client shouldn't see.
**Good for:** clients who want to see progress, without 40 near-identical shots.
**Starting trust level:** 1 (Report). The owner sees every pick in the REVIEW and can swap any photo.

## Ask the owner
1. How many photos per update? (default 3 to 6; property owners abroad often like 6)
2. People in photos: never, or only named people with consent (business brief and job card)?
3. Anything a client is sensitive about? (for example "don't show the mess in the garage")

## How it picks (in this order)
1. **Owner's picks first:** anything in `Photos/Send/` is used (still checked against the "leave out" list; if one fails, flag it instead of using it).
2. **Remove** every photo marked not usable in P2: faces without recorded consent, house numbers with a street, plates, paperwork, screens, alarm panels, key safes, codes, personal belongings in close-up, anything in `Not for client/`, anything showing damage, an accident or a safety issue (that goes to the owner as Needs owner).
3. **Steady and bright:** prefer photos with the higher sharpness and brightness scores from `photo_scores.csv`, then confirm by looking. Skip very dark or blurry shots even if they are the only ones of a task; say so in the REVIEW ("no clear photo of the grouting this week").
4. **Matches a fact:** each photo should illustrate a line in Done (or Next, for a "ready for" shot). One photo per fact, the clearest one. A wide shot first, then details.
5. **Before and after:** if a photo is taken from the same spot as one in an earlier update, prefer it and note the pair (the bonus handover pack uses these).
6. **No near-duplicates.** If two photos show the same thing, keep the better one.
7. **Caption** each picked photo in one short line in the update language, from the fact it illustrates ("Wall tiles finished behind the sink"). No guessing of materials, brands or measurements unless the owner's note names them.

If fewer than 3 usable photos exist, use what there is (even 1) and say so in the REVIEW. Never fill up with unsuitable photos.

## Output
`my-business/jobs/<id>/<date>-picks.md`: the chosen files in order, with captions, plus the left-out files with one-word reasons (face, dark, blurry, duplicate, private, safety).

## Test
In setup Stage 6, show the owner the picks and the left-out list. Ask: "Would you have picked these?" Save their preferences under "Photo notes" in RULES.md.

## Safety
- When unsure whether something private is visible, leave the photo out.
- Never crop, blur or edit a photo to "fix" a face or a number. Leave it out instead. (The owner may edit their own photos.)
