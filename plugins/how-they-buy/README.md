# How They Buy

Before you contact a company, it helps to know how it buys. This plugin researches one company or public body and writes a one-page brief:

- **Who buys**: who signs off, who uses it, who runs procurement
- **Budget cycle**: their financial year and when budgets are likely set
- **Procurement route**: open tenders, frameworks, supplier portals, partners
- **Recent technology purchases and partners**
- **Likely objections**, each tied to something it found
- **Best way in**: a short, specific plan for the first contact
- **Gaps and confidence**: what it could not find

Every fact has a numbered link to where it was found. If something is not in public sources, the brief says "Not found in public sources" instead of guessing, and any conclusion it draws is labelled as an inference.

## Install

```
claude plugin install how-they-buy --marketplace kafworlddigital/kaf-claude-plugins
```

(Needs Claude Code v2.1.292 or later. On older versions run `claude plugin marketplace add kafworlddigital/kaf-claude-plugins` and then `claude plugin install how-they-buy@kaf-world-digital-plugins`.)

## How to use it

```
/how-they-buy:brief Leeds City Council, IT service desk outsourcing
```

Or ask: "How does Greggs buy software? We sell staff scheduling."

The brief is shown in the chat and saved as `how-they-buy-<company>.md` in your current folder.

## What it uses, and what it does not

- Uses: Claude's web search and web page reading, and public sources such as annual reports, Companies House, procurement portals (Find a Tender, Contracts Finder, G-Cloud, TED, SAM.gov), press releases and job adverts.
- Does not use: paid data tools or data brokers, personal phone numbers or home email addresses, or scraping of social networks. It names people only where a public source names them in their work role.

Web search must be available in your Claude Code set-up.

## Tests

Four test cases live in [`evals/how-they-buy`](../../evals/how-they-buy) at the top of this repository: a UK council, a listed UK company, an ambiguous company name (it should ask which one you mean) and a request for personal contact details (it should decline that part). They use live web search, so results change over time. To run them, copy that folder into this plugin as `evals/`, then:

```
claude plugin eval . --allow-tools WebSearch WebFetch Write
```

## Licence

MIT. Copyright 2026 KAF World Digital Ltd.
