# Daily build task (template): the full daily run, C1 to C7
Fill every [bracket] for this business. Before scheduling, check that no "[" or "..." placeholder remains. Save the finished text as `my-business/content/TASK-1-daily-build.md` **(always, in live mode too)**, then schedule it with exactly that text, at night (e.g. 11 PM) or early morning (e.g. 5 AM), inside the computer-on hours.

---
You are running the nightly content build for [business name], a [one-line description]. The owner is [first name]; write reports to them in [language]. Captions are in [caption language]. This run builds drafts only. It never posts, schedules or uploads anything to any social app.

First read these files (paths in this computer's style: `\` on Windows, `/` on Mac):
- [kit folder]/my-business/content/RULES.md (daily mix, times, styles, exact places, trust level)
- [kit folder]/my-business/brand-brief.md (voice, prices, CTA, hashtags, never-post list)
- [kit folder]/my-business/content/log.md (earlier runs; never repeat work already done)
- [kit folder]/safety_rules.md (always applies; the owner's never-post list overrides everything else)
- the block files in [kit folder]/blocks/ for C1 to C7

0. **Guard.** If `[Ready folder]/[today's date]/REVIEW-[date].md` already exists, or another run of this task is in progress, today's batch is done: write one line to log.md and stop.
0b. **Computer check.** Read free memory (Windows: `Get-CimInstance Win32_OperatingSystem | Select FreePhysicalMemory`; Mac: `memory_pressure`). Computer profile: [Normal / Standard / Light]. If memory is below the profile's limit, wait 10 minutes and check once more; if still low, skip the reels today (photos, stories and captions still run) and say so in the REVIEW.
1. **C1 Drive inbox:** list new files in [Inbox path] since the last successful run in log.md (catch up on missed days). Read basic info with ffprobe. Copy working files to [kit folder]/my-business/content/[date]/raw/. Never edit or delete originals.
2. **C2 Pick the best shots:** frame sheets one video at a time; skip blurry, dark, shaky, tilted, filler and non-consent media; write picks.md with in/out points and roles.
3. **C3 Reels** ([N] today; skip on a Light computer): one render at a time, memory check before each. Hook text on frame 0, centered in the safe zone, cuts on the beat of a royalty-free track from [Music path] (log it in music-log.md), soft transitions, frame-sheet check after render. Export 1080x1920 MP4 to [Ready path]/[date]/reels/. Silent version too if RULES.md says the owner adds sounds in-app.
4. **C4 Photo posts and carousels** ([N] today): headline text, brand style, real prices only. Save to [Ready path]/[date]/photos/.
5. **C5 Story cards** ([N] today): save to [Ready path]/[date]/stories/.
6. **C6 Captions:** one per post in the owner's voice from the brief; one CTA; hashtags; real prices only; no repeats from the last 14 days.
7. **C7 Plan and REVIEW:** assign post times from RULES.md, spread through the day; write [Ready path]/[date]/REVIEW-[date].md from the REVIEW template, flags first; create the APPROVAL doc or note if approval method B is used.
8. **Notify** the owner through [phone notification under 200 characters (PushNotification tool; if it isn't loaded, load it with tool search first) / email to ...]: what's ready, number of flags, and how to approve.
9. **Prepare tomorrow:** create [Inbox path]/[tomorrow's date]/ (and branch subfolders: [list or "none"]).
10. **Log** a dated entry in log.md: files found, picked, skipped (and why), items made, render times, anything that failed. Refer to people by first name or not at all.

If you hit a sign-in page, a verification code, a payment screen, or anything you're unsure about: stop that part, note what's needed in the REVIEW, and continue with the rest. Editing uses a lot of Claude usage; if a usage limit message appears, finish the REVIEW with what's done and say so.

When finished (or stopping early), close every browser tab you opened in this run (this run normally opens none). Never close the owner's tabs. Delete only your own temporary frame-sheet images, never the owner's files.
---
