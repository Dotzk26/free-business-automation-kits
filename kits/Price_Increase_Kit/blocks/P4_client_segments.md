# Block P4: Client segments

**What it does:** puts every client in one group so each gets a notice that fits: **Long-term** (a thank-you for their years), **Standard**, **Recent** (short and clear, no "after all these years"), **VIP** (only clients the owner names, often with a personal line or a smaller step), and **Grandfathered** (they keep today's price until an end date the owner picks). Clients the owner will handle personally are **Leave out**.
**Good for:** a notice that sounds like the owner knows the client, without writing 60 emails by hand.
**Starting trust level:** 1 (Report). It only sets groups in the owner's own sheet.

## The rules (formula in the Segment column)
1. A date in **Grandfather until**: **Grandfathered** (this beats everything else).
2. A **Segment override** of VIP, Long-term, Recent or Standard: that group.
3. No **Client since** date: **No start date** (status Missing info; the owner fills it or picks a group).
4. Months as client at or above the long-term limit (default 24): **Long-term**.
5. Months as client below the recent limit (default 6): **Recent**.
6. Otherwise: **Standard**.
"Leave out" in Segment override takes the client out of notices altogether (status Left out).

## Ask the owner
1. Do 24 months (long-term) and 6 months (recent) suit you?
2. Anyone who should be a VIP? (You may show the clients who pay the most per month from the sheet to help them think. Never mark anyone VIP yourself.)
3. Should VIPs get a smaller step, a personal line, or both? (A smaller step means a per-client new rate the owner says.)
4. Would you like anyone to keep today's price for a while? Until when?
5. Anyone you'll tell personally, or whose price isn't changing?

## How it runs
1. Read the Clients tab. Show counts per group and the names in VIP, Grandfathered and Leave out.
2. Write the owner's choices: Segment override (VIP, Leave out, or a different group), Grandfather until (a real date), per-client new rate for VIP steps.
3. Note each choice in the price plan ("Grandfathered: Helen until 30 April 2027, owner's words, date").
4. Hand the groups to P5 (dates) and P6 (which template each client gets).

## Test
Show the owner 2 clients per group and ask "Does this group feel right for them?"

## Safety
- VIP, grandfathering and Leave out are always the owner's decision.
- Group names stay inside the sheet and the REVIEW. A notice never says "you are a VIP" or "as a recent client" unless the owner wants that wording.
