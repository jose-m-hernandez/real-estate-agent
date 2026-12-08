# Compare Properties

> Research aid, not financial, legal or tax advice. Verify with a licensed professional.

Side-by-side comparison of 2-3 properties the buyer is considering.

## Configuration

**Before proceeding, read these files for buyer-specific data:**
- `buyer-profile/finances.md` — Down payment, max PITI, rate for PITI calculations
- `buyer-profile/search-criteria.md` — Location rings, gates, anchor point
- `buyer-profile/scoring.md` — Scorecard weights, verdicts, DIY assessment
- `buyer-profile/market.md` — Tax rates by city for PITI calculations

## Input Expected

List of properties to compare (already researched, or provide addresses/prices).

Example: `/compare-properties Main St vs Oak Ave vs [new property]`

---

## Comparison Framework

### 1. Basic Details

| Factor | Property A | Property B | Property C |
|--------|------------|------------|------------|
| Address | | | |
| Price | | | |
| Beds/Baths | | | |
| Square Feet | | | |
| Lot Size | | | |
| Year Built | | | |
| $/SF | | | |

### 2. Financial Comparison

| Factor | Property A | Property B | Property C |
|--------|------------|------------|------------|
| Price | | | |
| Loan Amount | | | |
| Monthly P&I | | | |
| Property Tax | | | |
| Insurance (est) | | | |
| **PITI** | | | |
| **Headroom** | | | |
| ADU Potential | | | |
| Net PITI (w/ ADU) | | | |

### 3. Location Comparison

| Factor | Property A | Property B | Property C |
|--------|------------|------------|------------|
| Ring | | | |
| Drive to your anchor point | | | |
| Neighborhood | | | |
| Walkability | | | |
| Household safety | | | |

### 4. Scorecard Comparison

| Factor | Weight | Prop A | Prop B | Prop C |
|--------|--------|--------|--------|--------|
| **A: Household & Location** | **35%** | | | |
| Proximity to your anchor (school, work) | 20% | | | |
| Drive predictability | 5% | | | |
| Household independence | 5% | | | |
| Community continuity | 5% | | | |
| **B: Financial Risk** | **30%** | | | |
| HOA vs your HOA gate | 10% | | | |
| Structural integrity | 8% | | | |
| Roof quality | 7% | | | |
| Insurance feasibility | 5% | | | |
| **C: Livability** | **35%** | | | |
| House SF | 12% | | | |
| Lot/outdoor | 12% | | | |
| Bonus room | 4% | | | |
| Storage/garage | 4% | | | |
| Pet suitability | 3% | | | |
| **Optional bonus (views, walkability, etc.), added after, 0-5 points** | | | | |
| Views / outdoor amenities | up to 5 pts | | | |
| **TOTAL SCORE** | | | | |
| **Verdict** | | | | |

Each factor contributes weight% x score / 10 (score 0-10). Ten on every factor = 100. Optional bonus points are added after and the total is capped at 100.

**Verdict bands (buyer-set).** Read the band table from `buyer-profile/scoring.md`. If the file or its band table is missing, empty or unreadable, do NOT print a verdict and do NOT fall back to any default: print `No verdict: verdict bands not found in buyer-profile/scoring.md` and stop at the score. When a verdict is printed, print the full band table you used (every band and its range) once, directly beside the Verdict row, then fill each property's verdict word from the band its total score falls in.

### 5. Pros & Cons

**Property A: [Address]**
| Pros | Cons |
|------|------|
| | |

**Property B: [Address]**
| Pros | Cons |
|------|------|
| | |

**Property C: [Address]**
| Pros | Cons |
|------|------|
| | |

### 6. Risk Comparison

| Risk Factor | Property A | Property B | Property C |
|-------------|------------|------------|------------|
| Fire Zone | | | |
| Flood Zone | | | |
| Insurance Issues | | | |
| Roof Concern | | | |
| Foundation | | | |
| Deferred Maint | | | |
| Coastal or special permit zone (if any) | | | |

### 7. 5-Year Cost Comparison

Fill the 5-Year Total from `python3 tools/formulas.py fiveyear ...` (see `/financing-plan`); never hand-compute it. Maintenance, capital project and ADU income rows are user-supplied estimates and are labelled as such.

| Cost | Property A | Property B | Property C |
|------|------------|------------|------------|
| Purchase (down + close) | | | |
| Year 1 PITI | | | |
| Year 1 Other | | | |
| Years 2-5 PITI | | | |
| Est. Maintenance | | | |
| Capital Projects | | | |
| **5-Year Total** | | | |
| ADU Income (if any) | | | |
| **Net 5-Year Cost** | | | |

---

## Decision Matrix

### Must-Haves Check
| Requirement | Prop A | Prop B | Prop C |
|-------------|--------|--------|--------|
| Gate 1 (from config) | ✅/❌ | ✅/❌ | ✅/❌ |
| Gate 2 (from config) | ✅/❌ | ✅/❌ | ✅/❌ |
| Insurable | ✅/❌ | ✅/❌ | ✅/❌ |
| Within PITI | ✅/❌ | ✅/❌ | ✅/❌ |

### Ranking

**By Score:**
1.
2.
3.

**By Value (Score per $100k):**
1.
2.
3.

**By Monthly Cost:**
1.
2.
3.

**By ADU Potential:**
1.
2.
3.

---

## Recommendation

### Best Overall: [Property]
**Why:**

### Best Value: [Property]
**Why:**

### Best for ADU Strategy: [Property]
**Why:**

### Watch Out For: [Property]
**Why:**

---

## Questions to Resolve

Before deciding:
- [ ] [Question about Property A]
- [ ] [Question about Property B]
- [ ] [Question about Property C]
