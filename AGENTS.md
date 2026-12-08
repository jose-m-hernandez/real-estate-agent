# AGENTS.md

This file provides guidance to Claude Code (claude.ai/code) when working with this real estate research toolkit.

## Project Overview

A Claude Code-powered home buying toolkit with 17 skills covering the full purchase lifecycle: research, touring, offers, negotiation, and escrow. Configure your search in `buyer-profile/` and the skills adapt to your market, budget, and family.

## Setup

Follow the [README](README.md) for a calculator example and a fictional search with `/daily-search demo`. For a live search:

1. Copy `buyer-profile.example/` to `buyer-profile/`
2. Fill in your financial parameters, search criteria, family context, and local market data
3. Run `/daily-search` to start finding properties

## Configuration Architecture

All personal data lives in `buyer-profile/` (gitignored). Skills read these files at runtime:

| Config File | What It Contains | Used By |
|-------------|------------------|---------|
| `buyer-profile/finances.md` | Income, down payment, max PITI, rate | `/research-property`, `/financing-plan`, `/daily-search`, `/offer-strategy`, `/escrow-tracker`, `/assumable-loan` |
| `buyer-profile/search-criteria.md` | Gates, location rings, price range, ZIPs | `/daily-search`, `/research-property`, `/compare-properties` |
| `buyer-profile/scoring.md` | Scorecard weights, verdicts, DIY capabilities | `/research-property`, `/compare-properties`, `/post-tour` |
| `buyer-profile/family.md` | Household members, preferences, output style | `/tour-prep`, `/tour-day`, `/post-tour`, `/process-transcript` |
| `buyer-profile/market.md` | Tax rates, STR rules, fire/flood, coastal or flood-zone rules, if any | `/market-research`, `/research-property`, `/financing-plan`, `/daily-search`, `/adu-feasibility` |
| `buyer-profile/contacts.md` | Agents, lender, inspector contacts | `/process-transcript`, `/tour-day` |

## Available Skills

### Research Phase
| Skill | Purpose |
|-------|---------|
| `/research-property` | Full analysis of a specific property with scorecard |
| `/comps` | Find comparable sales to validate asking price |
| `/adu-feasibility` | Deep dive on ADU potential, costs, ROI |
| `/market-research` | Local market research, regulations, financing |
| `/daily-search` | Morning routine to catch new listings |

### Touring Phase
| Skill | Purpose |
|-------|---------|
| `/tour-prep` | Pre-tour checklist and questions for a single property |
| `/tour-day` | Multi-property tour prep with route optimization |
| `/post-tour` | Capture impressions immediately after touring |
| `/process-transcript` | Extract intel from tour recordings/transcripts |
| `/compare-properties` | Side-by-side comparison of 2-3 properties |

### Offer Phase
| Skill | Purpose |
|-------|---------|
| `/financing-plan` | 5-year financial projection with all costs |
| `/assumable-loan` | VA/assumable loan analysis and comparison |
| `/offer-strategy` | Craft offer terms, contingencies, strategy |
| `/inspection-review` | Analyze inspection report, estimate repairs |
| `/disclosure-review` | Analyze seller disclosures for red flags |
| `/negotiate` | Post-inspection negotiation for credits/repairs |
| `/escrow-tracker` | Track deadlines and tasks once in contract |

### Skill Invocation Reference

#### `/research-property [address] - [price]`
Full property analysis: gate check, PITI, risk assessment, ADU potential, weighted scorecard. Verdict: Strong Buy / Serious / Price Dependent / Reject. Saves to `properties/[address].md`.

#### `/comps [address] - [price]`
Find comparable sales (last 6 months), build comparison table, calculate adjustments, determine fair market value range, recommend offer price.

#### `/adu-feasibility [address] - [lot details]`
Zoning, setbacks, permit requirements, cost estimates by type (detached, garage conversion, junior ADU), rental income projections, ROI, PITI impact.

#### `/market-research [question]`
Local market research agent. Reads `buyer-profile/market.md` for local knowledge. Covers STR regs, permit requirements, fire/flood zones, water concerns, school districts. Example: `/market-research What are the STR rules in [city]?`

#### `/daily-search [demo]`
Searches target areas for new listings and price reductions, checks buyer criteria, and updates `research/watched-properties.csv`. With `demo`, it uses only `examples/daily-search.md` and saves a fictional report to `research/demo-daily-search.md`.

#### `/tour-prep [address]`
Pre-tour research checklist, items to bring, room-by-room inspection checklist, questions for listing agent, red flags to watch, property-specific concerns.

#### `/tour-day [list of properties or areas]`
Multi-property tour prep: optimized route, quick-reference property cards, local amenities (coffee, lunch, restrooms), adult checklist + kids activity (Apple Notes format). Max 6-7 properties. Saves to `properties/tour-days/YYYY-MM-DD-tour-prep.md`.

#### `/post-tour [address] - [observations]`
Capture immediately after touring: gut reaction, room-by-room notes, condition assessment, score adjustments, decision checkpoint (proceed/pass), next steps. Saves to `properties/[address]/post-tour.md`.

#### `/process-transcript [file path]`
Extract intel from recordings: per-property details (price, condition, seller situation, agent intel, red flags), contacts, market intel, time-sensitive action items.

#### `/compare-properties [property list]`
Side-by-side comparison of 2-3 properties: pricing, PITI, location scores, full scorecard, pros/cons, 5-year cost, ADU potential. Final ranking with recommendation.

