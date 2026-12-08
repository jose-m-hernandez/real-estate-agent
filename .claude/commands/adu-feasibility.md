# ADU Feasibility

> Research aid, not financial, legal or tax advice. Verify with a licensed professional.

Deep analysis of ADU (Accessory Dwelling Unit) potential for a specific property.

## Configuration

**Before proceeding, read these files for buyer-specific data:**
- `buyer-profile/finances.md` — Max PITI, ADU offset formula, down payment
- `buyer-profile/market.md` — Local ADU rental rates, zoning considerations, permit requirements
- `buyer-profile/scoring.md` — DIY assessment

## Input Expected

Property address with lot details.

Example: `/adu-feasibility 123 Main St, Anytown - 0.10 acre lot, SFR`

---

## ADU Strategy

**Read ADU offset formula and target rents from `buyer-profile/finances.md` and `buyer-profile/market.md`.**

**Goal:** Offset PITI with rental income
**Formula:** Net PITI = PITI - (Offset % × ADU Rent)
**Target ADU rent:** Per `buyer-profile/market.md` rental estimates
**Budget impact:** ADU can expand affordable purchase price — calculate using max PITI from `buyer-profile/finances.md`

---

## Property Information

### Subject Property
| Factor | Value |
|--------|-------|
| Address | |
| Lot Size | acres / SF |
| Existing House SF | |
| Existing Bedrooms | |
| Year Built | |
| Zoning | |
| Jurisdiction | |

---

## Step 1: Zoning & Regulations Check

### Jurisdiction Rules

**Search:** `[city] ADU ordinance requirements`

| Requirement | City Rule | This Property |
|-------------|-----------|---------------|
| Minimum lot size | | ✅/❌ |
| Max ADU size | | |
| Setbacks (rear) | | |
| Setbacks (side) | | |
| Height limit | | |
| Parking required | | |
| Owner occupancy req | | |
| Short-term rental allowed | | |

### Your State's ADU and Lot-Split Laws
- Check whether state law overrides local restrictions on ADUs, junior ADUs and lot splits
- Verify for your state; do not rely on a general summary
- (California example: state laws such as SB 9 and AB 2221 limit some local restrictions. Verify current text.)

### Coastal or Special Permit Zone Considerations (if any)

**Is the property in a coastal or other special permit zone?**
- [ ] Yes - an additional permit is likely required (California example: Coastal Development Permit, CDP)
- [ ] No - Standard city/county permit process

**If yes:**
- Additional permit layer may add months
- Height restrictions may be stricter
- View corridor requirements may apply
- Habitat considerations may apply
- Setbacks from bluffs/water may apply

**Search:** `[state] coastal permit ADU [city]` (California example: `California Coastal Commission ADU [city]`)

---

## Step 2: Physical Feasibility

### Lot Analysis

**Available Space:**
```
Total lot size: _______ SF
Existing house footprint: _______ SF
Existing garage/structures: _______ SF
Required setbacks: _______ SF
Unusable area (slope, easements): _______ SF
= Available for ADU: _______ SF
```

### Setback Diagram

```
+----------------------------------+
|            STREET                |
+----------------------------------+
|     Front setback: ___ ft        |
|  +------------------------+      |
|  |                        |      |
|  |   EXISTING HOUSE       |      |
|  |                        |      |
|  +------------------------+      |
|                                  |
|  Side: ___ ft        Side: ___ft |
|                                  |
|  +------------+                  |
|  | POTENTIAL  |                  |
|  | ADU SITE   |                  |
|  +------------+                  |
|                                  |
|     Rear setback: ___ ft         |
+----------------------------------+
|           REAR PROPERTY LINE     |
+----------------------------------+
```

### ADU Type Options

**Detached ADU**
- [ ] Space available for detached unit
- Max footprint: _______ SF
- Max height: _______ ft
- Pros: Better rent, privacy, flexibility
- Cons: Higher cost, more permitting

**Attached ADU**
- [ ] Can expand existing structure
- Max addition: _______ SF
- Pros: Lower cost, shared utilities
- Cons: Less privacy, lower rent potential

**Garage Conversion**
- [ ] Existing garage can convert
- Garage size: _______ SF
- Pros: Lowest cost, existing structure
- Cons: Lose parking, may need upgrades

