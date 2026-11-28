# Block C2: Client folders and upload route

**What it does:** makes sure each client has a secure place to upload documents (the owner's portal, or a Google Drive folder shared only with that client), and that the first request points there.
**Good for:** getting documents out of email threads and into one place per client.
**Starting trust level:** 1 (Report) for checking; creating a folder needs the owner's yes each time. Sharing is **always the owner's job**.

## Ask the owner
1. Portal or Drive folder for this client? (from the brief's default)
2. Folder naming (once, in setup): for example `Clients/<client>/<job>`.
3. Subfolders per group (Income, Bank, ID)? Default: no, one folder per job.

## How it runs
1. **Portal clients:** write "Client portal" as the upload route and the portal's notification sender in RULES.md. Nothing to create.
2. **Drive clients:** check the folder exists (Drive connector). If not: ask "Shall I create the folder `Clients/Maria Santos/2026 tax return`?" and create it only after a yes, if a tool allows it. Otherwise show the owner how (Drive, New, Folder).
3. **Sharing:** tell the owner exactly what to do: "Please open the folder, click Share, add maria@example.com as Editor, and don't use 'Anyone with the link'." Wait for "done". Claude never changes sharing.
4. Save the folder link in the tracker (Folder or portal link). The first request (C6) includes it.

## Test
In setup, check one folder together: right client name, shared only with the client's email (the owner looks at the Share box and tells Claude), link in the tracker.

## Safety
- Never change Drive sharing or permissions, never make a link public, never move or delete client files.
- If the owner asks Claude to "just share it", explain kindly that sharing decides who can see client documents, so the owner clicks it themselves. Show the steps.
