# Research Property

> Research aid, not financial, legal or tax advice. Verify with a licensed professional.

Research a specific property for the buyer's home purchase.

## Configuration

**Before proceeding, read these files for buyer-specific data:**
- `buyer-profile/finances.md` — Down payment, max PITI, rate, loan calculations
- `buyer-profile/search-criteria.md` — Property gates, location rings, red flags
- `buyer-profile/scoring.md` — Scorecard weights, verdicts, DIY assessment
- `buyer-profile/market.md` — Tax rates by city, insurance estimates, risk factors
- `buyer-profile/family.md` — Family priorities and evaluation lens

## Input Expected

User provides: **Address** and **Listing Price**

Example: `1234 Main St, Anytown, ST 00000 - $650,000`

---

## Research Steps

### 1. Property Details
Search for and extract:
- Beds / Baths / Square footage
- Lot size (acres)
- Year built
- Property tax (annual)
- Garage / parking
- HOA fees (if any)
- Days on market
- Listing agent / MLS #

**Search queries:**
```
"[address]" beds baths sqft listing
"[address]" property tax [county]
"[address]" zillow redfin realtor
```

### 2. Gate Check

**Read gates from `buyer-profile/search-criteria.md`** and check each:

| Gate | Check | Result |
|------|-------|--------|
| (from config) | Verify | Pass/Fail/Verify |

**If any gate fails -> STOP and report rejection**

### 3. PITI Calculation

**Read financial parameters from `buyer-profile/finances.md`:**
- Down payment amount
- Interest rate
- Max PITI

**Read tax rate for this city from `buyer-profile/market.md`**

Calculate:
```
Loan = Price - [down payment]
P&I = monthly payment at [rate]
Tax = (Price x [city tax rate]) / 12
Insurance = [estimate from market.md]
PITI = P&I + Tax + Insurance + HOA
Headroom = [max PITI] - PITI
```

### 4. Location Analysis

**Read ring definitions from `buyer-profile/search-criteria.md`:**
- Determine which ring this property falls in
- Get the score for that ring
- Estimate drive time to anchor location

### 5. Risk Assessment

**Read risk factors from `buyer-profile/market.md`:**

**Fire Zone:**
- Check fire hazard severity zone maps
- Note if high-risk insurance may be needed

**Flood Zone:**
- Check FEMA flood maps
- Flag areas noted in market.md

**Coastal or Flood-Zone Rules (if any) and Zoning:**
- If applicable per market.md, check permit requirements
- Note any permit implications for future work

**Water:**
- Check water source and any restrictions noted in market.md

### 6. Condition Assessment & Repair Costs

Note from listing or records:
- Year built -> age
- Roof age/condition (**check DIY assessment in `buyer-profile/scoring.md`**)
- Foundation concerns
- Major systems (HVAC, electrical, plumbing)
- Recent updates/renovations

#### Immediate Repairs (budget with purchase)
| Item | Est. Cost | Source |
|------|-----------|--------|
| Tenting/fumigation | | |
| Roof replacement | | |
| Deck/structural | | |
| Foundation | | |
| Other safety | | |
| **Total Immediate** | | |

#### Deferred Repairs (5-10 year horizon)
| Item | Est. Cost | Priority |
|------|-----------|----------|
| Kitchen | | |
| Bathrooms | | |
| Flooring | | |
| Windows | | |
| Cosmetic | | |
| **Total Deferred** | | |

#### True Cost
```
List Price:        $X
+ Immediate:       $X
= TRUE COST:       $X
```

### 7. ADU Potential

Evaluate lot:
- Lot size (0.15+ acres better for ADU)
- Existing structures
- Setback room
- Zoning/permit impact on ADU

**Read ADU rent estimates from `buyer-profile/finances.md` and `buyer-profile/market.md`:**
- If ADU viable, estimate rental income
- Calculate Net PITI using ADU offset formula from finances.md

### 8. Lifestyle & Location

Research and include:

**Walk Score & Accessibility:**
- Search: `Walk Score [address]`

**Anchor Commute:**
- Distance/time to your anchor point (school, work, etc.) from `buyer-profile/search-criteria.md`
- Distance/time to any secondary locations

**Outdoor Recreation (within 15 min):**
- Nearest trails, bike routes, parks, outdoor access

**Nearby Amenities:**
- Grocery, gas, parks/playgrounds

### 9. Scorecard

**Read scorecard weights from `buyer-profile/scoring.md`** and score each factor.

Score each category per the weights and scoring guides defined in the config.

**Total Score:** Each factor contributes weight% x score / 10 (score 0-10). Ten on every factor = 100. Optional bonus points are added after and the total is capped at 100.

### 10. Verdict

**Verdict bands (buyer-set).** Read the band table from `buyer-profile/scoring.md`. If the file or its band table is missing, empty or unreadable, do NOT print a verdict and do NOT fall back to any default: print `No verdict: verdict bands not found in buyer-profile/scoring.md` and stop at the score. When a verdict is printed, print the full band table you used (every band and its range) directly beside it, then the verdict word that the total score falls in.

Print the verdict band exactly as defined in scoring.md.

---

## Output Format

Save analysis to: `properties/[address-slug].md`

Include:
1. Basic details table
2. PITI calculation with headroom
3. Gate check results
4. Full scorecard with scores
5. Key concerns (bulleted)
6. Key strengths (bulleted)
7. Questions for agent (checklist)
8. Clear verdict with reasoning
9. Next steps (checklist)

Also update: `research/watched-properties.csv`
- **Include Zillow link** in ZillowLink column
