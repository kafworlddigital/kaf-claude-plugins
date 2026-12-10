# Deck to Phone Trainer

Give it a slide deck or document. It gives you back:

- a lesson you can read in about 5 minutes on your phone,
- 8 to 15 flashcards,
- a 5-question quiz with the answers explained,
- one web page with all three that works on a phone without an internet connection (send it to yourself by email or AirDrop).

It works best with PDF, Markdown (.md) and plain text files. PowerPoint (.pptx) and Word (.docx) files work too: Claude asks your permission to unpack the file, or asks you for a PDF copy. It uses speaker notes too, which is often where the real explanation sits.

Everything comes from your file. It does not add facts that are not in it, and it tells you if the file has little readable text (for example a deck made of pictures).

## Install

```
claude plugin install deck-to-phone-trainer --marketplace kafworlddigital/kaf-claude-plugins
```

(Needs Claude Code v2.1.292 or later. On older versions run `claude plugin marketplace add kafworlddigital/kaf-claude-plugins` and then `claude plugin install deck-to-phone-trainer@kaf-world-digital-plugins`.)

## How to use it

In Claude Code, in the folder with your file:

```
/deck-to-phone-trainer:phone-lesson sales-deck.pptx
```

Or just ask: "Help me learn sales-deck.pptx before Monday."

You get three files next to the original:

| File | What it is |
| --- | --- |
| `sales-deck-lesson.md` | The lesson, flashcards and quiz as text |
| `sales-deck-cards.json` | The same cards and quiz as data |
| `sales-deck-phone.html` | The phone page: Lesson, Cards (tap to turn over) and Quiz tabs |

## What it needs

- Claude Code. Nothing else to install: the plugin is instructions only, with no scripts.
- Claude asks your permission before it writes the three files.

Older `.ppt` and `.doc` files are not supported. Save them as `.pptx` or `.docx` first.

## Privacy

Your file is read on your computer and sent to Claude as part of your normal Claude Code session. The plugin does not send it anywhere else.

## Tests

Three test cases live in [`evals/deck-to-phone-trainer`](../../evals/deck-to-phone-trainer) at the top of this repository: an illustrative deck with speaker notes (a made-up coffee-shop loyalty scheme), a short Markdown policy, and a deck with no text (to check that it does not make things up). To run them, copy that folder into this plugin as `evals/`, then:

```
claude plugin eval . --scaffold --allow-tools Write "Bash(unzip *)"
```

## Licence

MIT. Copyright 2026 KAF World Digital Ltd.
