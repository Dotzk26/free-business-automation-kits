# Block T7: Answer drafts from the proof library

**What it does:** for a Go, drafts the narrative answer sections the checklist marked "Claude can draft" (for example company overview, relevant experience, approach and method, quality, social value, project description, outcomes and evaluation), using **only** the owner's real past material in the proof library. Every fact carries its source. Anything it can't prove becomes a `[GAP]` for the owner to fill.
**Good for:** starting from a solid first draft built from your own past work, instead of a blank page.
**Starting trust level:** 2 (Draft). Drafts are files in the bid folder. Claude never pastes them into a portal and never submits.

## Ask the owner
1. Which questions do you want drafted? (default: all marked "Claude can draft" in the checklist)
2. Your writing voice: show me 1 or 2 past answers you were happy with (they go in the proof library's `09_boilerplate`).
3. Anything you never want said? (claims, clients you can't name, old projects)

## How it runs
1. **Check first:** the checklist exists, the funder or buyer has no AI rule that blocks drafting (if it does, stop and ask the owner), and `PROOF_INDEX.md` is up to date (add any new proof files first).
2. **For each question,** in `drafts/Q<number>_<short>.md` from `templates/answer-draft-template.md`:
   - restate the question, the word or page limit and any scoring guidance;
   - pick the proof that fits (past projects, case studies, policies, certificates, CVs, boilerplate) from the index;
   - write the answer in the owner's voice, answering the question in the order it asks, inside the word limit;
   - tag every factual sentence `[Source: file name]`;
   - put `[GAP: ...]` wherever the question needs something the library doesn't have (for example "a similar contract in the last 3 years", "your staff numbers", "a named reference who agreed", "how you'd measure outcomes for this program");
   - put `[CHECK: ...]` on anything dated, expiring or uncertain;
   - end with the word count and a list of the gaps.
3. **Gap list:** add all gaps to `GAPS.md` in the bid folder, each with a suggested way for the owner to close it ("ask the client from project X whether they agree to be a reference", "add your current insurance certificate"). Claude contacts nobody.
4. **Update the sheet:** Draft status ("Drafted, [N] gaps"), Open gaps.
5. **Owner review:** the next REVIEW says "#41: 5 answers drafted, 4 gaps. Read them in the bid folder." When the owner fills a gap ("Gap 2: we have 14 staff"), Claude updates the draft and adds the new fact to the proof library's `01_company_facts` with today's date and "owner said".

## What a good draft looks like
> We have cleaned three multi-site offices for local councils since 2022, including a two-year contract covering 6 buildings [Source: 02_past_projects/Council_offices_case_study.pdf]. Our cleaning staff complete induction training before their first shift [Source: 05_policies/Training_policy_2026.docx]. [GAP: the tender asks for your approach to out-of-hours security checks; no proof file covers this.]

## Test
Draft one answer for the Stage 6 practice Go. Read it with the owner sentence by sentence: "Is every fact true and still current?" Remove or fix anything they question, and add their corrections to the proof library.

## Safety
- No invented facts, ever (safety_rules.md, "Honesty rules"). When in doubt, it's a gap.
- No copying other organizations' bids or the funder's example answers.
- Drafts are labelled "DRAFT for owner review, not for submission as is". Remove source tags before submitting (the owner does this; Claude can make a clean copy without tags when the owner asks, keeping the tagged copy).
- Never write declarations, pricing or financial statements.
