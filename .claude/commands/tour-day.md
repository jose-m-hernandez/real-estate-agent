# Tour Day Preparation

> Research aid, not financial, legal or tax advice. Verify with a licensed professional.

Comprehensive preparation for a multi-property tour day with route optimization, family checklists, and local amenities.

## Configuration

**Before proceeding, read these files for buyer-specific data:**
- `buyer-profile/family.md` — Household members, ages, kid checklist preferences
- `buyer-profile/search-criteria.md` — Ring definitions for geographic routing

## Invocation

`/tour-day [list of addresses or areas]`

Example: `/tour-day [City A], [City B], [City C] open houses this Saturday`

---

## What This Skill Does

1. Optimizes tour route (geographic efficiency)
2. Creates property-specific research briefs
3. Maps nearby amenities (lunch spots, coffee, restrooms)
4. Generates family-friendly checklists (adults + kids)
5. Produces Apple Notes-friendly formats for mobile use

---

## Route Optimization

### Geographic Order
Optimize route based on ring cities from `buyer-profile/search-criteria.md`. Example:
```
[City A] → [City B] → [City C] → [City D]
```

### Time Blocks
| Block | Time | Activities |
|-------|------|------------|
| Morning | 10am-12pm | First 2-3 properties |
| Lunch | 12-1pm | Break in central location |
| Afternoon | 1-3pm | Remaining properties |
| Debrief | 3-4pm | Coffee, compare notes |

### Between Properties
- Buffer 15-20 min between tours
- Account for open house crowds
- Note which have set times vs. flexible

---

## Property Research Briefs

For each property, create a quick reference card:

### [Address] Quick Card

**Price / PITI / Headroom:** $X / $X/mo / $X
**Basics:** Xbd/Xba, X SF, X acre, built XXXX
**Ring:** X - X min to your anchor point
**Status:** [from watched-properties.csv]
**DOM:** X days (hot/normal/stale)

**Key Intel:**
- [What we know from research]
- [Seller situation if known]

**Questions to Ask:**
1. [Property-specific question]
2. [Property-specific question]

**Red Flags to Check:**
- [ ] [Property-specific concern]

---

## Local Amenities Map

### By Area

For each city on the tour route, research:
- Coffee: [name, address]
- Lunch: [name, type]
- Kids-friendly: [playground, park, outdoors]
- Restrooms: [location]

### Geo-Organized Route Stops
List amenities in order of the tour route so you can easily find nearby options at any point.

---

## Family Checklists

### Adult Checklist (Apple Notes Format)

Create minimal-ASCII checklist for the buyer and any co-buyer or household member:

```
[Address]
[ ] Gut reaction (1-10):
[ ] Best thing:
[ ] Worst thing:
[ ] Bedroom situation for household members:
[ ] Closet/storage:
[ ] Yard (for pets, if any):
[ ] Dealbreakers:
[ ] Would make offer? Y/N/Maybe
```

### Kids Checklist

Make it a scavenger hunt:

```
[Address] SCAVENGER HUNT

Find These Things:
[ ] Your bedroom - which one would you pick?
[ ] Count the stairs (how many?)
[ ] Find the backyard - is there grass?
[ ] Where would pets sleep?
[ ] Find a place to play inside when it rains

Yes or No:
[ ] Do you like this house?
[ ] Would your friends want to visit?
[ ] Is the yard big enough to play?
```

---

## Output Deliverables

### 1. Tour Route Document
Save to: `properties/tour-days/YYYY-MM-DD-tour-prep.md`

Contents:
- Optimized route with addresses and times
- Property quick cards
- Amenities by location
- Embedded checklists

### 2. Apple Notes - Adult Checklist
Template: `templates/adult-checklist-apple-notes.md`

Minimal formatting, copy-paste ready for Apple Notes.

### 3. Apple Notes - Kids Checklist
Template: `templates/kids-checklist-apple-notes.md`

Fun scavenger hunt format, one section per property.

---

## Post-Tour Actions

After the tour day, run:
1. `/post-tour` for each property with strong interest
2. Update `watched-properties.csv` with new status/scores
3. Update `buyer-profile/contacts.md` with agents met
4. Run `/compare-properties` for top contenders

---

## Apple Notes Format Guidelines

Keep it simple for mobile:

**DO:**
- Simple `[ ]` checkboxes
- Short lines
- Clear section breaks (---)
- Minimal indentation

**DON'T:**
- Complex tables
- ASCII art
- Long paragraphs
- Multiple nesting levels

**Example:**
```
HOUSE 1: 123 Main St
---
[ ] First impression (1-10):
[ ] Best thing:
[ ] Worst thing:
[ ] Would buy? Y/N/Maybe

Notes:


---
HOUSE 2: 456 Oak Ave
---
...
```

---

## Route Planning Tips

### Open House Timing
- Most open houses: 11am-2pm or 1-4pm
- Arrive early for popular listings
- Check for overlapping times

### Weather Considerations
- Check the local forecast for fog, heat or rain
- Bring layers
- Check outdoor areas when weather is clear

### With Children (if applicable)
- Schedule breaks every 2-3 houses
- Bring snacks and water
- Keep individual tours under 20 min
- Have a playground stop planned

### Decision Fatigue
- Front-load your top picks (morning)
- Take photos/video consistently
- Fill out checklist immediately after each house
- Don't tour more than 6-7 properties in one day
