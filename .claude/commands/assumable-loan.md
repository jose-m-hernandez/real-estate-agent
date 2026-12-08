# Assumable Loan Analysis

> Research aid, not financial, legal or tax advice. Verify with a licensed professional.

Analyze properties with assumable VA, FHA, or USDA loans and compare to conventional financing.

## Configuration

**Before proceeding, read these files for buyer-specific data:**
- `buyer-profile/finances.md` — Down payment, max PITI, interest rate for conventional comparison
- `buyer-profile/family.md` — Output preferences (plain English summary for partner)

## Invocation

`/assumable-loan [address] - [price], [loan details]`

Example: `/assumable-loan 456 Oak Ave, Anytown - $650k, VA loan 4.00% $390k balance`

---

## Why This Matters

Assumable loans let you take over the seller's existing mortgage at their original interest rate. In a high-rate environment (6%+), assuming a 4.00% loan can save hundreds of thousands in interest and result in significantly more wealth over time.

**Key Insight**: You don't need to be a veteran to assume a VA loan.

---

## Input Required

| Field | Required | Example |
|-------|----------|---------|
| Address | Yes | 456 Oak Ave, Anytown |
| Asking Price | Yes | $650,000 |
| Loan Type | Yes | VA, FHA, or USDA |
| Interest Rate | Yes | 4.00% |
| Remaining Balance | Yes | $390,000 |
| Remaining Term | If known | 27 years |
| Assumption Requirements | If known | Full price, as-is |

---

## Analysis Framework

### 1. Basic Loan Comparison

#### Assumable Loan Scenario
```
Purchase Price:      $[price]
Assumed Loan:        $[balance]
Cash to Close:       $[price - balance]
Buyer's Available:   $[down payment from finances.md]
Cash Retained:       $[down payment - (price - balance)]
```

#### Conventional Scenario
```
Purchase Price:      $[price]
Down Payment:        $[from finances.md]
Loan Amount:         $[price - down payment]
Interest Rate:       [rate from finances.md]
Term:                30 years
Cash Retained:       $0
```

### 2. Monthly Payment Comparison

| Component | Assumable | Conventional |
|-----------|-----------|--------------|
| Principal & Interest | | |
| Property Tax (use city rate) | | |
| Insurance | | |
| **Total PITI** | | |

### 3. Investment Income from Retained Cash

With assumable loans, you often put less cash down and can invest the difference.

| Investment Type | Return | Monthly Income |
|-----------------|--------|----------------|
| High-Yield Savings | 4.5% | Cash × 0.045 / 12 |
| Treasury/Money Market | 5.0% | Cash × 0.05 / 12 |
| Index Funds (long-term avg) | 7.0% | Cash × 0.07 / 12 |

**Net Monthly Cost** = PITI - Investment Income

### 4. Long-Term Wealth Comparison

#### Tested columns (5 and 10 years)

Run the tested formula for each loan (assumable, conventional) and print its tested block verbatim. Never hand-compute these figures.

```
python3 tools/formulas.py loan --principal <loan> --rate-pct <rate> --years <remaining term> --cash-available <down payment from finances.md> --cash-to-close <cash to close>
```

The tested block counts only cash paid and balances. Fill the tables from it:

##### 5-Year Analysis
| Metric | Assumable | Conventional |
|--------|-----------|--------------|
| Payments Made | | |
| Total Paid (P&I) | | |
| Principal Paid Down | | |
| Interest Paid | | |
| Loan Balance | | |
| Cash Retained | | |

##### 10-Year Analysis
| Metric | Assumable | Conventional |
|--------|-----------|--------------|
| Payments Made | | |
| Total Paid (P&I) | | |
| Principal Paid Down | | |
| Interest Paid | | |
| Loan Balance | | |
| Cash Retained | | |

If the remaining term is shorter than a horizon, the tool caps at the term and says so; print that line.

#### Assumptions, not tested

Nothing under this heading is computed by tested code unless the tool prints it, and each figure names its rate. Pass the rates to the tool (`--invest-rate-pct`, `--home-value`, `--appreciation-pct`) so it prints them under its own `Assumptions, not tested` block; never let them change a tested figure above.

Assume 3% annual home appreciation, and investment returns of 4.5%, 5.0% and 7.0% a year (the named rates in section 3):