**Junior ADU (JADU; a California example term, check whether your state has an equivalent)**
- [ ] Can carve out from existing house
- Max size: 500 SF
- Must share entrance or have internal connection
- Pros: Cheapest, fastest
- Cons: Small, less privacy, lower rent

**Recommended ADU Type:** _______________

---

## Step 3: Utility Connections

### Existing Utilities
| Utility | Current Status | ADU Connection |
|---------|----------------|----------------|
| Water | Municipal / Well | Tap fee: $_______ |
| Sewer | Municipal / Septic | Connection: $_______ |
| Electric | | Subpanel: $_______ |
| Gas | | Extension: $_______ |
| Internet | | |

### Septic Considerations (if applicable)
- Existing septic capacity: _____ bedrooms
- ADU adds: _____ bedrooms equivalent
- Septic upgrade needed: Yes / No
- Upgrade cost: $_______

---

## Step 4: Cost Estimation

### Detached ADU (New Construction)
| Item | Low | Mid | High |
|------|-----|-----|------|
| Plans & permits | $8,000 | $15,000 | $25,000 |
| Site prep | $5,000 | $10,000 | $20,000 |
| Foundation | $10,000 | $15,000 | $25,000 |
| Framing & exterior | $30,000 | $50,000 | $75,000 |
| Roofing | $5,000 | $10,000 | $15,000 |
| Plumbing | $10,000 | $15,000 | $25,000 |
| Electrical | $8,000 | $12,000 | $20,000 |
| HVAC | $5,000 | $10,000 | $15,000 |
| Interior finish | $20,000 | $35,000 | $50,000 |
| Kitchen/bath | $15,000 | $25,000 | $40,000 |
| Utility connections | $5,000 | $10,000 | $20,000 |
| Contingency (15%) | $18,000 | $31,000 | $50,000 |
| **Total** | **$139,000** | **$238,000** | **$380,000** |

### Garage Conversion
| Item | Low | Mid | High |
|------|-----|-----|------|
| Plans & permits | $3,000 | $6,000 | $10,000 |
| Structural modifications | $5,000 | $10,000 | $20,000 |
| Insulation & drywall | $5,000 | $8,000 | $12,000 |
| Plumbing (new) | $8,000 | $12,000 | $18,000 |
| Electrical upgrade | $5,000 | $8,000 | $12,000 |
| HVAC | $3,000 | $6,000 | $10,000 |
| Kitchen/bath | $15,000 | $25,000 | $40,000 |
| Flooring & finish | $5,000 | $10,000 | $15,000 |
| Contingency (15%) | $7,500 | $13,000 | $21,000 |
| **Total** | **$56,500** | **$98,000** | **$158,000** |

### This Property Estimate
| ADU Type | Estimated Cost |
|----------|----------------|
| Detached (___ SF) | $_______ |
| Attached (___ SF) | $_______ |
| Garage conversion | $_______ |
| Junior ADU (California example term) | $_______ |

**Recommended option:** _______________
**Estimated cost:** $_______

---

## Step 5: Income Projection

### Rental Market Analysis

**Search:** `[city] 1 bedroom rental` or `[city] studio rental`

| Comp | Type | Size | Rent | Notes |
|------|------|------|------|-------|
| | | | $_______ | |
| | | | $_______ | |
| | | | $_______ | |
| **Average** | | | $_______ | |

### Projected ADU Rent
| Scenario | Monthly Rent |
|----------|--------------|
| Conservative | $_______ |
| Expected | $_______ |
| Optimistic | $_______ |

### Net Income After Expenses
| Item | Monthly |
|------|---------|
| Gross rent | $_______ |
| Vacancy (5%) | -$_______ |
| Maintenance (5%) | -$_______ |
| Utilities (if included) | -$_______ |
| Property mgmt (0-10%) | -$_______ |
| **Net operating income** | $_______ |

### PITI Offset Calculation
Using offset percentage from `buyer-profile/finances.md`:
```
Expected rent: $_______
Offset ([X]%): $_______ × [offset %] = $_______
```

---

## Step 6: Financial Analysis

### ROI Calculation

**Simple ROI:**
```
Annual net income: $_______ × 12 = $_______
Total ADU cost: $_______
Simple ROI: _______% per year
Payback period: _______ years
```

### Impact on Property Affordability

