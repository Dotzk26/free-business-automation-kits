# Block P1: Job folders

**What it does:** keeps one Drive folder per job where site photos and notes land, and at each run finds what's new since that job's last sent update.
**Good for:** owners whose photos are spread over 3 phones and never in one place.
**Starting trust level:** 1 (Report). It reads folders and writes only to the owner's own files. It never moves, renames or deletes photos.

## Ask the owner
1. Which jobs are active? Which ones should get updates (some small jobs don't need them)?
2. Who takes photos on each job, and do they have the Google Drive app? (Sharing is set by the owner, never by Claude.)
3. A short name for each job folder (for example `J-101 Lee kitchen`). No full street address in folder names.

## Folder layout (in the synced Drive folder)
```
Job Updates/
  Job_Sheet.xlsx                (if the owner chose the Drive route)
  J-101 Lee kitchen/
    Photos/                     crew drop photos here (subfolders by day are fine)
    Photos/Send/                optional: owner's own picks (always used first)
    Notes/                      Site notes Doc or text files (CHANNELS.md)
    Updates/                    PDFs Claude makes, one per update
    Not for client/             never used in updates
```

## How it runs
1. **Which jobs:** Jobs tab rows with Job status "Active" whose "Next update due" is today or earlier, plus any job the owner called a milestone for since the last run (`my-business/jobs/<id>/notes.md` lines starting "milestone").
2. **Since when:** the job's "Last update sent" date in the Job Sheet (or the start date for a new job).
3. **List new files** in `Photos/` (and its subfolders, except anything under `Not for client/`) with a date after that point. Note file name, size, type and date. Ignore non-image files except PDFs and notes.
4. **List new notes:** `Notes/` files, the Site notes Doc (route B), `my-business/jobs/<id>/notes.md` (route A), audio files (listed for the owner, not read).
5. If a job has **no new photos and no new notes**, don't draft an update for it. Put it in the REVIEW as "Nothing new for J-101 this week: skip, or send a short 'no site work this week' note?" (owner decides).
6. Hand the list per job to P2.

## Test
In setup Stage 4, create the folders for one job, upload 2 photos, and check they are listed with the right dates.

## Safety
- Read only. Never move, rename, delete or re-share anything.
- Never read folders outside `Job Updates/` and the kit folder.