| Metric | Assumable | Conventional |
|--------|-----------|--------------|
| Investment Gains (rate named) | | |
| Home Value (Year 10, appreciation rate named) | | |
| Total PITI Paid (not tested: tested P&I from the tool + tax and insurance from the buyer's inputs; definition not settled) | | |
| Net Housing Cost (not tested: definition not settled; inputs: Total PITI Paid, Principal Paid Down from the tool) | | |
| Home Equity | | |
| Cash/Investments | | |
| **Total Net Worth** | | |

### 5. Total Interest Paid Over Life of Loan

| Scenario | Total Interest |
|----------|---------------|
| Assumable (at lower rate) | |
| Conventional (at market rate) | |
| **Savings** | |

---

## VA Assumption Specifics

### Requirements
1. **Buyer qualification**: Must meet lender's credit/income standards
2. **Assumption fee**: Typically 0.5% of loan balance
3. **Processing time**: 60-120 days (longer than conventional close)
4. **Seller's entitlement**: Stays tied up until loan paid off (seller concern)

### Common Terms for VA Assumptions
- Full price offer (no negotiating)
- As-is condition (no repair credits)
- Longer escrow (90-120 days)
- Seller's lender must approve buyer

### Questions to Ask
1. What bank services the loan?
2. What are their assumption requirements?
3. Is the 120-day timeline firm?
4. What's the seller's flexibility on timeline?
5. Does seller understand their VA entitlement stays tied up?

---

## FHA Assumption Specifics

- Loans originated after Dec 1989 require lender qualification
- Easier to assume than VA for creditworthy buyers
- Similar timeline considerations

---

## Risk Analysis

### Assumable Loan Risks
| Risk | Mitigation |
|------|------------|
| Long close (120 days) | Build timeline flexibility, may need bridge housing |
| Full price required | Verify property is fairly priced via comps |
| As-is condition | Get inspection before committing |
| Bank approval required | Get pre-qualified early |
| Cash gap larger than expected | Verify exact payoff amount |

### Conventional Risks
| Risk | Mitigation |
|------|------------|
| Higher rate | Lock quickly if rates rising |
| No cash reserves | Would need to rebuild emergency fund |
| Higher monthly payment | Budget carefully |

---

## Refinancing Considerations

### Can You Refinance an Assumed Loan?

**If NOT a veteran:**
- Can assume any VA loan (anyone can)
- Cannot use VA refinance programs (IRRRL)
- Would refinance into conventional
- Full underwriting, appraisal, closing costs (2-3%)

**If you ARE a veteran:**
- Could use VA streamline refinance (IRRRL)
- Easier process, less paperwork

### When Would Refinancing Make Sense?
1. Rates drop below your assumed rate (unlikely if you assumed 4.00%)
2. Cash-out for ADU/renovations
3. Change loan term (15-year for faster payoff)

---

## Tax Implications

### Mortgage Interest Deduction
Conventional has larger loan = more interest deduction. But you pay more interest to get it = net loss.

### Investment Income
- HYSA interest: Ordinary income tax rate
- Long-term capital gains: 15% (lower than income)
- Qualified dividends: 15%
- Tax-advantaged accounts: Tax-deferred or tax-free

---

## Output Format

### Assumable Loan Analysis: [Address]

**Property:** [Address]
**Asking Price:** $X
**Assumable Loan:** [Type] at [Rate]% with $X balance

#### Executive Summary
[2-3 sentences on whether assumption makes sense]

#### Key Numbers
| Metric | Assumable | Conventional | Difference |
|--------|-----------|--------------|------------|
| Cash to Close | | | |
| Cash Retained | | | |
| Monthly PITI | | | |
| Net Monthly (after investment income) | | | |
| 10-Year Net Worth (assumption, not tested) | | | |
| Total Interest Saved | | | |

#### Recommendation
[Clear recommendation with rationale]

#### Trade-offs to Accept
- [List what you give up with assumption]

#### Action Items
- [ ] [Next steps if pursuing]

#### Plain English Summary (for partner)
[Simple explanation without jargon, use analogies]

---

## Quick Reference Formulas

**Monthly P&I** (standard amortization):
```
M = P × [r(1+r)^n] / [(1+r)^n - 1]
where P = loan, r = monthly rate, n = months
```

**Example P&I (invented loans; half-up to cents, computed by `tools/formulas.py`):**

Each figure is the `Monthly payment:` line of `python3 tools/formulas.py loan --principal <P> --rate-pct <R> --years <Y>`.

| Loan | Rate | Years | Monthly P&I |
|---|---|---|---|
| 240,000 | 5% | 30 | 1,288.37 |
| 360,000 | 5% | 30 | 1,932.56 |
| 480,000 | 5% | 30 | 2,576.74 |
| 240,000 | 7% | 30 | 1,596.73 |
| 360,000 | 7% | 30 | 2,395.09 |
| 480,000 | 7% | 30 | 3,193.45 |
| 360,000 | 5% | 15 | 2,846.86 |

**Investment Income (monthly, invented example):**
```
Monthly = Principal × Annual Rate / 12
$180,000 × 4% / 12 = $600.00/mo
```
