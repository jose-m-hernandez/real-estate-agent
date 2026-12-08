# Financing Plan

> Research aid, not financial, legal or tax advice. Verify with a licensed professional.

Create a comprehensive 5-year financial plan for a property purchase.

## Configuration

**Before proceeding, read these files for buyer-specific data:**
- `buyer-profile/finances.md` — Down payment, max PITI, income, obligations, rate, loan calculations
- `buyer-profile/market.md` — Tax rates by city, insurance estimates
- `buyer-profile/scoring.md` — DIY assessment (what buyer will/won't do)

## Input Expected

User provides:
- **Address** and **Price**
- **Known issues** (roof age, deferred maintenance, planned improvements)
- **ADU plans** (if any)

Example: `/financing-plan 1234 Main St, Anytown - $650k. Roof is 20 years old. Want to add ADU in year 2-3.`

---

## Analysis Framework

### 1. Purchase Costs (Day 0)

#### True Cost Calculation

**Read down payment from `buyer-profile/finances.md`**

```
List Price = $X
+ Immediate Repairs = $X (must-do within 90 days)
= TRUE COST = $X

Down payment = [from finances.md]
Loan amount = TRUE COST - [down payment]
```

**Immediate Repairs** (budget with purchase):
- Tenting/fumigation
- Roof replacement (if needed)
- Rotted deck/structural repairs
- Foundation issues
- Safety/code violations
- Major plumbing/electrical

**Deferred Repairs** (5-10 year horizon, track but don't add to True Cost):
- Kitchen remodel
- Bathroom updates
- Flooring
- Cosmetic updates
- Windows
- Landscaping

**Read max purchase price from `buyer-profile/finances.md`.** If TRUE COST exceeds max, flag it.

#### Closing Costs (sum of the rows; 2.5% of price is a sanity check)

| Item | Estimate |
|------|----------|
| Loan origination (0.5-1%) | Price x 0.0075 |
| Appraisal | $600-800 |
| Inspection | $500-700 |
| Title insurance | ~$2,000-3,000 |
| Escrow fees | ~$1,500-2,000 |
| Recording fees | ~$200 |
| Prepaid property tax (2-6 mo) | (Price x [tax rate] / 12) x 4 |
| Prepaid insurance (12 mo) | $1,800-2,400 |
| **Total closing estimate** | **Sum of the item rows above: show the low total and the high total** |

The closing estimate is the sum of the item rows, low and high. 2.5% of price is a sanity check on that sum, not the estimate. Run the check and print its output verbatim, including any `FLAG` line:

```
python3 tools/formulas.py closing --price <price> --row <low>,<high> --row <low>,<high> ...
```

One `--row` per item row. A single-figure row uses that figure for both low and high (`--row 200,200`). Never hand-add the rows.

#### Reserves Needed
- 3-6 months PITI in savings recommended
- Emergency fund: $10,000-20,000

#### Total Cash Needed at Close
```
Down payment + Closing costs + Reserves = Total cash needed
```

---

### 2. Monthly Costs (PITI Breakdown)

#### Loan Payment (P&I)

**Read rate from `buyer-profile/finances.md`** (default and current):
```
Loan = Price - [down payment]
Monthly P&I = standard amortization formula
```

#### Property Tax

**Read city-specific tax rate from `buyer-profile/market.md`:**
```
Annual tax = Price x [city rate]
Monthly tax = Annual / 12
```

#### Insurance

**Read insurance estimates from `buyer-profile/market.md`** based on property's risk profile.

#### HOA
Note any HOA fees.

#### Total PITI
```
PITI = P&I + Tax + Insurance + HOA
Headroom = [max PITI from finances.md] - PITI
Monthly surplus = Headroom (available for savings/maintenance)
```

---

### 3. Year 1 Costs

#### Move-In / Immediate Needs
| Item | Typical Range |
|------|---------------|
| Moving costs | $2,000-5,000 |
| Utility setup/deposits | $500-1,000 |
| Immediate repairs (safety) | Varies |
| Basic furnishings/equipment | $2,000-10,000 |
| Locks/security | $500-1,000 |

#### Ongoing Monthly
| Item | Monthly |
|------|---------|
| Utilities (electric, gas, water, trash) | $300-500 |
| Internet | $80-120 |
| Yard maintenance (if not DIY) | $150-300 |
| General maintenance reserve (1% rule) | Price x 0.01 / 12 |

---

### 4. Years 2-5 Planning

#### Scheduled Maintenance
| Item | Typical Timing | Cost Range |
|------|----------------|------------|
| HVAC service | Annual | $150-300 |
| Roof inspection | Annual | $200-400 |
| Pest inspection | Annual | $100-200 |
| Water heater flush | Annual | $100-200 |
| Exterior paint | 7-10 years | $5,000-15,000 |
| Roof replacement | 20-30 years | $15,000-30,000 |
| HVAC replacement | 15-20 years | $8,000-15,000 |
| Water heater | 10-15 years | $1,500-3,000 |

#### Sweat Equity Projects

**Read DIY assessment from `buyer-profile/scoring.md`** to determine which projects the buyer can handle vs. hire out.

#### Major Capital Projects
If ADU planned:
| Phase | Timing | Cost Range |
|-------|--------|------------|
| Planning/permits | 6-12 months | $5,000-15,000 |
| Construction | 12-18 months | $150,000-250,000 |
| Total ADU | | $150,000-265,000 |

---

### 5. ADU Income Offset (if applicable)

**Read ADU rent estimates from `buyer-profile/finances.md` and `buyer-profile/market.md`:**

#### Net PITI After ADU
```
Gross rent = [from market.md estimate]
Net rent ([offset %] from finances.md) = [calculated]
Net PITI = PITI - Net rent
New headroom = [max PITI] - Net PITI
```

---

### 6. 5-Year Cash Flow Summary

Create year-by-year projection using parameters from finances.md. Any multi-year total comes from `python3 tools/formulas.py`; growth and income inputs are user-supplied estimates and must be labelled as such.

**5-year total cost:** run the tested formula and print its terms verbatim. Never hand-compute it.

```
python3 tools/formulas.py fiveyear --price <price> --closing <closing> --repairs <immediate repairs> --payment <monthly P&I> --tax <monthly tax> --insurance <monthly insurance> [--hoa <monthly HOA>]
```

Label the result: "cash out the door over 60 months; no appreciation, principal credit or investment return."

---

### 7. Affordability Check

#### Monthly Budget Test

**Read all values from `buyer-profile/finances.md`:**
```
Income: [net monthly income]
- [Fixed obligation 1]: [amount]
- [Fixed obligation 2]: [amount]
- PITI: [calculated]
- Utilities: ~$400
- Maintenance reserve: [calculated]
= Remaining monthly surplus

Required buffer: [from finances.md]
Actual buffer: [calculated]
Status: OK / Tight / Over budget
```

---

### 8. Risk Scenarios

#### Interest Rate Sensitivity
Calculate PITI at several rate points around the default rate.

#### Major Repair Scenario
If unexpected major repair needed in Year 1-2, can the buyer absorb it?

#### Income Disruption
If income lost for 3-6 months: monthly burn rate, months of runway, options.

---

## Output Format

### Financing Plan: [Address]

**Purchase Price:** $X
**Loan Amount:** $X
**Interest Rate:** X%

#### Executive Summary
- **List Price:** $X
- **Immediate Repairs:** $X
- **TRUE COST:** $X (Price + Immediate)
- **Deferred Repairs (5-10yr):** $X
- Total cash needed at close: $X
- Monthly PITI: $X
- Monthly headroom: $X
- 5-year total cost: $X (from `python3 tools/formulas.py fiveyear ...`; cash out the door over 60 months; no appreciation, principal credit or investment return)
- Verdict: Affordable / Stretching / Over capacity

#### Detailed Tables
[Include all calculations from above]

#### Recommendations
- Negotiation targets (seller credits, price reduction)
- Timing considerations
- Risk mitigation steps
- ADU timeline if applicable

---

## LLPA Adjustments

**Reference:** `research/LLPA Matrix FINAL*.pdf` (if available)

Loan Level Price Adjustments affect the actual rate based on credit score, LTV ratio, property type, and loan purpose. Check the LLPA matrix for exact adjustments when calculating final rate.

---

## Quick Formulas

**Monthly P&I** (30yr fixed):
```
M = P x [r(1+r)^n] / [(1+r)^n - 1]
where P = loan, r = monthly rate, n = 360
```

**Closing costs:** ~2.5% of price is a sanity check only; the total is the sum of the rows
**Annual maintenance:** ~1% of price
