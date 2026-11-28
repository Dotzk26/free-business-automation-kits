# SYSTEM: Video editing from your phone

**What the owner gets:** they upload a raw video to a Google Drive folder from their phone; Claude sees it, edits it (cuts, captions, zooms, text, sound) with the free AI video editor, and sends "your video is ready". They give notes in plain words and post it themselves.
**Built from:** Block 6 (Process files) + the free AI video editor.
**Starting trust level:** 2 (the owner reviews and posts).

## How to build it
1. Set up the editor first: follow `bonus/BONUS_video_editor.md` (free247editor by rieCodes, free and open source; Claude installs it with the owner's OK).
2. Then follow that file's "Optional automation" section: check the Drive folder at set times, copy new videos to the editor's `inbox`, run the edit, notify the owner.
3. Pair it with `systems/10_content_4x.md` so every edit follows the format of the owner's best videos.

## Safety
- One video at a time; check free memory first. Run heavy edits when the owner isn't using the computer.
- Only footage the owner has the right to use; local transcription for client or customer footage.
- Never posts the video.
