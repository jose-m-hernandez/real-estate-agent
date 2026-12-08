# Daily Search

> Research aid, not financial, legal or tax advice. Verify with a licensed professional.

Quick daily routine to catch new listings and price changes in your target areas.

## Invocation

- `/daily-search` runs a live search using your buyer profile.
- `/daily-search demo` tries the triage steps with fictional listings.

Arguments: $ARGUMENTS

## Demo Mode

If the argument is `demo`, read only [the demo input](../../examples/daily-search.md) for buyer criteria and listings. Skip the live workflow below and use no web tools, listing sites, or external sources. The demo input has all the assumptions needed for the calculation.

For each listing, in the order the demo input lists them, compute monthly principal, interest, taxes, and insurance (PITI) like this. Figures come from code, not your own arithmetic.

1. Run `python3 tools/formulas.py loan --principal <price minus down payment> --rate-pct <annual rate> --years <years>` from the repo root, and take the amount on the `Monthly payment:` line as principal and interest.
2. Monthly tax is the annual tax (the tax rate times the price) divided by 12, rounded half-up to cents.
3. PITI is principal and interest, plus monthly tax, plus the monthly insurance, plus any other PITI input the demo input states. Round half-up to cents. PITI never includes the HOA fee.

Check each listing against every gate in the demo input. Verdict is `Keep` if it passes every gate, otherwise `Pass`. The reason is `Meets every gate` for a Keep, or the first failed gate in the order the demo input lists them, named in a few words (for example `Has an HOA`).

Create `research/` if needed, then show the report in chat and save the same text to `research/demo-daily-search.md`. The report has these parts in this order and nothing else, with no date:

1. The title line `# Demo daily search`.
2. The disclaimer line exactly as it stands at the top of this command, starting with `>`.
3. A table with the header `| Listing | Price | PITI | HOA fee | Verdict | Reason |` and the separator `| --- | ---: | ---: | ---: | --- | --- |`, then one row per listing in input order. Listing is the name as the input writes it. Price is `$` and the price with thousands commas and no decimals; PITI is `$` and the amount with thousands commas and two decimals. HOA fee is the cell as the input writes it. Verdict and Reason are as above.
4. One sentence: `Take a closer look at <listing>.` naming the Keep listing with the lowest PITI (the first one in input order on a tie), or `No listing is worth a closer look.` if none is a Keep.

Leave the buyer profile, live tracker, and property files untouched. Stop after the demo report.

## Configuration

**For a live search, read these files for buyer-specific data:**
- `buyer-profile/search-criteria.md` — Cities/ZIPs, price range, gates, rings
- `buyer-profile/finances.md` — Down payment, max PITI for quick triage math
- `buyer-profile/market.md` — Area-specific notes and considerations

---

## Search Parameters

### Target Areas

Load ring definitions and cities from `buyer-profile/search-criteria.md`. Search each ring in priority order (Ring 1 first, then Ring 2, etc.).

### Price Range

Use the min/max price range defined in `buyer-profile/search-criteria.md`.

### Area-Specific Notes

Check `buyer-profile/market.md` for area-specific considerations (water restrictions, insurance requirements, school distances, market dynamics) that affect whether a listing is viable.

### Property Type
- Property type per your gates in `buyer-profile/search-criteria.md`

### Minimum Requirements
- Minimum bedrooms per your gates
- Minimum square footage per `buyer-profile/search-criteria.md`
- Property type per your gates

---

## Daily Search Queries

Run these searches each morning:

### New Listings (Last 24 hours)
```
Redfin: [city] new listings last 24 hours [price range] [min beds]+ bed
Zillow: [city] for sale newest [price range] [min beds] beds
Realtor.com: [city] homes for sale sort by newest
```

### Price Reductions (Last 7 days)
```
Redfin: [city] price reduced last 7 days
Zillow: [city] price cut
```

### Back on Market
```
[city] back on market real estate
```

---

## Quick Triage Process

For each new listing, quick-check:

### 30-Second Gate Check
1. **HOA?** - Check against HOA gate in `buyer-profile/search-criteria.md`
2. **SF?** - Check against minimum square footage gate
3. **Price/PITI?** - Quick math using down payment from `buyer-profile/finances.md`:
   Price - Down Payment = Loan Amount, then estimate PITI and compare to max PITI

### 2-Minute Assessment
If passes gates:
- Location (which ring?)
- Lot size (ADU potential if >0.15 acre?)
- Year built (roof concern if >25 years?)
- Photos look promising?

### Action
- **Hot** → Full `/research-property` analysis NOW
- **Warm** → Add to `watched-properties.csv` for weekend review
- **Pass** → Note why, move on

---

## Output Format

### Daily Search Report: [Date]

#### New Listings

| Address | Price | Bed/Bath | SF | Lot | Built | Ring | Action |
|---------|-------|----------|-----|-----|-------|------|--------|
| | | | | | | | |

#### Price Reductions

| Address | Old Price | New Price | Drop | Days Listed | Notes |
|---------|-----------|-----------|------|-------------|-------|
| | | | | | |

#### Back on Market

| Address | Price | Why Back? | Notes |
|---------|-------|-----------|-------|
| | | | |

#### Hot Leads (Needs Full Research)
1.
2.

#### Added to Watch List
1.
2.

#### Summary
- New Ring 1 listings: ___
- Price drops of interest: ___
- Action items: ___

---

## Update Files

After daily search:
- Create `research/` if needed. If the tracker is missing, initialize it with the CSV columns listed in `AGENTS.md`.
- Update `research/watched-properties.csv` with new additions
  - **Include Zillow link** in ZillowLink column
  - **Track repair costs** when known:
    - `ImmediateCost`: Tenting, roof, structural, safety (budget with purchase)
    - `DeferredCost`: Kitchen, bath, cosmetics (5-10 year horizon)
    - `TrueCost`: Price + ImmediateCost
- For any hot leads, create `properties/` if needed, then save each lead to `properties/[address].md`.
- Note any removed/sold properties

---

## Saved Searches to Set Up

Create alerts on these platforms using the cities and price range from `buyer-profile/search-criteria.md`:

### Redfin
- Ring 1 cities, target price range, minimum bedrooms and property type per your gates, instant alerts

### Zillow
- Same parameters, daily email digest

### Realtor.com
- Same parameters, instant alerts

### MLS (via agent)
- Ask agent to set up auto-search with your criteria
- Most comprehensive, often first to show new listings

---

## Weekly Review (Sunday)

In addition to daily search:
- [ ] Review all watched properties - any updates?
- [ ] Check for price reductions on watched properties
- [ ] Remove sold/pending from watch list
- [ ] Prioritize properties for next week
- [ ] Schedule any tours needed
