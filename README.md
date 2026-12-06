# KAF World Digital plugins for Claude

Three plugins for Claude Code from KAF World Digital Ltd, a software and AI studio in London.

| Plugin | What it does |
| --- | --- |
| [deck-to-phone-trainer](plugins/deck-to-phone-trainer) | Turns a slide deck or document into a 5-minute lesson you can read on your phone, plus flashcards and a short quiz. |
| [how-they-buy](plugins/how-they-buy) | Researches how a company or public body buys, from public web pages only, and writes a one-page brief with sources. |
| [small-business-ai-security-check](plugins/small-business-ai-security-check) | Checks your own AI set-up for leaked keys, chatbot risks, data sharing and open database rules, then gives you a plain-English fix list. |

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

Each plugin has an `evals/` folder of test cases for `claude plugin eval`. See each plugin's README for the exact command. Evals run real model calls on your account.

## Licence

MIT. See [LICENSE](LICENSE). Copyright 2026 KAF World Digital Ltd.
