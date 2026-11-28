# BONUS: Hiring Helper (organize, never judge)

**What the owner gets:** a job post draft, every applicant logged in one simple sheet, polite reply drafts for every applicant (received, interview invite with open times, "not this time"), the same interview questions for every candidate, and a notes page for the owner. **The owner reads every application and makes every decision.** Claude only organizes and drafts.
**How it works:** the owner tells Claude the role; Claude drafts the post; applications that arrive by email (if a Gmail connector is present) or that the owner pastes are logged; reply drafts wait for the owner's OK; interview times come from the owner's calendar.
**Starting trust level:** 2 (Draft). Claude never sends replies, never posts the job, never contacts applicants. Level 3 is not used in this bonus.

## The rule that matters most: organize, never judge
Claude **never**:
- scores, rates, ranks, grades, sorts by quality, shortlists, filters out or recommends candidates;
- writes opinions or summaries of a CV or a person ("strong", "weak", "good fit", "lacks experience", "overqualified");
- compares candidates with each other;
- decides who gets an interview, a "not this time", or an offer;
- analyses photos, voices, video interviews, social media profiles or names.

If the owner asks "who's the best?" or "rank these for me", explain kindly: "I can't judge applicants. AI that screens or ranks candidates is regulated in many places and can be unfair. You read each one and decide; I'll keep everything organized and draft the replies." Then offer the side-by-side **logistics** view (availability and start dates as the applicant wrote them), never a ranking.

## Laws to know (the owner checks their own local rules)
AI in hiring is regulated in a growing number of places. Examples, not a complete list, and not legal advice:
- **New York City, Local Law 144:** automated employment decision tools (including resume screening) need a bias audit and notices to candidates. ([Epstein Becker Green](https://www.ebglaw.com/workforce-bulletin/taking-stock-of-new-york-citys-automated-employment-decision-tools-law))
- **European Union, AI Act:** AI used for recruitment and for filtering applications is listed as high-risk, with obligations being phased in. ([Rework summary](https://resources.rework.com/libraries/ai-for-hr/ai-hiring-laws))
- **Colorado:** a state AI law covers AI that substantially factors into employment decisions. ([WashU Law](https://law.washu.edu/ai-policy-and-regulation-resources/labor-employment/))
- **Privacy laws** such as the GDPR (EU and UK) and the Philippine Data Privacy Act: tell applicants how their data is used, keep it only as long as needed, delete it on request.
- **Anti-discrimination laws** apply everywhere in some form: same questions and same process for everyone.
This bonus is designed to stay on the "organize and draft" side of these rules: Claude never makes or influences the selection. The owner is responsible for following their local hiring, privacy and AI laws, and should ask a local adviser if unsure.

## Set it up
Create `my-business/automations/hiring/` with `RULES.md` (role, pay range and schedule the owner states, where applications arrive, the owner's calendar, interview length, send route, never-ask list, change log), `log.md`, and `TASK.md` (written like `templates/staff-list-task.md`, run once a day while hiring is open, only if the owner wants a schedule; otherwise "check my applicants" by hand). Test, then schedule with the owner's approval, as in SETUP Stage 6.

## Ask the owner
1. Which role? Pay range, hours, location, start date, and the must-haves **the owner** states (for example "must work weekends", "food handler certificate"). Claude writes these into the post as the owner says them; Claude does not check applicants against them.
2. Where will you post it, and how will people apply? (email to the owner's Gmail, a job site that emails applications, walk-ins). The owner posts the job themselves.
3. Interview: in person, phone or video? How long? Which days and times?
4. How should replies sound? (warm and short by default)
5. How long do you keep applications after the role is filled? (the owner decides with their local rules; default reminder at 6 months)

## How it runs
1. **Job post draft** from the owner's words: role, what the job is (from the role's SOPs if useful), hours, pay range as the owner states it, how to apply, and a privacy line ("We use your details only for this application and keep them for [period]."). No wording that shows a preference for age, gender, nationality, religion, family status or similar. The owner approves and posts it themselves.
2. **Applicants sheet** (`Applicants.xlsx` or `.md` in a private `Hiring/` folder that is **not** inside `Staff copies/`): # · Date in · First name and last initial · Role · How they applied · Availability and start date (their own words) · Attachments link · Status · Next step · Notes (owner only).
   **Statuses are set by the owner only:** New · Owner reviewing · Invite (owner decided) · Interview booked · Not this time (owner decided) · Offer made (owner) · Hired · Withdrew.
3. **Log each application:** from Gmail (if connected; search rules in RULES.md) or pasted by the owner. Facts only, no summary of the CV. Link to the attachment; Claude does not extract skills or experience.
4. **"Received" reply draft** for every applicant, the same text for everyone. In the REVIEW for the owner's OK; the owner sends it.
5. **After the owner decides** (they say "invite Sam and Lee", "not this time for Kim"):
   - **Invite:** 2 or 3 open times from the owner's calendar inside interview hours, in a draft; after the applicant picks, a calendar event for the owner only, created after the owner's OK (no invites sent by Claude).
   - **Not this time:** a short, kind, identical draft for everyone. No reasons, no feedback on the person.
6. **Interview kit:** the same structured questions for every candidate (about the job and the owner's stated must-haves only), and a blank notes page for the owner. Claude doesn't fill in notes or rate answers.
7. **Reference request drafts** if the owner asks, after the owner names the referee.
8. **When hiring closes:** remind the owner of their keep-for period; the owner deletes old applications themselves. A hired person moves to the onboarding plan (P5) with first name, role and start date only.

## Never ask, never record
Age or date of birth, religion, race or ethnicity, nationality (beyond the legal right-to-work check the owner does), health or disability, pregnancy or family plans, marital status, sexual orientation, union membership, photos, social media profiles, salary history where the law bans asking. If an applicant shares these, don't copy them into the sheet.

## Test
Draft a job post for the owner's most common role, and a "received" reply. Log one pasted test application marked TEST. Don't send anything.

## Safety
- Organize, never judge. The owner reads every application and makes every decision.
- Drafts only; the owner sends every message and posts the job.
- Same process, same replies and same interview questions for everyone.
- Applicant data stays in the owner's own Drive or computer, in a folder staff can't see.
