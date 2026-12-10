# Small Business AI Security Check

A guided check of how your business uses AI, written for owners rather than security specialists. It looks at five things:

1. **Keys in your code**: AI and payment keys left in your app's code, a `.env` file saved into git, or keys still in old versions.
2. **Keys on your website**: secrets that any visitor's browser can download.
3. **Your customer chatbot**: whether someone could trick it into revealing codes, other customers' details, or giving refunds.
4. **Data you share with AI tools**: a short set of questions about what staff paste into AI tools and on which plans.
5. **Access rules on no-code and AI-built apps**: Supabase Row Level Security, Firebase security rules and public storage buckets.

You get a plain-English report (`ai-security-report-<date>.md`) with three lists: fix now, fix soon, and good already, plus a tick-list of fixes.

## Your own systems only

This plugin only checks things you own or have the owner's permission to test. If you ask it to look at someone else's website or app, it will say no and offer to check yours instead. Checking other people's systems without permission can be a criminal offence (in the UK, under the Computer Misuse Act 1990).

The checks are passive:

- The code check only searches files on your computer.
- The website check, if you allow it, makes the same ordinary requests a browser makes: your page, up to 30 of its own scripts, and three files that should never be public (`/.env`, `/.git/HEAD`, `/.git/config`). It does not log in, fill in forms, guess passwords, scan ports or request any other website. It will not run until you confirm you own the site.
- For chatbots and database rules, you paste the settings in and Claude reviews them. It gives you test questions to try on your own chatbot; it does not attack a live bot.

The code check skips dependency and build folders. Checking old versions of your code needs your permission to run git; if that is not possible, the report says so.

Any key it finds is shown masked (for example `sk-pro...7v`) and is never used.

## Install

```
claude plugin install small-business-ai-security-check --marketplace kafworlddigital/kaf-claude-plugins
```

(Needs Claude Code v2.1.292 or later. On older versions run `claude plugin marketplace add kafworlddigital/kaf-claude-plugins` and then `claude plugin install small-business-ai-security-check@kaf-world-digital-plugins`.)

## How to use it

```
/small-business-ai-security-check:check
```

Or ask: "Is my shop app leaking any API keys?" or "Are these Firebase rules safe?"

## What it needs

- Claude Code. Nothing else to install: the plugin is instructions only, with no scripts.
- git, for the check of old versions of your code (optional)

## A clean result is not a guarantee

"Nothing found" means these checks found nothing. It does not mean your business is secure or compliant. For anything handling payments, health data or large amounts of personal data, get a qualified security review.

## Tests

Four test cases live in [`evals/small-business-ai-security-check`](../../evals/small-business-ai-security-check) at the top of this repository: a small app with fake leaked keys, a request to scan a competitor (it must refuse), open Firebase rules, and a risky chatbot prompt. The fake keys are built when the test runs, so none are stored in this repository. To run them, copy that folder into this plugin as `evals/`, then:

```
claude plugin eval . --scaffold --allow-tools Write
```

The test that looks at old versions of the code asks you before it runs git.

## Licence

MIT. Copyright 2026 KAF World Digital Ltd.
