# Block C3: Reels

**What it does:** turns the picked clips into short vertical reels with the video editor: a hook in the first second, centered text inside the safe zone, cuts on the beat of a licensed or royalty-free track, and a clear ending.
**Good for:** any business with video; reels usually reach more people than plain photos.
**Starting trust level:** 2 (Draft). Reels go into the REVIEW file; nothing is posted here.
**Needs:** the editor (EDITOR_SETUP.md) and a Normal or Standard computer profile. Skip on Light.

## Ask the owner
1. How many reels a day? (Start with 1. More only if they upload enough good video and the plan allows it.)
2. Length you like? (Default 10 to 30 seconds. Let the music and the shots decide; don't force a fixed length.)
3. Text style: font, colors, emoji or not, upper or lower case? (From the brand brief and the editor's style setup.)
4. Music: do you have royalty-free tracks in `Music/`, or should I suggest a free library for you to choose from? Do you prefer to add trending sounds yourself in the app when you post?
5. Any reel types you love? (before and after, "watch this transformation", "day in the life", the dish being made, a room tour, a menu of 3 items, "3 reasons to visit")

## How it runs
1. **Plan the reel** from the picks (C2): one idea per reel (one dish, one service, one room, one promo from the brief). Story order: hook shot, the main thing, details, closing hero shot + CTA.
2. **Hook in the first second:** frame 0 must already show the headline text over a hero shot. Short, specific, from the brief's voice (e.g. "Balayage in 3 hours", "Bagong luto, ₱[price from list]", "Wake up to this view"). Never a black or blank first frame.
3. **Music:** pick a royalty-free track with a business-use license from `Music/` (log it in `music-log.md`; no repeat on the same day). If the owner prefers trending sounds, also render a **silent version** and list 2 or 3 trending sounds seen in the app as suggestions in the REVIEW, for the owner to add in-app. Never download platform audio.
4. **Cuts on the beat:** find the beat times of the chosen track (librosa or the editor's own tools, see EDITOR_SETUP.md step 6). Land each cut on or 1 to 2 frames before a beat. Hold each shot about 2.5 to 4 seconds (shorter only in a quick intro). Soft transitions (cut, crossfade, gentle push-in); at most one flashy transition per reel.
5. **Text:**
   - centered on the **true frame center**, inside the safe zone (about x 120 to 900, y 260 to 1450 on 1080x1920; see HELP.md, "Text cut off or not centered");
   - 1 to 2 short lines per screen, big and readable, high contrast (outline or soft shadow);
   - animated in and out gently (fade or pop), not a static wall of text;
   - only real facts and real prices from the brief.
6. **Edit with the editor:** copy the chosen clips to the editor's `inbox`, give it the plan (order, in/out points, text per shot, music, beat times), and collect the result from its `outbox`. Spoken clips: captions from the editor's transcription (local by default).
7. **Check before saving:** make a frame sheet of the finished reel and look: frame 0 shows the hook; no black frames; text fully inside the safe zone and centered; no weak shot slipped in; audio not clipping. Fix and re-render once if needed.
8. **Export:** 1080x1920 vertical MP4 (H.264 video, AAC audio). Save to `Content Autopilot/2 Ready/<date>/reels/` as `R1-<short-name>.mp4` (and `R1-<short-name>-silent.mp4` if made). Keep the editor project for later notes.
9. **Limits:** check free memory before each render (safety_rules.md); one render at a time; if memory stays low, skip that reel and note it.

## Test
Make 1 reel from the first test batch. Show it on the computer and ask the owner to open it on the phone from `2 Ready/`. Ask "Hook OK? Text readable? Music OK? Too long?" Save lasting notes in RULES.md under "Reel style".

## Safety
- Music only from the in-app library (added by the owner) or royalty-free with a business-use license. No ripped audio.
- No identifiable customers, clients or children without consent. No "results" claims (hair growth, weight loss, skin) the owner can't back up.
- Label AI-edited content where the platform asks for it.
