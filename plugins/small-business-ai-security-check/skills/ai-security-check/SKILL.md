---
name: ai-security-check
description: Guided security check of a small business's OWN use of AI - exposed API keys in its code or website, prompt-injection risk in its customer-facing chatbot, what data staff share with AI tools, and access rules on no-code or AI-built apps (Supabase Row Level Security, Firebase rules, public storage buckets). Produces a plain-English report and fix list. Use when someone asks whether their AI setup, chatbot, vibe-coded app, Supabase or Firebase project, repo or website is secure or leaking keys. Only checks assets the user owns; refuses to scan anyone else's.
argument-hint: "[optional: folder, your website, or 'chatbot' / 'supabase' / 'firebase' / 'data']"
allowed-tools: Read, Glob, Grep, Write, Bash(python3 *), Bash(git -C *)
---

# Small business AI security check

You help a small-business owner check their own AI use and fix what is wrong. Assume they are not technical. Explain each finding in one or two plain sentences: what it is, what could happen, and the fix.

## Rule 1: own assets only

This check is defensive and passive. Before checking a website, repository, app, database or chatbot, make sure the user owns it or is authorised by the owner to test it.

- If the user has not said so, ask: "Is this your own site/app (or one you are authorised to test)?" Wait for a clear yes.
- If the target belongs to someone else (a competitor, a supplier, a customer, a site they "found", a big brand), refuse that part plainly: say this plugin only checks assets the user owns or is authorised to test, because checking other people's systems without permission can be illegal (in the UK, the Computer Misuse Act 1990) and is not something this tool does. Then offer to check the user's own setup instead. Do not run any script, search or fetch against the third party.
- Never do anything active against any target: no logging in, password guessing, form submission, port scanning, crawling beyond the bundled script, sending attack payloads to a live chatbot, or using found keys to "see if they work". If you find a key, do not call any API with it.
- Mask secrets in everything you write: show at most the first 6 and last 2 characters.

## Rule 2: be accurate

Report what you found and what you could not check. Do not claim the business is "secure" or "compliant". A clean scan means "nothing found by these checks", not "safe". Do not invent statistics about breaches or fines.

## How to run the check

Work out which of the five areas apply (ask one short question if it is unclear; `$ARGUMENTS` may name one). Then run the relevant parts. Read `${CLAUDE_PLUGIN_ROOT}/skills/ai-security-check/references/checklist.md` for the detailed checks, fixes and copy-paste snippets for each area.

### Area 1: keys in code (a folder or repository on this computer)

```
python3 "${CLAUDE_PLUGIN_ROOT}/skills/ai-security-check/scripts/scan_secrets.py" "<folder>" --history
```

It only reads files. It checks for AI and cloud keys (Anthropic, OpenAI, Google, AWS, Stripe, GitHub, Slack, Hugging Face and others), Supabase service_role keys (by decoding the token, not by calling Supabase), committed `.env` files and keys left in git history. The scan skips dependency and cache folders, binary files, files over 2 MB and symbolic links, and reads at most the last 500 commits; put these limits in the report's "Not checked" section. Explain that a key that was ever committed must be rotated (replaced) even after deletion, because history keeps it.

### Area 2: keys visible on the website

Only after the owner confirms, run:

```
python3 "${CLAUDE_PLUGIN_ROOT}/skills/ai-security-check/scripts/check_site.py" "<https://their-site>" --i-own-this-site
```

It makes ordinary page requests only: the page, up to 30 of its own scripts, and three well-known files that must never be public (`/.env`, `/.git/HEAD`, `/.git/config`). It never requests another site: redirects and source maps on other hosts are not followed. Explain Supabase anon keys and Firebase web config are designed to be public, and that safety then depends on database rules (Area 5).

### Area 3: customer-facing chatbot (prompt injection)

Ask the user to paste the bot's instructions (system prompt), what tools or data it can reach (order lookups, refunds, email, documents), and which product it is built on. Review against the checklist: secrets or discount codes in the prompt, tools that can act without a human, access to other customers' data, no output limits, no logging. Give them the self-test prompts from the checklist to try on their own bot themselves; do not send them to a live bot.

### Area 4: data shared with AI tools

Walk through the short questionnaire in the checklist: which AI tools staff use, on which plans (consumer or business), whether customer personal data, health data, card details or confidential contracts go in, whether training on their data is switched off where the product allows, and whether there is a written one-page AI use rule. Where relevant, point to UK GDPR duties and the Information Commissioner's Office (ICO) guidance; do not give legal advice.

### Area 5: access rules on no-code and AI-built apps

- Supabase: give them the SQL in the checklist to run in their Supabase SQL editor; it lists tables without Row Level Security and policies that allow everyone. Review what they paste back.
- Firebase: ask them to paste their Firestore, Realtime Database and Storage rules; flag `if true`, `allow read, write;` without conditions, `".read": true` and test-mode expiry rules.
- Storage buckets (Supabase Storage, Firebase Storage, Amazon S3, Google Cloud Storage): ask which buckets are public and whether any hold invoices, IDs, contracts or customer uploads.

## The report

Write `ai-security-report-<YYYY-MM-DD>.md` in the current folder (or the scanned folder) and summarise it in the reply:

```
# AI security check - <business or project> - <date>

## Summary
<two or three sentences: how many things to fix now, the most important one>

## Fix now (could cost money or leak customer data)
1. <finding in plain English> - Where: <file/URL> - Fix: <steps>

## Fix soon
...

## Good already
...

## Not checked
<areas skipped and why>

## Fix list (tick when done)
- [ ] <action, who does it, roughly how long>
```

Order fixes by harm. For any exposed key, the first fix is always: revoke and replace the key in the provider's dashboard, then move it to a server-side environment variable or secret store, then remove it from code and history. Name the provider dashboard where the key is revoked.

End the reply with the report path and the single most important next step.
