# Block O3: Client folder from the owner's template

**What it does:** makes the new client's folder in the owner's Google Drive, named by the owner's rule, with the owner's own subfolders and template files, and puts the link in the tracker.
**Good for:** never again starting a client with files scattered across email, desktop and Downloads.
**Starting trust level:** 1 (Report). Creating a folder inside the owner's own Drive parent folder, from the owner's own template, is allowed after the owner approved the template in setup. **Sharing is always the owner's job.**

## Ask the owner
1. Do you already have a client folder template? Where is it? (Find it read-only.) If not, start from `templates/client-folder-template.md`.
2. Where do client folders live? (the **parent folder**, for example `Clients` or `Clients/2027`)
3. How should folders be named? (default `[Client name] [YYYY-MM]`, for example `Rosa Bakery 2027-03`)
4. Which template files go in each new folder? (for example an empty project notes doc, a brand assets folder, your welcome guide PDF)
5. Do you share the folder with the client? (Most do, from Drive's Share button; Claude shows you, you click.)

## The 3 routes (chosen in SETUP Stage 1)
| Route | When | How Claude makes the folder |
|---|---|---|
| **A. Drive connector** | a Drive tool can create folders (and copy files, if available) | creates the client folder under the parent, then each subfolder, then copies the template files (Google Docs copy properly this way) |
| **B. Google Drive for desktop** | the synced Drive folder is on this computer | creates the folders inside the synced parent folder with normal file commands and copies Word, Excel and PDF template files; Google Docs files need route A or "Make a copy" by the owner (HELP.md, "Copying template files") |
| **C. Owner makes it** | neither works | writes the folder name and subfolder list in the REVIEW; the owner makes it in about a minute (or drags a copy of their template folder) and pastes the link to Claude |

## How it runs
1. For each new client from O1, build the folder name from the naming rule. If a folder with that name already exists, don't touch it: use it if it's clearly this client's (ask in the REVIEW if unsure), or add a number.
2. Create the folder and subfolders (route A or B), copy the template files, and rename only the copies (for example `Project notes - Rosa Bakery`). Never edit the template itself.
3. If the intake doc route is on, O5 saves the intake checklist in the folder.
4. Put the folder link in the tracker (O2). Add to the REVIEW: "Folder made: Rosa Bakery 2027-03. Share it with Rosa when you're ready (Share, rosa@example.com, Editor)."
5. Log it.

## Test
In setup, make the first client's folder only after the owner says "yes, make it". Open it together, check the names, and show how to share it.

## Safety
- Never change sharing, never share with the client yourself, never make a folder public or "anyone with the link".
- Never delete, move or rename the owner's existing folders or files. Never edit the template.
- Never put sensitive client documents in a folder that is shared more widely than that client.
