# Block C8: Schedule after approval

**What it does:** takes only the posts the owner approved today and gets them scheduled at the planned times, mainly through Meta Business Suite (Facebook and Instagram). Then it logs everything and tidies the inbox.
**Good for:** the part owners skip most: actually uploading and timing the posts.
**Starting trust level:** 2 (Draft). Level 3 only when the owner asks, after approvals are consistently right (safety_rules.md, "Moving up").

| Level | What C8 does |
|---|---|
| 2 | Fills in each approved post in Meta Business Suite (file, caption, time, platforms) and **stops before the final Schedule button**; the owner taps Schedule. Or, if the owner prefers, leaves the posts in `2 Ready/<date>/` for them to post from the phone. |
| 3 | Clicks Schedule itself for the approved posts only, exactly as approved, then checks the planner shows them. |

## Ask the owner
1. Which Facebook Page (and Instagram account) should posts go to? (Write the exact names in RULES.md.)
2. Are you signed in to Meta Business Suite in Chrome, in the profile with the Claude extension? (They sign in themselves.)
3. TikTok, YouTube or others: does the app offer scheduling on your account (if available)? Or do you prefer to post those from the phone with the files in `2 Ready/`?
4. Do you want to add trending sounds yourself? (Then those reels are marked "owner posts in-app" and C8 doesn't schedule them.)

## How it runs
1. **Check the approval:** read `my-business/content/<date>/APPROVAL.md` (or the APPROVAL doc in `2 Ready/<date>/`). No approval: stop, nothing is scheduled. Approval found: list exactly which numbered items are approved and any changes requested; make the changes first (and get a final OK on changed items).
2. **Check the times:** any approved time already past moves to the next free slot that day; say so in the report.
3. **Meta Business Suite** (owner's logged-in Chrome, Claude in Chrome, a new tab):
   - open business.facebook.com and confirm the right Page is selected (read the name on screen; if wrong, stop);
   - for each approved item: create the post, reel or story (whichever is approved), upload the file from `2 Ready/<date>/`, paste the approved caption exactly, pick the approved platforms, set the date and time in the owner's time zone;
   - **Level 2:** stop before Schedule and tell the owner "Post 1 is ready in Meta Business Suite, tap Schedule". **Level 3:** click Schedule once, wait, and confirm the post appears in the planner at the right time. Never click twice. Never touch Boost, ads, or any paid option.
   - take a fresh look at the page before each click; Meta's layout changes.
   - if a feature isn't available on the account (for example scheduling stories or the music picker), put that item in `2 Ready/` for the owner and say so.
4. **Other apps:** only with the owner signed in themselves and only if the app has its own scheduler (if available); same rules, human pace, one item at a time. Otherwise the owner posts from the phone.
5. **Log** each item in `my-business/content/log.md`: number, type, platform, scheduled time, level, result. Write a short report: "Scheduled 4 of 4 for today (FB + IG). 2 stories left in 2 Ready for you to post."
6. **Tidy:** move used raw originals to `3 Used/<date>/` (C1). Close every tab you opened.

## Test
At setup (Stage 5), run once at Level 2 with the owner watching: fill one approved post and stop before Schedule. The owner taps Schedule. Check it appears in the planner.

## Safety
- Approved items only, exactly as approved. Nothing at all without today's written approval.
- Never pay, boost, run ads, change page settings, or accept new terms. If a login, code or captcha appears: stop and tell the owner.
- Never delete posts. If something was scheduled wrong: tell the owner at once (SUPPORT.md, S1). Unschedule only if the owner says so for that post.
- Use the scheduler's own tools at a human pace; no mass uploads, no third-party posting bots.
