# BONUS: Capability statement from your proof library

**What the owner gets:** a one or two page capability statement (who you are, what you do, relevant past work, certificates, codes, contact line) built **only** from the proof library, kept up to date every month. Many buyers and funders ask for one, and it's handy for "meet the buyer" events and supplier registrations the owner fills in themselves.
**How it works:** reads `PROOF_INDEX.md` and the bidder profile, drafts the statement in Markdown (and a Word copy if the packages are installed), with every fact sourced and gaps flagged, then checks monthly for changes (new projects, expired certificates).
**Starting trust level:** 2 (Draft). A file in `my-business/capability-statement/`. Claude never sends or uploads it.

## When to offer it
- After the first full week, or when the owner mentions a capability statement, a supplier profile, a buyer event, or a checklist asks for one.

## The rules that matter
- Same honesty rules as T7: only sourced facts, gaps flagged, numbers copied exactly with dates.
- Past clients are named only if the proof library says the owner may name them; otherwise "a county department" or similar.
- No "leading", "best" or similar claims unless the owner has a source and wants it.
- The contact line uses only what the owner gives for it (usually a business email and website). No personal phone numbers unless the owner asks.

## Set it up
Create `my-business/capability-statement/` with `RULES.md` (layout as `templates/finder-RULES.md`, keeping only what applies: sections wanted, length, clients that may be named, contact line, voice, change log), `log.md`, and `TASK.md` (written like `templates/finder-run-task.md`, run once a month). Test, then schedule with the owner's approval, as in SETUP Stage 7.

## Ask the owner
1. Who reads it most? (public buyers, foundations, prime contractors) That sets the order of sections.
2. One page or two?
3. Which past clients may be named?
4. What contact details go at the bottom?
5. Do you have a logo file to add? (they drop it in the folder)

## How it runs
1. **First draft:** sections: summary (2 or 3 lines), core services, past performance (3 to 5 sourced projects), differentiators (only sourced facts), certificates and registrations (names and expiry, never numbers unless the owner adds them), codes (owner confirmed), contact line. Tag sources; list gaps at the end.
2. **Owner review:** read it together; save corrections to the proof library.
3. **Monthly check:** compare with PROOF_INDEX.md: new projects worth adding, expired or soon-expiring certificates, figures that changed. Propose a new version in the weekly digest; the owner says yes before anything changes.
4. Keep every version (`capability-statement-<date>.md`); never delete old ones.

## Test
Build the first draft with the owner and check each line: "Is this true and current?"

## Safety
- Draft only. Never sent, uploaded or posted by Claude.
- No invented facts, clients, figures or claims.
