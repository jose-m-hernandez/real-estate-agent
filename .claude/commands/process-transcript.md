# Process Transcript

> Research aid, not financial, legal or tax advice. Verify with a licensed professional.

Extract actionable intel from tour recordings, agent conversations, and lender calls.

## Configuration

**Before proceeding, read these files for buyer-specific data:**
- `buyer-profile/family.md` — Household member names for speaker identification

## Invocation

`/process-transcript [file path or paste transcript]`

Example: `/process-transcript properties/tour-days/YYYY-MM-DD tour transcript.txt`

---

## What This Skill Does

1. Identifies all properties discussed
2. Extracts key intel per property
3. Captures agent contact information
4. Notes seller situations and motivations
5. Flags action items and deadlines
6. Identifies market intelligence

---

## Extraction Framework

### Per Property Mentioned

For each property in the transcript, extract:

| Field | What to Look For |
|-------|------------------|
| **Address** | Street name, city |
| **Price** | Listed price, price changes mentioned |
| **Key Facts** | Beds, baths, SF, lot, year built |
| **Condition** | Inspection findings, repairs needed, age of systems |
| **Seller Situation** | Divorce, relocation, estate, financial stress |
| **Motivation** | Timeline pressure, flexibility on price/terms |
| **Agent Intel** | What agent revealed about competition, offers |
| **Unique Features** | Views, location perks, negatives |
| **Red Flags** | Mold, unpermitted work, foundation issues |
| **Action Items** | Documents to request, follow-up needed |

### Agent Contacts

| Field | Example |
|-------|---------|
| Name | [Agent name] |
| Company | [Brokerage] |
| Met At | [Property address] |
| Contact Info | Card, email, phone |
| Notes | [Key impressions] |
| Follow-Up | [Action needed] |

### Market Intelligence

Things agents say about the broader market:
- Inventory levels
- Days on market trends
- Pricing reality vs. asking
- Buyer competition
- Financing trends
- Local regulations (water, permits, STR)

### Deadlines and Time-Sensitive Items

| Item | Deadline | Action |
|------|----------|--------|
| Offer review | Monday | Submit by Sunday night |
| Inspection report | TBD | Follow up with listing agent |
| Open house | Saturday | Add to route |

---

## Output Format

### Transcript Summary: [Date/Context]

**Source:** [file name or description]
**Recorded:** [date if known]

---

#### Properties Discussed

**1. [Address]**

| Detail | Info |
|--------|------|
| Price | |
| Basics | |
| Condition | |
| Seller Situation | |

**Key Intel:**
- [Bullet points of important info]

**Red Flags:**
- [Concerns raised]

**Action Items:**
- [ ] [What to do next]

---

**2. [Address]**
[Repeat format]

---

#### Agents Met

| Name | Company | Property | Contact | Notes |
|------|---------|----------|---------|-------|
| | | | | |

---

#### Market Intelligence

**Pricing:**
- [What agents said about pricing]

**Inventory:**
- [What agents said about supply]

**Competition:**
- [What agents said about buyer activity]

**Local Factors:**
- [Regulations, concerns, opportunities]

---

#### Time-Sensitive Items

| Item | Deadline | Priority |
|------|----------|----------|
| | | |

---

#### Action Items Summary

**Immediate (Today/Tomorrow):**
- [ ]

**This Week:**
- [ ]

**Follow-Up Needed:**
- [ ]

---

## Files to Update After Processing

1. **watched-properties.csv** - Update status, add new properties
2. **buyer-profile/contacts.md** - Add new agent contacts
3. **properties/[address].md** - Create/update with new intel
4. **properties/tour-days/YYYY-MM-DD-tour-summary.md** - Create comprehensive recap

---

## Tips for Processing

### Voice-to-Text Artifacts
Transcripts may have:
- Misspellings of proper nouns
- Run-on sentences
- Missing punctuation
- Speaker changes not marked

Look for context clues to identify:
- Who is speaking (buyer, partner, agent, seller — use names from `buyer-profile/family.md`)
- Which property is being discussed
- Time markers ("next house", "heading to")

### What to Prioritize
Focus extraction on:
1. **Seller motivation** - Most valuable for negotiation
2. **Condition issues** - Cost implications
3. **Competition** - Urgency signals
4. **Agent relationships** - Who was helpful

### Cross-Reference
After processing, verify against:
- Listing details online
- Previous research files
- watched-properties.csv entries

---

## Example Extraction

**From transcript:**
> "The sellers bought this in 2019 before COVID. One of them has already started a new job out of state, so they're motivated to sell quickly. They had the inspection done, I can send you the report."

**Extracted:**
- **Seller Situation:** Job relocation, out of state
- **Motivation:** Sellers want a quick sale
- **Purchase Year:** 2019 (pre-COVID pricing)
- **Documents Available:** Inspection report
- **Action:** Request inspection report from agent
