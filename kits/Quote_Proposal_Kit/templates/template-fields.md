# Template fields (for `quote_template.docx` and `proposal_template.docx`)

The two Word templates in this folder use these fields. `quote_tool.py` (made in setup, block Q4) replaces each `{{FIELD}}` and adds one table row per line item. If the owner uses their own template, Claude adds these fields to a copy of it (in `my-business/templates/`), keeping the owner's layout.

## Business (filled once in setup)
| Field | What goes in it |
|---|---|
| `{{BUSINESS_NAME}}` | The owner's business name |
| `{{BUSINESS_CONTACT}}` | Email, phone, website, as the owner wants it shown |
| `{{BUSINESS_DETAILS}}` | Registration or tax number line, only if the owner gives it and wants it shown |

## Per quote
| Field | Source |
|---|---|
| `{{DOC_STATUS}}` | "DRAFT, not yet approved" until approved, then removed |
| `{{QUOTE_NO}}` | Next quote number, plus version (Q-0015 v1) |
| `{{DATE}}` | Date the quote was made |
| `{{VALID_UNTIL}}` | Date plus the validity in the price book |
| `{{CLIENT_NAME}}` | Client's name as they wrote it |
| `{{CLIENT_CONTACT}}` | Client's email; job area or address only if needed for the job |
| `{{JOB_TITLE}}` | The job in a few words |
| `{{SCOPE_SUMMARY}}` | What's being quoted, from Q3, in plain words |
| `{{INCLUDED}}` | "Always included" items from the price book plus what the client asked for |
| `{{NOT_INCLUDED}}` | Exclusions from the price book, plus anything the client asked about that isn't quoted |
| `{{ASSUMPTIONS}}` | Sizes, quantities and details the quote is based on ("based on 12 m2 of tiling as described") |
| `{{SUBTOTAL}}` `{{DISCOUNT}}` `{{TAX}}` `{{TOTAL}}` `{{DEPOSIT}}` | From `quote_tool.py` only. Discount and tax lines are removed if the price book has none |
| `{{PAYMENT_TERMS}}` | Deposit and payment wording, word for word from the price book |
| `{{TERMS}}` | The owner's terms word for word, or the sample terms with the heading "TEMPLATE, NOT LEGAL ADVICE", or removed |
| `{{SIGN_NAME}}` | Owner's name and title |

## Line items table
The first table with `{{ITEM}}` in a row is the line items table. That row is copied once per line:
`{{CODE}}` · `{{ITEM}}` · `{{QTY}}` · `{{UNIT}}` · `{{UNIT_PRICE}}` · `{{LINE_TOTAL}}`

## Proposal only
| Field | Source |
|---|---|
| `{{CLIENT_GOALS}}` | The client's goals in their own words from the request |
| `{{APPROACH}}` | What the owner will do, from the scope (Q3) and the owner's past proposal wording |
| `{{TIMELINE}}` | Only timelines the brief or the owner gives; otherwise `[CHECK: timeline]` |
| `{{OPTIONS}}` | Only packages that exist in the price book, with their exact contents and prices |
| `{{WHY_US}}` | Only facts from the brief (no invented years, awards, client counts or results) |
| `{{NEXT_STEPS}}` | The owner's next step after a yes (from the brief) |

## Rules
- Any field with no real value is removed or set to a `[CHECK: ...]` placeholder, never filled with a guess.
- A finished document with any `[` left in it can't be approved.
