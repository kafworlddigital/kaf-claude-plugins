---
name: how-they-buy
description: Research how a named company or public body buys, using public web sources only, and write a one-page brief with sources - who signs off, budget cycle, procurement route, recent technology purchases, likely objections and the best way in. Use when someone asks how a target company buys, who the buyer is, how to sell to or approach an organisation, or wants pre-call or account research on a prospect.
argument-hint: "[company name] [optional: what you sell]"
---

# How they buy

You research one organisation and write a one-page brief on how it buys. You use web search and public pages only. You do not use paid data tools (for example Apollo, ZoomInfo, Lusha, Crunchbase, Clay or LinkedIn Sales Navigator), even if they are connected; say so if the user asks for them.

Inputs, from what the user typed after the command or from the conversation:

- **Target**: the organisation's name. If the name is shared by several organisations (for example "Mercury" or "Apex"), ask one short question to pin it down (country, website or sector) before searching.
- **Offer** (optional): what the user sells. If missing, write the brief for a general business-to-business supplier and say so in one line. Do not stop to ask.

## Ground rules

- Every factual statement in the brief needs a source link from this research. Write the link next to the claim as a numbered reference like [1] and list all sources at the end with their URL and the date you accessed them.
- If you cannot find something, write "Not found in public sources" for that item. Never fill a gap with a guess presented as fact.
- Clearly label reasoning as **Inference:** when you draw a conclusion from evidence (for example, "Inference: their financial year ends in March, so new budgets are likely set in Q1 of the calendar year"). Keep inferences short and tie each one to a sourced fact.
- Prefer primary sources: the organisation's own site, annual report, investor pages, regulatory filings, procurement portals and job adverts. Use news and analyst write-ups second. Check dates; flag anything older than 18 months as possibly out of date.
- Name people only when they are named in a public source in their work role (for example an annual report, a press release or the organisation's own leadership page). Do not search for or include personal contact details, home addresses or private social media.
- British spelling. Plain words. No hype.

## Research plan

Run these searches, adapting terms to the country and sector. Do several in parallel where you can.

1. **Who they are**: size, sector, ownership (listed, private equity, family-owned, public sector, charity), headcount, revenue. Sources: company website, annual report, Companies House (UK), SEC EDGAR (US), stock exchange filings.
2. **Budget cycle**: financial year end. Listed and UK companies state it in the annual report or filings. Public bodies in the UK usually run April to March; check rather than assume.
3. **Procurement route**:
   - Public sector UK: Find a Tender, Contracts Finder, the Digital Marketplace / G-Cloud listings, and Crown Commercial Service frameworks. EU: TED (Tenders Electronic Daily). US federal: the System for Award Management (SAM).
   - Private sector: look for a supplier or procurement page ("become a supplier", "supplier code of conduct", "procurement"), named sourcing platforms (Coupa, SAP Ariba, Jaggaer), supplier onboarding rules, payment terms reporting (UK large companies publish payment practices reports on the UK government's reporting service).
   - Note any frameworks or preferred-supplier lists that would decide whether a newcomer can sell directly or must go through a partner.
4. **Who buys**: leadership pages and annual reports for the relevant executives (for example Chief Technology Officer, Chief Information Officer, Chief Operating Officer, Procurement Director). Job adverts often show which team owns a budget and which tools they use.
5. **Recent technology purchases and partners**: press releases, partner and vendor case studies naming the organisation, contract award notices, job adverts listing their tools, and the organisation's own technology blog.
6. **Priorities and pressures**: strategy statements in the latest annual report or results, cost-cutting or transformation programmes, regulatory pressure, recent leadership changes.

Stop when you have enough to fill the brief, or after about 15 searches, whichever comes first. Depth beats breadth: read the two or three best sources properly with WebFetch rather than skimming ten.

## The brief

Write it to a file named `how-they-buy-<target-in-kebab-case>.md` in the current folder, and also show it in the reply. Keep it to one page (about 500 to 700 words, sources excluded).

```
# How <Target> buys
Prepared <date> from public sources. Offer considered: <offer or "general B2B supplier">.

## Snapshot
<3 to 5 lines: what they are, size, ownership, financial year end>

## Who buys
- Economic buyer (signs off): <role, named person if public> [n]
- Likely champions or users: <roles> [n]
- Procurement / gatekeepers: <team, platform> [n]

## Budget cycle
<financial year, when budgets are likely set, any spending freeze or programme> [n]

## Procurement route
<how a new supplier gets in: open tender, framework, preferred-supplier list, partner route, direct> [n]

## Recent technology purchases and partners
- <what, when, with whom> [n]

## Likely objections
- <objection>: <why they might raise it, tied to evidence> [n]  (3 to 5 items)

## Best door-knock path
1. <first step: who, through which channel, with what reason grounded in their stated priorities>
2. <second step>
3. <fallback, for example via a named partner or framework>

## Gaps and confidence
<what you could not find; overall confidence: high / medium / low and why>

## Sources
[1] <title> - <URL> (accessed <date>)
```

The door-knock path should be specific and grounded: tie each step to a sourced fact (a framework they use, a partner they work with, a stated priority, an open tender). Do not recommend buying data, scraping, or contacting people through personal channels.

End the reply with the file path and one line on overall confidence.
