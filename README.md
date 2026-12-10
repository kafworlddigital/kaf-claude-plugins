# KAF World Digital plugins for Claude

Three plugins for Claude Code from KAF World Digital Ltd, a software and AI studio in London.

| Plugin | What it does |
| --- | --- |
| [deck-to-phone-trainer](plugins/deck-to-phone-trainer) | Turns a deck or document (pptx, pdf, docx or md) into a five-minute lesson you can read on your phone, with flashcards and a short quiz. |
| [how-they-buy](plugins/how-they-buy) | A one-page brief on how a company or public body buys: who signs off, the budget cycle, the buying route, recent technology purchases, likely objections and the best way in. Public web sources only, every fact linked to its source, and gaps clearly marked. |
| [small-business-ai-security-check](plugins/small-business-ai-security-check) | A guided checklist and local scanner for your own business's AI use: leaked keys, chatbot prompt-injection risks, data sharing and app or database access rules. Gives a plain-English report and fix list, and won't check anything you don't own. |

## Install

You need [Claude Code](https://code.claude.com/docs) and access to this repository.

In your terminal:

```
claude plugin marketplace add kafworlddigital/kaf-claude-plugins
claude plugin install deck-to-phone-trainer@kaf-world-digital-plugins
claude plugin install how-they-buy@kaf-world-digital-plugins
claude plugin install small-business-ai-security-check@kaf-world-digital-plugins
```

Or, inside a Claude Code session, type `/plugin marketplace add kafworlddigital/kaf-claude-plugins` and then pick the plugins from the `/plugin` menu.

While the repository is private, you need to be signed in to GitHub with access to it (for example with `gh auth login`).

## Check the plugins yourself

```
claude plugin validate .
claude plugin validate --strict plugins/deck-to-phone-trainer
```

Test cases for `claude plugin eval` live in the top-level `evals/` folder, one subfolder per plugin. See each plugin's README for the exact command. Evals run real model calls on your account.

## Licence

MIT. See [LICENSE](LICENSE). Copyright 2026 KAF World Digital Ltd.
