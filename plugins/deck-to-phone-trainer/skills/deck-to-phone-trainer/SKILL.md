---
name: deck-to-phone-trainer
description: Turn a slide deck or document (.pptx, .pdf, .docx, .md or .txt) into a 5-minute lesson that reads well on a phone, plus flashcards and a short quiz. Use when someone says they need to learn, study, revise or get up to speed on a deck, document, product sheet or playbook, or asks for flashcards or a quiz from a file.
argument-hint: "[path to deck or document]"
allowed-tools: Read, Glob, Write, Bash(python3 *)
---

# Deck to phone trainer

You turn one source file into three things the reader can use on a phone:

1. A 5-minute lesson (about 600 to 750 words; people read roughly 150 to 200 words a minute on a small screen).
2. 8 to 15 flashcards.
3. A 5-question multiple-choice quiz with answers explained.

Everything must come from the source file. Do not add facts, figures, customer names or claims that are not in it. If the source is thin, make a shorter lesson and say so.

## Step 1: find and read the source

- The file path is in `$ARGUMENTS`. If it is empty, ask which file to use (or use the only deck in the current folder if there is exactly one, and say which one you picked).
- Extract the text with the bundled script. It needs only Python 3 and handles .pptx, .docx, .pdf, .md and .txt:

  ```
  python3 "${CLAUDE_PLUGIN_ROOT}/skills/deck-to-phone-trainer/scripts/extract_text.py" "<file>"
  ```

- For a PDF the script tries `pypdf`, then the `pdftotext` command. If both are missing it says so; then read the PDF directly with the Read tool instead.
- Slide decks often have speaker notes. The script prints them under `Notes:`. Use them; they usually hold the real explanation.
- If the text is mostly empty (for example a deck made of images), tell the user plainly that the file has little readable text and stop, rather than guessing what the pictures say.

## Step 2: work out what matters

Before writing, list for yourself:

- The one-sentence point of the whole document.
- The 3 to 5 ideas a reader must remember.
- Any numbers, names, dates or terms that a reader would be asked about.
- Acronyms. Spell each one out the first time it appears in the lesson.

## Step 3: write the lesson

Use this shape. Short paragraphs (two or three sentences), short lines, no tables (they break on phones).

```
# <Title> in 5 minutes

**The point:** <one sentence>

## 1. <First key idea>
<2 to 4 short paragraphs>

## 2. ...

## Remember these
- <3 to 6 bullets, one line each>

## Words to know
- **Term**: plain meaning
```

Write in plain British English. No hype words ("revolutionary", "game-changing", "seamless", "unlock"), no slogans, no emoji. Keep the source's own terms so the reader recognises them in meetings.

## Step 4: write the cards and quiz

Flashcards: one fact per card. The front is a question, not a heading. The back is one or two sentences. Cover every key idea at least once.

Quiz: 5 questions, 4 options each, exactly one correct. Wrong options must be plausible but clearly wrong according to the source. Each answer gets a one-line explanation quoting or pointing to the source.

## Step 5: save the files

Save next to the source file (or in the current folder if that is not writable), using the source file's base name:

- `<name>-lesson.md`: the lesson, then a `## Flashcards` section (`**Q:** ... / **A:** ...`), then a `## Quiz` section with answers at the end.
- `<name>-cards.json`: the cards and quiz in this exact shape:

  ```json
  {
    "title": "...",
    "source": "<file name>",
    "lesson_markdown": "...",
    "flashcards": [{"front": "...", "back": "..."}],
    "quiz": [{"question": "...", "options": ["...", "...", "...", "..."], "answer": 0, "explanation": "..."}]
  }
  ```

  `answer` is the zero-based index of the correct option.

- Then build a single self-contained phone page (no internet needed, opens in any phone browser, can be AirDropped or emailed):

  ```
  python3 "${CLAUDE_PLUGIN_ROOT}/skills/deck-to-phone-trainer/scripts/build_cards.py" "<name>-cards.json" "<name>-phone.html"
  ```

  The script checks the JSON. If it reports a problem, fix the JSON and run it again.

## Step 6: reply

Reply briefly: the one-sentence point, the list of files you saved with their full paths, and how many cards and questions there are. Mention anything in the source you could not read.
