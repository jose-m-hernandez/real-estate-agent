# Real Estate Research - File Index

**Last Updated:** [Date]

---

## Folder Structure

```
real-estate-agent/
|
+-- .claude/commands/              # 17+ skill definitions
|
+-- .github/                       # CI: unit tests on push and pull request
|   +-- workflows/unit-tests.yml
|
+-- .vscode/                       # Editor settings (tracked)
|   +-- settings.json
|
+-- buyer-profile/                 # YOUR personal data (gitignored)
|   +-- finances.md               # Income, expenses, down payment, max PITI
|   +-- search-criteria.md        # Gates, location rings, price range
|   +-- scoring.md                # Weighted scorecard, verdicts, DIY assessment
|   +-- family.md                 # Household members, preferences
|   +-- market.md                 # Local tax rates, insurance, STR rules
|   +-- contacts.md               # Agents, lenders, inspectors
|   +-- timeline.md               # Key dates and milestones
|   +-- prospectus.md             # Buyer brief for agents/lenders
|   +-- PITI capacity.md          # Financial parameters (supplemental)
|   +-- scorecard.csv             # Machine-readable scorecard (supplemental)
|
+-- buyer-profile.example/        # Placeholder configs for new users (tracked)
|
+-- contacts/                     # All contacts & communications (gitignored)
|   +-- contacts.md               # Master contacts list
|   +-- contacts.csv              # Contacts spreadsheet
|   +-- (transcripts, recordings)
|
+-- conversations/                 # Strategy call notes (gitignored)
|   +-- YYYY-MM-DD-*.md
|
+-- _inbox/                        # Unsorted incoming items
|
+-- examples/                     # Fictional demo input for /daily-search demo (tracked)
|   +-- daily-search.md           # Invented budget, criteria, and two listings
|
+-- offers/                        # Pre-escrow negotiations (gitignored)
|   +-- [address]/
|
+-- properties/                    # All property research & tours (gitignored)
|   +-- [address]/                 # Property-specific folders
|   +-- tour-days/                 # Multi-property tour docs
|
+-- research/                      # General market research (gitignored)
|   +-- watched-properties.csv    # Master property tracker
|   +-- neighborhoods.md          # Area notes from tours
|   +-- amenities-guide.md        # Grocery, restaurants, parks by town
|
+-- templates/                     # Reusable templates (tracked)
|   +-- kids-house-hunt.md        # Printable kids scavenger hunt
|   +-- kids-checklist-apple-notes.md   # Apple Notes format
|   +-- adult-checklist-apple-notes.md  # Apple Notes format
|
+-- docs/                          # Decision records (tracked)
|   +-- decisions/                 # One record per file, dated
|
+-- tests/                         # unittest suite for tools/formulas.py (tracked)
|   +-- test_formulas.py
|   +-- test_quick_reference.py
|
+-- tools/                         # formulas.py: closing, 5-year and loan formulas
|   +-- formulas.py
|
+-- Root files
    +-- AGENTS.md                  # Project instructions & skill reference
    +-- FILE-INDEX.md              # This file
    +-- README.md                  # Open source documentation
    +-- LICENSE                    # MIT license
    +-- .gitignore                 # Excludes personal data
```

---

## Available Skills

| Phase | Skills |
|-------|--------|
| **Research** | `/research-property` `/comps` `/adu-feasibility` `/market-research` `/daily-search` |
| **Touring** | `/tour-prep` `/tour-day` `/post-tour` `/process-transcript` `/compare-properties` |
| **Offers** | `/financing-plan` `/assumable-loan` `/offer-strategy` `/disclosure-review` `/inspection-review` `/negotiate` `/escrow-tracker` |

---

## Key Documents by Use Case

### "I need to track an active escrow"
1. Create `offers/[address]/ESCROW-CHECKLIST.md` using `/escrow-tracker`
2. Organize transaction docs in numbered subfolders (01-offer/, 02-disclosures/, etc.)

### "I want to research a new property"
1. Run `/research-property [address] - [price]`
2. Find analysis in `properties/[address].md`

### "I want to review what we saw on tour day"
1. Check `properties/tour-days/YYYY-MM-DD-tour-summary.md`
2. Run `/post-tour` for each property with strong interest

### "I need to explain this to my partner"
1. Financial summaries include plain English section when `buyer-profile/family.md` specifies partner preferences

### "I need a contact"
1. `buyer-profile/contacts.md` or `contacts/contacts.md`

---

## Naming Conventions

| Type | Format | Location |
|------|--------|----------|
| Property research | `[address]-[topic].md` | `properties/[address]/` |
| Tour days | `YYYY-MM-DD-tour-*.md` | `properties/tour-days/` |
| Conversations | `YYYY-MM-DD-[person]-*.md` | `conversations/` |
| Contacts/transcripts | `YYYY-MM-DD [person] *.txt` | `contacts/` |

---

## Escrow Folder Structure (When in Contract)

When you enter escrow on a property, create this structure:

```
offers/[address]/
+-- 01-offer/          # Purchase agreement docs
+-- 02-disclosures/    # Seller disclosures
+-- 03-inspections/    # Home, termite, chimney inspections
+-- 04-bids-quotes/    # Contractor bids
+-- 05-title-escrow/   # Title and escrow docs
+-- 06-loan/           # Loan documents
+-- 07-insurance/       # Insurance quotes and policies
+-- 08-negotiations/    # Repair requests and credits
+-- 09-closing/         # Closing documents
+-- archive/            # Superseded documents
+-- working/            # Active analysis and planning
+-- ESCROW-CHECKLIST.md # Timeline & tasks
+-- INDEX.md            # Property overview
+-- TIMELINE.md         # Key dates
```

---

*Update this index as your search evolves.*