#### `/financing-plan [address] - [price]. [known issues]. [plans]`
5-year financial projection. Day 0 (down payment, closing costs, reserves, total cash needed), monthly (full PITI breakdown, utilities, maintenance reserve, headroom), years 1-5 (repairs, capital projects, ADU timeline, cash flow), risk analysis (rate sensitivity, major repairs, income disruption).

#### `/assumable-loan [address] - [price], [loan details]`
Compare assumable vs conventional financing: cash to close, retained cash, investment income from retained funds, 5-year and 10-year wealth scenarios, total interest savings. Creates plain English summary for partner.

#### `/offer-strategy [address] - [price]. [market context]`
Market position analysis, price strategy (conservative/competitive/aggressive), contingency recommendations, timeline, earnest money, seller credits, escalation clause, counter-offer scenarios.

#### `/disclosure-review [address] - [observations]`
Reviews your state's seller disclosure packet (California example: TDS, NHD, SPQ) and the preliminary title report. Identifies gate issues, financial impact items, red flags, negotiation points. Verdict: Proceed / Caution / Walk Away. Saves to `properties/[address]-disclosures.md`.

#### `/inspection-review [address] - [findings]`
Categorize findings (safety/major/moderate/minor), estimate repair costs, identify deal breakers, flag items needing expert follow-up, calculate credit request, assess walk-away threshold.

#### `/negotiate [address] - [inspection issues]`
Repair vs credit vs price reduction analysis, request calculation with ranges, seller leverage assessment, request letter framework, counter-offer scenarios, walk-away analysis, timeline management.

#### `/escrow-tracker [address] - accepted [date], [terms]`
Track all contingency deadlines (inspection, loan, appraisal), inspection scheduling, financial requirements, communication log, week-by-week task checklists.

## Project Structure

```
real-estate-agent/
├── .claude/commands/          # Skill definitions (17 skills)
├── buyer-profile/             # YOUR data (gitignored)
│   ├── finances.md            # Income, down payment, max PITI
│   ├── search-criteria.md     # Gates, rings, price range
│   ├── scoring.md             # Scorecard weights and verdicts
│   ├── family.md              # Household, preferences, output style
│   ├── market.md              # Local tax rates, regulations, risks
│   ├── contacts.md            # Agent and lender contacts
│   ├── timeline.md            # Key dates and milestones
│   ├── prospectus.md          # Buyer brief for agents/lenders
│   ├── PITI capacity.md       # Detailed PITI scenarios
│   └── scorecard.csv          # Machine-readable scorecard
├── buyer-profile.example/     # Template configs (tracked in git)
├── contacts/                  # Contacts, transcripts, outreach
├── conversations/             # Strategy call notes
├── _inbox/                    # Unsorted incoming items
├── offers/                    # Pre-escrow negotiations
│   └── [address]/             # Active transaction folder (if in escrow)
│       ├── 01-offer/          # Purchase agreement docs
│       ├── 02-disclosures/    # Seller disclosures
│       ├── 03-inspections/    # Inspection reports
│       ├── 04-bids-quotes/    # Contractor bids
│       ├── 05-title-escrow/   # Title and escrow docs
│       ├── 06-loan/           # Loan documents
│       ├── 07-insurance/      # Insurance quotes and policies
│       ├── 08-negotiations/   # Repair requests and credits
│       ├── 09-closing/        # Closing documents
│       └── working/           # Active analysis
├── properties/                # All property research
│   ├── [address]/             # Property-specific folders
│   └── tour-days/             # Multi-property tour documents
├── research/
│   ├── watched-properties.csv # Master property tracker
│   └── (market research files)
├── templates/                 # Reusable checklists
├── tools/                     # formulas.py: tested closing, 5-year and loan formulas
├── tests/                     # unittest suite for tools/formulas.py
├── FILE-INDEX.md              # Navigation guide
└── AGENTS.md                  # This file
```

## Property Research Protocol

1. Gate check (read gates from `buyer-profile/search-criteria.md`)
2. PITI calculation (read financial params from `buyer-profile/finances.md`, tax rates from `buyer-profile/market.md`)
3. Location/ring scoring (read rings from `buyer-profile/search-criteria.md`)
4. Risk assessment (fire, flood, coastal or flood-zone rules if any, water - check `buyer-profile/market.md`)
5. ADU feasibility (if applicable)
6. Full scorecard evaluation (read weights from `buyer-profile/scoring.md`)
7. Save analysis to `properties/[address].md`

## watched-properties.csv Columns

```csv
Address,City,Price,Beds,Baths,SqFt,Lot,Year,Ring,Status,Score,PITI,Headroom,ListedDate,ListingAgent,ImmediateCost,DeferredCost,TrueCost,Notes,Link,ZillowLink
```

**Cost Tracking:**
- **ImmediateCost**: Must-do repairs at purchase (tenting, roof, structural, safety)
- **DeferredCost**: Can wait 5-10 years (kitchen, bath, cosmetics, flooring)
- **TrueCost**: Price + ImmediateCost = actual investment needed

**Note:** Always include Zillow link when adding properties.

### Status Values
- `New` - Just added, needs research
- `Watching` - Monitoring for changes
- `Toured` - Have visited
- `TOP PICK` - Serious contender
- `Hot Listing` - Act fast
- `Need Info` - Missing critical data
- `Overpriced` - Market says no
- `Pass` - Failed gates or rejected

### Calculating DOM
Days on Market = Today - ListedDate (recalculate dynamically)
