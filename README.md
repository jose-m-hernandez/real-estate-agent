# Real Estate Research Toolkit

Use the calculator to check buying costs, or use the Claude Code skills to research listings and prepare for tours, offers, and escrow.

## 1. Check a closing-cost estimate

Clone the repo and run the calculator with Python 3. This example uses an invented $325,000 purchase price and three low-to-high cost estimates.

```sh
git clone https://github.com/jose-m-hernandez/real-estate-agent.git
cd real-estate-agent
python3 tools/formulas.py closing --price 325000 --row 2500,3500 --row 1200,1800 --row 800,1100
```

```text
Rounding: Decimal, half-up to cents.
Closing rows (low, high):
  row 1: 2,500.00, 3,500.00
  row 2: 1,200.00, 1,800.00
  row 3: 800.00, 1,100.00
Low total: 4,500.00
High total: 6,400.00
2.5% of price = 8,125.00
FLAG: 2.5% of price is above the high total
```

The three costs add up to $4,500–$6,400, so budgeting 2.5% of the purchase price would set aside more cash than these estimates call for.

## 2. Try a search with fictional listings

If you need Claude Code, follow the [Claude Code quickstart](https://code.claude.com/docs/en/quickstart) to install it and sign in. From the cloned folder, start it with:

```sh
claude
```

At the Claude Code prompt, enter:

```text
/daily-search demo
```

The demo uses the invented budget, search criteria, and two listings in [examples/daily-search.md](examples/daily-search.md). It needs no listing-site access. Expect a table estimating monthly principal, interest, taxes, and insurance, with one house to keep and one to pass on because it has an HOA. The command also saves the table to `research/demo-daily-search.md`. Claude Code also runs the calculator (`tools/formulas.py`) to get each monthly payment, so expect a permission prompt for that command as well. Allow Claude Code to read the example file, run the calculator, and write the report if prompted.

The [example buyer profile](buyer-profile.example/) is a set of blank templates for your budget, search criteria, scoring priorities, household needs, local market, contacts, timeline, and buyer brief. The demo has its own filled-in assumptions.

## 3. Search live listings

From the cloned folder, copy the profile templates:

```sh
cp -R buyer-profile.example buyer-profile
```

Fill in `buyer-profile/search-criteria.md`, `buyer-profile/finances.md`, and `buyer-profile/market.md` before running `/daily-search` at the Claude Code prompt. Live search needs internet access and permission for Claude Code to search the web and read listing pages. For listings behind a sign-in or MLS access, ask your agent to share the information.

## Commands

| Command | What it does |
|---------|--------------|
| `/daily-search` | Find new listings and price changes |
| `/research-property` | Analyze one property with a weighted scorecard |
| `/comps` | Check the asking price against comparable sales |
| `/adu-feasibility` | Estimate ADU potential, costs and return |
| `/market-research` | Research local market questions and rules |
| `/tour-prep` | Build a checklist and questions for one tour |
| `/tour-day` | Plan a multi-property tour and route |
| `/post-tour` | Record impressions right after a tour |
| `/process-transcript` | Pull notes and action items from recorded conversations |
| `/compare-properties` | Compare 2-3 properties side by side |
| `/financing-plan` | Project 5 years of purchase and ownership costs |
| `/assumable-loan` | Compare a VA, FHA or USDA assumable loan with conventional financing |
| `/offer-strategy` | Draft offer terms, contingencies and strategy |
| `/disclosure-review` | Check seller disclosures for red flags |
| `/inspection-review` | Sort inspection findings and estimate repairs |
| `/negotiate` | Plan requests for repairs, credits or a lower price |
| `/escrow-tracker` | Track deadlines and tasks in contract |

See the [file index](FILE-INDEX.md) for the folder layout.

## Adapting to Other States

The state-specific examples in the commands are from California and labelled as such. For another state, adapt:

- `/disclosure-review`: required seller disclosures
- `/escrow-tracker`: typical timeline
- `/adu-feasibility`: ADU and lot-split laws and special permit zones
- `/market-research` and `/comps`: local regulations and search terms
- `buyer-profile/market.md`: local tax, insurance and coastal or flood-zone rules, if any

Verify every rule for your state with a licensed professional.

## What it is not

This toolkit is a research aid. It is not financial, legal, tax, real-estate-brokerage or inspection advice.

- It is not a listing service.
- It does not replace an agent, lender, attorney or inspector.
- Outputs are AI-generated and may be wrong. Check them with a licensed agent, attorney, lender, tax professional and inspector.
- There is no warranty (see `LICENSE`). Rules and figures vary by place and change over time.
- Keep `buyer-profile/` private and gitignored. Never publish it.

## License

MIT License. See [LICENSE](LICENSE).
