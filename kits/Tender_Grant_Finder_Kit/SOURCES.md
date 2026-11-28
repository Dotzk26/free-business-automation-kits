# SOURCES: official tender and grant alert emails, per country (starter list)

Claude reads this in setup Stage 2 and whenever the owner adds a country. **Every entry is marked "verify current URL"**: websites, menus and sign-up steps change, so the owner checks each address in their own browser before signing up. The list was put together on Nov 19, 2026 from the portals' own help pages and public guides; it is a starting point, not a promise that any service works a certain way today.

## The rules for every source
- **The owner subscribes, never Claude.** The owner opens the site, creates their own account if needed (their own details, their own password), and sets up the saved search or email alert. Claude explains the steps in plain words and waits.
- **Email in, no scraping.** Claude only reads the alert emails that arrive in Gmail. It never crawls, scrapes, downloads in bulk or logs into a portal, on a schedule or otherwise. Links inside alerts are opened by the owner.
- **Official first.** Prefer government and funder sites (for example addresses ending in `.gov`, `.gov.uk`, `.gov.au`, `.gc.ca`, `.canada.ca`, `europa.eu`, `.gov.ph`). Be careful with look-alike sites that charge for "registration" on free government portals. If a site asks for money, the owner checks it is the official one before paying anything.
- **Broad keywords first.** Some portals warn that very narrow filters miss opportunities. Start broad; Claude's scoring does the narrowing.
- **Paid tender services the owner already uses** (aggregators that email daily lists) are fine as an email source. This kit doesn't recommend or sell any.
- Record each source's **sender address** and subject pattern in `my-business/RULES.md` once the first alert arrives.

---

## United States
| Source | What it covers | How alerts work (check on the site) | Verify current URL |
|---|---|---|---|
| **SAM.gov, Contract Opportunities** | Federal contract opportunities | Sign in, run a Contract Opportunities search, save it, then turn on notifications for the saved search ("Notify"). Saved searches can be turned off later without deleting them. Bidding on most federal contracts also needs an entity registration in SAM.gov, which the owner does themselves. | sam.gov (verify current URL) |
| **Grants.gov** | Federal grant opportunities | Email subscriptions: all new opportunities, a saved search, or a single opportunity's updates. Check spam folders if alerts don't arrive. Applying needs registrations the owner completes themselves. | grants.gov (verify current URL) |
| State, county and city procurement portals | Local contracts (often more realistic for small firms) | Most states run their own vendor portal with category or keyword notifications. Search "[state] vendor registration bid notifications official". | varies (verify current URL) |
| State and local grant pages, community foundations | Local grants | Many offer email newsletters or funding alerts. | varies (verify current URL) |

## United Kingdom
| Source | What it covers | How alerts work (check on the site) | Verify current URL |
|---|---|---|---|
| **Find a Tender** (central digital platform) | Public sector tenders across the UK, especially higher value | Searching is free; saving searches and getting email alerts needs a free account. GOV.UK's guide says suppliers can set up alerts with "saved searches". | find-tender.service.gov.uk (verify current URL) |
| **Contracts Finder** | Lower value public contracts, mainly England | Saved searches with email alerts from a free account. | contractsfinder.service.gov.uk (verify current URL) |
| **Find a Grant** | UK government grants | Follow a grant for email updates on changes and closing dates; a weekly "new grants" email has also been offered. Check what the notifications page offers today. | find-government-grants.service.gov.uk (verify current URL) |
| Devolved portals: Public Contracts Scotland, Sell2Wales, eTendersNI | Scotland, Wales, Northern Ireland | Each has its own free supplier account and alerts. | varies (verify current URL) |
| Local council and foundation funding lists | Local grants | Email newsletters. | varies (verify current URL) |

## Australia
| Source | What it covers | How alerts work (check on the site) | Verify current URL |
|---|---|---|---|
| **AusTender** | Australian Government approaches to market (tenders) | Free registered user account; choose categories and keywords and get automatic email notifications when matching opportunities are published. AusTender only notifies when all chosen filters match, so keep filters broad. | tenders.gov.au (verify current URL) |
| **GrantConnect** | Australian Government grant opportunities | Free registered user account; notifications of grant opportunities to the nominated email; preferences in the profile. | grants.gov.au (verify current URL) |
| State portals (for example Buying for Victoria, NSW eTendering, QTenders) | State and local tenders | Each has its own notifications. | varies (verify current URL) |

## Canada
| Source | What it covers | How alerts work (check on the site) | Verify current URL |
|---|---|---|---|
| **CanadaBuys** | Federal tender opportunities | Sign in, save a search and follow it for email notifications. CanadaBuys has posted notices about interrupted email notifications in the past, so the owner should also check the site by hand now and then. | canadabuys.canada.ca (verify current URL) |
| Provincial and municipal portals (for example Nova Scotia's tender notification service, MERX for some buyers) | Provincial and local tenders | Varies by province; some are free, some paid. | varies (verify current URL) |
| Grants | Federal and provincial programs | We did not find one official federal grant alert service. Use program pages and newsletters from the departments and foundations that fund the owner's field. | varies (verify current URL) |

## European Union
| Source | What it covers | How alerts work (check on the site) | Verify current URL |
|---|---|---|---|
| **TED (Tenders Electronic Daily)** | Public tenders across the EU above EU thresholds | Free TED account; create search alerts by email or RSS, managed from "My Dashboard". TED's help page mentions a limit of 25 search alerts. | ted.europa.eu (verify current URL) |
| **EU Funding & Tenders Portal** | EU grants (calls for proposals) and Commission tenders | Sign in with EU Login; save a search and enable notifications; emails go to the EU Login address. An RSS feed also exists. | ec.europa.eu, Funding & Tenders Portal (verify current URL) |
| National portals in each member state | National and local tenders below EU thresholds | Each country has its own; search "[country] public procurement portal official". | varies (verify current URL) |

## Philippines
| Source | What it covers | How alerts work (check on the site) | Verify current URL |
|---|---|---|---|
| **PhilGEPS** (Philippine Government Electronic Procurement System) | Government bid notices | Registered suppliers can receive automatic notifications of bid opportunities matching their registered business category at their registered email (per PhilGEPS documents). Registration and membership levels may involve fees and documents; the owner checks current rules on the official site. | philgeps.gov.ph (verify current URL) |
| Grants | Government and donor grants | We did not find one official grant alert service. Check program pages and newsletters of agencies and funders in the owner's field (for example DOST or DTI programs, foundations, embassy small grants). | varies (verify current URL) |

## Any other country
1. Search "[country] government tenders portal official" and "[country] government grants portal".
2. Check that the address is a government or funder domain, not a paid look-alike.
3. Look for "alerts", "notifications", "saved search" or "subscribe" in the site's help.
4. Add it to `my-business/RULES.md` with the sender address once the first alert arrives, and to this owner's source table in `my-business/setup-status.md`.

## Manual links (any source without email alerts)
The owner pastes a notice, a link plus the notice text, or saves a PDF into `my-business/bids/_incoming/` and says "new opportunity". Claude treats it like an alert. Claude does not open the link on its own.