**Without ADU:**
| Item | Amount |
|------|--------|
| Max purchase price | [from `buyer-profile/finances.md`] |
| At max PITI | [max PITI from config] |

**With ADU (after stabilized):**
| Item | Amount |
|------|--------|
| ADU income offset | $_______ |
| Effective max PITI | [max PITI] + $_______ = $_______ |
| New max purchase price | ~$_______ |

### Cash Flow Impact

**Year 1-2 (Construction):**
- ADU income: $0
- ADU cost: $_______ (if financing, monthly payment)

**Year 3+ (Stabilized):**
- Gross rent: $_______/month
- Net PITI after offset: $_______/month
- Monthly savings vs. no ADU: $_______

---

## Step 7: Timeline

### Permitting Timeline
| Phase | Duration | Notes |
|-------|----------|-------|
| Plans & design | 1-3 months | |
| City/County review | 2-4 months | |
| Coastal or special permit review (if applicable; California example: Coastal Commission) | verify for your area | |
| Utility coordination | 1-2 months | |
| **Total permitting** | **___-___ months** | |

### Construction Timeline
| Phase | Duration |
|-------|----------|
| Site prep | 1-2 weeks |
| Foundation | 2-4 weeks |
| Framing | 2-4 weeks |
| Mechanical/electrical | 3-4 weeks |
| Interior finish | 4-6 weeks |
| Final inspections | 1-2 weeks |
| **Total construction** | **4-6 months** |

### Total Timeline to Income
```
Permitting: ___ months
Construction: ___ months
Lease-up: 1 month
= First rent check: ___ months from start
```

---

## Step 8: Financing Options

### How to Pay for ADU

**Option 1: Cash**
- Pros: No interest, simple
- Cons: Depletes reserves
- Buyer's situation: [Available / Not available]

**Option 2: HELOC (after purchase)**
- Wait 6-12 months to build equity
- Borrow against home equity
- Variable rate, interest-only option
- Estimated available: $_______

**Option 3: Cash-Out Refinance**
- Refinance primary mortgage
- Pull out equity for ADU
- May lose current rate

**Option 4: Construction Loan**
- Purpose-built for ADU
- Converts to permanent financing
- Higher rates, more complex

**Option 5: Renovation Loan (203k, HomeStyle)**
- Include ADU in purchase financing
- Must be planned at purchase
- More paperwork

**Recommended financing:** _______________

---

## Step 9: Risks & Considerations

### Risks
| Risk | Likelihood | Mitigation |
|------|------------|------------|
| Cost overruns | Medium | 15-20% contingency |
| Permit delays | Medium-High | Start early, hire pro |
| Rental vacancy | Low | Desirable location |
| Rent below projection | Low | Conservative estimate |
| Special permit issues (if applicable; California example: Coastal Commission) | High (if applicable) | Pre-application meeting |
| Neighbor opposition | Low-Medium | Good design, communication |

### Other Considerations
- [ ] Will ADU affect primary home privacy?
- [ ] Parking for tenant?
- [ ] Tenant screening plan?
- [ ] Self-manage or property manager?
- [ ] Long-term vs. short-term rental strategy?

---

## ADU Feasibility Verdict

### For This Property

| Factor | Rating | Notes |
|--------|--------|-------|
| Physical space | ✅/⚠️/❌ | |
| Zoning allows | ✅/⚠️/❌ | |
| Special permit zone impact (if any; California example: Coastal Zone) | ✅/⚠️/❌ | |
| Financial ROI | ✅/⚠️/❌ | |
| Timeline acceptable | ✅/⚠️/❌ | |

### Overall ADU Feasibility: [ ] Strong / [ ] Moderate / [ ] Weak / [ ] Not Feasible

### Recommendation:

**If Strong:** Property gains significant value from ADU potential. Factor into offer.

**If Moderate:** ADU possible but challenges exist. Don't pay premium for potential.

**If Weak/Not Feasible:** Evaluate property on its own merits without ADU income.

---

## Summary

| Metric | Value |
|--------|-------|
| ADU Type Recommended | |
| Estimated Cost | $_______ |
| Expected Monthly Rent | $_______ |
| PITI Offset (75%) | $_______ |
| Timeline to Income | ___ months |
| Simple ROI | ___% |
| Payback Period | ___ years |

### Impact on This Property's Value to Buyer:
