# Escrow Tracker

> Research aid, not financial, legal or tax advice. Verify with a licensed professional.

Track critical dates, contingencies, and tasks once you're in contract.

## Configuration

**Before proceeding, read these files for buyer-specific data:**
- `buyer-profile/finances.md` — Down payment amount for closing cost calculations

## Input Expected

Property address + offer acceptance date + key terms

Example: `/escrow-tracker 123 Main St - accepted 1/25/2025, 17-day inspection, 21-day loan, 30-day close`

---

## Example Timeline (one-state example: California)

This timeline is a one-state example. Closing steps, contingency periods and who handles them differ by state; verify for your state and replace the days with the ones in your contract.

Typical residential purchase escrow in the example: 30-45 days

```
Day 0: Offer accepted
       ↓
Day 1-3: Open escrow, earnest money deposit
       ↓
Day 3-7: Order inspections
       ↓
Day 7-17: Inspection contingency period
       ↓
Day 10-14: Appraisal ordered
       ↓
Day 17-21: Loan contingency period
       ↓
Day 21-25: Final loan approval
       ↓
Day 25-28: Sign loan docs
       ↓
Day 28-30: Final walkthrough
       ↓
Day 30: CLOSE OF ESCROW / Keys!
```

---

## Escrow Details

### Property: [Address]
### Offer Price: $
### Accepted: [Date]
### Scheduled Close: [Date]

| Item | Detail |
|------|--------|
| Escrow Company | |
| Escrow Officer | |
| Escrow # | |
| Title Company | |
| Lender | |
| Loan Officer | |
| Listing Agent | |
| Buyer's Agent | |

---

## Critical Dates Tracker

### Contingencies

| Contingency | Days | Deadline | Status |
|-------------|------|----------|--------|
| Inspection | ___ | [Date] | ⬜ Pending |
| Appraisal | ___ | [Date] | ⬜ Pending |
| Loan | ___ | [Date] | ⬜ Pending |
| HOA (if any) | ___ | [Date] | N/A |

**Contingency Status:**
- ⬜ Pending - Still active
- ✅ Removed - Contingency satisfied and removed
- ⚠️ Extending - Requested extension
- ❌ Exercised - Walking away using this contingency

### Key Deadlines

| Task | Deadline | Status |
|------|----------|--------|
| Earnest money deposit | Day 3: [Date] | |
| Schedule inspections | Day 5: [Date] | |
| Complete inspections | Day 10: [Date] | |
| Request repairs/credits | Day 12: [Date] | |
| Inspection contingency removal | Day ___: [Date] | |
| Appraisal complete | Day 14: [Date] | |
| Loan contingency removal | Day ___: [Date] | |
| Final loan approval | Day 25: [Date] | |
| Sign loan docs | Day 27: [Date] | |
| Final walkthrough | Day 29: [Date] | |
| **CLOSE OF ESCROW** | Day ___: **[Date]** | |

---

## Task Checklist

### Week 1 (Days 1-7)
- [ ] Sign purchase agreement
- [ ] Deposit earnest money ($_____)
- [ ] Forward to lender (if not already)
- [ ] Order home inspection
- [ ] Order pest inspection
- [ ] Order roof inspection (if needed)
- [ ] Order sewer lateral inspection (if needed)
- [ ] Review the seller disclosure packet (California example: TDS, NHD)
- [ ] Review preliminary title report
- [ ] Set up homeowner's insurance quotes

### Week 2 (Days 8-14)
- [ ] Attend inspections
- [ ] Review inspection reports
- [ ] Create repair request list
- [ ] Submit Request for Repairs
- [ ] Negotiate credits/repairs
- [ ] Appraisal scheduled
- [ ] Provide any docs lender needs

### Week 3 (Days 15-21)
- [ ] Appraisal complete
- [ ] Review appraisal (came in at value?)
- [ ] Remove inspection contingency (if satisfied)
- [ ] Finalize insurance policy
- [ ] Loan underwriting in progress
- [ ] Remove loan contingency (if approved)

### Week 4 (Days 22-30)
- [ ] Final loan approval ("clear to close")
- [ ] Review closing disclosure (3 days before signing)
- [ ] Wire funds to escrow
- [ ] Sign loan documents
- [ ] Final walkthrough
- [ ] Confirm recording
- [ ] **GET KEYS!**

---

## Inspection Tracker

| Inspection | Scheduled | Cost | Findings |
|------------|-----------|------|----------|
| General home | | $500-700 | |
| Pest (WDI/WDO) | | $150-200 | |
| Roof | | $250-400 | |
| Sewer lateral | | $200-350 | |
| Foundation | | $300-500 | |
| HVAC | | $100-200 | |
| Pool/spa | | $150-250 | |

**Total inspection costs:** $______

---

## Financial Tracker

### Deposits & Costs

| Item | Amount | Due | Paid |
|------|--------|-----|------|
| Earnest money | $_____ | Day 3 | |
| Inspection fees | $_____ | At inspection | |
| Appraisal fee | $_____ | With lender | |
| **Closing costs** | $_____ | At close | |
| **Down payment** | $_____ | At close | |

### Funds Needed at Close

| Item | Amount |
|------|--------|
| Down payment | [from `buyer-profile/finances.md`] |
| Closing costs (est.) | $_____ |
| Prepaids (tax, insurance) | $_____ |
| Less: Earnest money credit | -$_____ |
| Less: Seller credits | -$_____ |
| **Wire amount** | **$_____** |

---

## Communication Log

| Date | Who | What | Follow-up |
|------|-----|------|-----------|
| | | | |
| | | | |

---

## Issues & Resolution

| Issue | Date | Status | Resolution |
|-------|------|--------|------------|
| | | | |

---

## Notes

### Negotiated Repairs/Credits
-

### Special Conditions
-

### Reminders
- Wire fraud is real - verify wiring instructions by phone
- Don't make large purchases or change jobs during escrow
- Don't move money around (lender tracks accounts)
- Final walkthrough: verify repairs, check all systems

---

## Save To

`offers/[address]-escrow-tracker.md`
