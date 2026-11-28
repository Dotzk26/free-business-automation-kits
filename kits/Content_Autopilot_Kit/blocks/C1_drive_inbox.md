# Block C1: Drive inbox

**What it does:** gives the owner one simple place to dump raw photos and videos from the phone (Google Drive), with a dated folder for each day, and gathers everything new for the day's build.
**Good for:** owners who shoot all day on the phone but never sit down to sort or post.
**Starting trust level:** 1 (Report). It only reads, copies and moves files inside the owner's own Content Autopilot folder. It never deletes.

## Ask the owner
1. Which Google account should the business media live in? (Same account on phone and computer.)
2. Do you have branches or more than one location? (If yes, make one subfolder per branch inside each day's folder, e.g. `1 Inbox/2026-11-20/Branch A/`, so captions say the right place.)
3. When do you usually finish shooting for the day? (The build should run after that, e.g. 11 PM, or the next morning.)
4. Do you sometimes shoot customers or clients? (Explain the `Consent OK` folder: only media where the person said yes goes there.)
5. Anything the owner shoots that should never be posted? (behind-the-scenes mess, the kitchen at closing, staff areas)

## How it runs
1. **Folders** (made once in setup, see SETUP Stage 1): `Content Autopilot/1 Inbox/`, `1 Inbox/Consent OK/`, `2 Ready/`, `3 Used/`, `Music/`, `Brand/`.
2. **Daily folder:** at the end of each build, create tomorrow's folder `1 Inbox/<YYYY-MM-DD>/` (and branch subfolders if any), so the owner always sees today's date ready on the phone. Files dropped straight into `1 Inbox/` (not in a dated folder) are also picked up and filed by their upload date.
3. **Gather:** list every file added since the last successful build (read the last run time from `my-business/content/log.md`). Catch up on days the computer was off.
4. **Read basic info** for each file with ffprobe (videos: length, resolution, orientation, frame rate; photos: size). Make a working list in `my-business/content/<date>/media-list.md`: file name, type, length, resolution, branch, consent folder yes/no.
5. **Copy** the files to a local working folder (`my-business/content/<date>/raw/`) if the Drive folder is streaming; never edit the originals.
6. After the day's posts are approved and done (C8), **move** the used originals to `3 Used/<date>/`. Unused good media stays in the inbox for later days (C2 may reuse it within the week). Never delete.
7. If no new media arrived: say so in the REVIEW file and plan from unused good media of the last 7 days, or tell the owner "no new uploads today" and make only story cards or a text post if the brief allows.

## Test
Owner uploads 1 photo and 1 video from the phone. Find both, show length and resolution, create today's dated folder, and confirm the owner can see it in the Drive app.

## Safety
- Never delete or rename the owner's originals. Moves only inside `Content Autopilot/`.
- Media outside `Consent OK/` with an identifiable customer or client is not used (see safety_rules.md, "People in photos and videos").
- Tell the owner when Drive storage is getting full; they clear it themselves.
