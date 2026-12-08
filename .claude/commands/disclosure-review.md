# Disclosure Review

> Research aid, not financial, legal or tax advice. Verify with a licensed professional.

Analyze seller disclosures to identify risks, concerns, and negotiation points before making an offer.

## Configuration

**Before proceeding, read these files for buyer-specific data:**
- `buyer-profile/search-criteria.md` — Gates (HOA policy, insurability, etc.)

## Input Expected

Property address + your state's seller disclosure packet (California example: TDS, NHD, SPQ)

Example: `/disclosure-review 123 Main St - review the attached disclosures`

---

## Required Seller Disclosures

Required forms differ by state; verify for your state. The three forms below are a California example of the structure. Map each to your state's equivalent.

### Property Condition Disclosure (California example: Transfer Disclosure Statement, TDS)
Seller's knowledge of property condition. **Read carefully.**

| Section | What to Look For |
|---------|------------------|
| Structural | Foundation issues, settling, additions |
| Roof | Age, leaks, repairs |
| Plumbing | Leaks, pipe material, water heater age |
| Electrical | Panel upgrades, aluminum wiring |
| HVAC | Age, recent repairs |
| Water intrusion | Past flooding, moisture, mold |
| Pest | Termite history, treatments |
| Environmental | Asbestos, lead paint (pre-1978), mold |
| Additions/Modifications | **CRITICAL: Were they permitted?** |

**Red Flags:**
- "Unknown" or blank answers (seller avoiding disclosure?)
- Inconsistencies between the condition disclosure and listing description
- Recent repairs that might indicate ongoing issues
- "Sold as-is" language

### Natural Hazard Disclosure (California example: NHD)
Environmental and hazard risks.

| Hazard | Impact |
|--------|--------|
| Flood Zone (FEMA) | Insurance required, cost can be high |
| Fire Hazard Zone | State insurer-of-last-resort plan may be only option (California example: FAIR Plan) |
| Earthquake Fault | Disclosure only, not typically a dealbreaker |
| Seismic Hazard | Liquefaction, landslide zones |
| Dam Inundation | Rare but noted |
| Coastal or special permit zone | A special permit may be required for modifications (California example: Coastal Development Permit, CDP); verify for your state |

**Important:** Flag any fire or flood zone issues immediately — affects insurability gate per `buyer-profile/search-criteria.md`.

### Seller Property Questionnaire (California example: SPQ)
Additional seller disclosures, varies by listing.

| Question | Why It Matters |
|----------|----------------|
| Why selling? | Motivation = negotiation leverage |
| Neighbor disputes? | Could affect quality of life |
| HOA issues? | HOA status matches your HOA gate |
| Insurance claims? | Past damage, may affect future premiums |
| Permits for work? | Unpermitted work = liability |

### Preliminary Title Report
Ownership and encumbrances.

| Item | What to Look For |
|------|------------------|
| Current owner | Matches seller? |
| Liens | Mortgages, tax liens, mechanic's liens |
| Easements | Utility, access, or neighbor easements |
| CC&Rs | Check against HOA gate in `buyer-profile/search-criteria.md` |
| Encroachments | Structures crossing property lines |

---

## Review Checklist

### Gate Items (Must Pass)
- [ ] **HOA status matches your HOA gate** - Check title and seller disclosures
- [ ] **Insurable** - No uninsurable hazards disclosed
- [ ] **No major undisclosed structural issues**

### Financial Impact Items
| Item | Disclosed? | Estimated Cost | Notes |
|------|------------|----------------|-------|
| Roof age/condition | | | |
| HVAC age/condition | | | |
| Plumbing issues | | | |
| Electrical issues | | | |
| Foundation concerns | | | |
| Water intrusion history | | | |
| Pest history | | | |

### Unpermitted Work
- [ ] Any additions disclosed?
- [ ] Permits pulled for additions?
- [ ] Garage conversions?
- [ ] ADU or junior ADU?
- [ ] Bathroom/bedroom additions?

**If unpermitted work exists:**
- May affect insurance
- May need to be disclosed when you sell
- Could require retroactive permits (costly)
- Negotiate price reduction

### Environmental
- [ ] Lead paint (if pre-1978)
- [ ] Asbestos (if pre-1980)
- [ ] Mold history
- [ ] Underground storage tanks
- [ ] Contamination

### Title Issues
- [ ] Clean title?
- [ ] Easements acceptable?
- [ ] No unexpected CC&Rs?
- [ ] Liens being cleared at close?

---

## Concern Categories

### Dealbreakers (Walk Away)
- HOA status that violates your HOA gate
- Uninsurable hazard
- Major structural issues not reflected in price
- Active litigation on property
- Environmental contamination

### Major Concerns (Negotiate or Walk)
- Unpermitted major additions
- Roof at end of life (if not priced in)
- Foundation issues
- Repeated water intrusion
- Active pest infestation

### Moderate Concerns (Negotiate Credits)
- Aging systems (HVAC, water heater)
- Minor unpermitted work
- Past pest treatment
- Cosmetic issues

### Minor Concerns (Note for Later)
- Typical wear and tear
- Dated finishes
- Minor repairs needed

---

## Output: Disclosure Summary

Create a summary with:

### Property: [Address]

### Gate Check
| Gate | Status | Source |
|------|--------|--------|
| HOA status matches your HOA gate | ✅/❌ | Title report, seller disclosures |
| Insurable | ✅/❌ | Natural hazard disclosure |
| Structural OK | ✅/❌ | Condition disclosure, seller questionnaire |

### Key Findings
1. [Most important finding]
2. [Second most important]
3. [Third]

### Financial Impact
| Item | Est. Cost | Negotiation? |
|------|-----------|--------------|
| | | |

### Red Flags
-

### Questions to Ask Before Offer
1.
2.
3.

### Recommendation
- [ ] **Proceed** - Disclosures acceptable
- [ ] **Proceed with caution** - Need credits for [items]
- [ ] **More info needed** - Ask seller about [items]
- [ ] **Walk away** - Dealbreaker found: [reason]

---

## Save To

`properties/[address]-disclosures.md`
