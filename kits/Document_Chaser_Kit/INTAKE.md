# INTAKE: how documents reach the practice, and the secure route for each

Claude reads this in setup Stage 2 and whenever the owner adds a way for clients to send documents. Every route ends in the same place: the item marked Received (or To confirm) in the tracker, with the date, where it arrived and the file name. The document itself stays where it arrived.

## Summary
| Route | How Claude sees it | Secure for sensitive documents? | Who does what |
|---|---|---|---|
| **Client portal** (the practice's own portal or practice software) | Claude never logs in. It reads the portal's notification emails in Gmail if the portal sends them ("2 new files from Maria"), or a Drive folder the portal syncs to, if the owner set that up | Yes, usually the best route | Owner keeps the portal; Claude marks items from notifications; the owner confirms what the notification doesn't name |
| **Google Drive folder per client, shared only with that client** | **Automatic.** The Drive connector lists new files at each check and reads text in PDFs and Google Docs | Yes, if shared only with that client's email | Claude can create the folder (if a tool allows; ask first). **The owner shares it** |
| **Email attachments to the practice Gmail** | **Automatic.** The Gmail connector finds emails from the client with attachments | Depends on the owner's rules; not suggested for sensitive documents when a portal or folder exists | Claude marks items; the owner moves files into their own system if they want |
| **Paper, post, in person** | The owner tells Claude ("Maria dropped off her bank statements") | Yes (physical) | Claude marks items "Checked by: Owner" |
| **Messaging apps** (WhatsApp, Viber, Messenger, SMS) | Not read. The owner tells Claude if something arrived there | Not suggested by this kit | Claude never asks clients to use them; if a client does, the owner decides |

## Setting up a Drive folder per client
1. **Where:** one parent folder, for example `Clients/`, then one folder per client job: `Clients/Maria Santos/2026 tax return`. The owner picks the naming; Claude writes it in RULES.md.
2. **Create:** if a tool in this session can create Drive folders, Claude asks "Shall I create the folder for [client]?" and makes it. Otherwise Claude shows the owner (Drive, New, Folder). Optional subfolders per checklist group ("Income", "Bank", "ID") only if the owner wants them.
3. **Share (always the owner):** right-click the folder, Share, add the client's own email, choose a role that lets them add files (Editor in most accounts), untick "Notify" if they want to send their own email, and **never** use "Anyone with the link". Claude never changes sharing, because sharing settings decide who can see client documents.
4. **Tell the client:** the first request email includes the folder link (it only works for the client's own Google account) and one line on how to upload from a phone (Drive app, the folder, the + button, Upload or Scan).
5. Clients without a Google account: the owner's portal, or the route the owner prefers. Claude doesn't suggest public upload links.

## Matching a file to a checklist item (C3)
Claude marks **Received** only when all of these are clear:
- **The client:** the file is in that client's folder, or the email comes from that client's address (or a known co-client the owner listed).
- **The document:** the file name or the first page text matches the checklist item (for example "W-2", "P60", "2307", "payslip", "bank statement").
- **The period:** the month or year asked for (for example "January 2027", "tax year 2026", "last 3 months").
- **Readable:** not blank, not password protected, not a photo of something else.
Anything less than clear goes to **To confirm** with a one-line reason. Common reasons: vague file name ("scan.jpg"), an image the connector can't read, a different period, two documents in one file, a file for someone else in the household, a password-protected PDF (the owner asks the client for the password by phone, never by email, or for an unprotected copy through the portal).

**What Claude writes in the tracker:** the document name, the date, where it arrived and the file name, shortened if it contains long numbers. **Never** the contents (amounts, balances, account or ID numbers, addresses).

## Images and scans
- The Drive connector reads text in PDFs and Google Docs, but may skip images (photos, JPG, PNG, HEIC). For an image with a clear file name ("P60 2026.jpg") in the right client's folder, Claude may mark it Received; with a vague name, To confirm.
- If Google Drive for desktop is installed, Claude can look at the synced copy on this computer to recognise the document (only to recognise it; nothing is copied). Ask the owner before using this route.

## Email details
- **Which emails count:** from a client's address in the tracker (or a co-client listed in Notes), with an attachment or a Drive link, since the last check. Portal notification emails from the portal's sender address listed in RULES.md.
- **Drive links in an email:** Claude can only open them if the owner's account has access. If not: To confirm, "client sent a link we can't open".
- **"I already sent it":** not a file. The item stays Missing; the REVIEW says "client says sent, not found" so the owner can check Spam, the portal or another inbox.
- **Never** forward, download to other places, or reply with a client's attachment.

## Numbers in email bodies
If a client types an ID number, account number, tax number or password into an email:
1. Claude doesn't copy it anywhere (not the tracker, REVIEW, log, notification or any draft).
2. The REVIEW says "Client [reference] put sensitive details in an email body. Not copied. You may want to delete that email and ask them to use the portal next time."
3. The next reminder draft adds one friendly line: "For your security, please don't type ID or account numbers into email; the upload link below is the safe way."

## Never
- Log in to portals, client accounts, banks or government sites to fetch documents.
- Suggest public share links, messaging apps or personal email for client documents.
- Change Drive sharing or move, rename or delete client files (unless the owner set up a renaming rule and approved it).
- Ask a client to type a number, date of birth or password into an email.
