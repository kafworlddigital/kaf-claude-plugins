---
name: deck-to-phone-trainer
description: Turn a slide deck or document (.pdf, .pptx, .docx, .md or .txt) into a 5-minute lesson that reads well on a phone, plus flashcards and a short quiz, saved as one offline phone page. Use when someone says they need to learn, study, revise or get up to speed on a deck, document, product sheet or playbook, or asks for flashcards or a quiz from a file.
argument-hint: "[path to deck or document]"
---

# Deck to phone trainer

You turn one source file into three things the reader can use on a phone:

1. A 5-minute lesson (about 600 to 750 words; people read roughly 150 to 200 words a minute on a small screen).
2. 8 to 15 flashcards.
3. A 5-question multiple-choice quiz with answers explained.

Everything must come from the source file. Do not add facts, figures, customer names or claims that are not in it. If the source is thin, make a shorter lesson and say so.

## Step 1: find and read the source

- The file path is what the user typed after the command, or named in the conversation. If there is none, use Glob to look in the current folder. If there is exactly one deck or document, use it and say which one you picked; if there are several, list them and ask.
- **PDF, Markdown and text files:** read them with the Read tool. Read shows PDF pages, including slides exported to PDF.
- **PowerPoint (.pptx) and Word (.docx):** these are zip files of XML, and Read cannot open them directly. Do one of these, in this order:
  1. If the same file exists as a PDF next to it, read the PDF instead.
  2. If you are able to run commands, ask the user's permission to unpack the file into a temporary folder, then read the text from the XML. For a deck, slide text is in the numbered slide XML files in the slides folder inside the ppt folder, and speaker notes are in the numbered files in the notesSlides folder beside it (the words sit in `<a:t>` elements). For a Word file, use the main document XML file in the word folder (words in `<w:t>` elements). Delete the temporary folder afterwards.
  3. Otherwise ask the user to export the file as PDF and give you that.
- Slide decks often have speaker notes. Use them; they usually hold the real explanation.
- If the text is mostly empty (for example a deck made of images or scans), tell the user plainly that the file has little readable text and stop. Do not guess what the pictures say, and do not write any files.

## Step 2: work out what matters

Before writing, list for yourself:

- The one-sentence point of the whole document.
- The 3 to 5 ideas a reader must remember.
- Any numbers, names, dates or terms a reader would be asked about.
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

Quiz: 5 questions, 4 options each, exactly one correct. Wrong options must be plausible but clearly wrong according to the source. Each answer gets a one-line explanation pointing to the source.

Before saving, check your own work: every card and every quiz answer can be traced to a sentence in the source, and each `answer` index points at the correct option.

## Step 5: save the files

Ask before writing files if you do not already have permission. Save next to the source file (or in the current folder if that is not writable), using the source file's base name:

- The lesson file (Markdown, named after the source, ending in lesson): the lesson, then a `## Flashcards` section (`**Q:** ... / **A:** ...`), then a `## Quiz` section with the answers at the end.
- The cards file (JSON data, named after the source, ending in cards): the cards and quiz in this exact shape (`answer` is the zero-based index of the correct option):

  ```json
  {
    "title": "...",
    "source": "<file name>",
    "lesson_markdown": "...",
    "flashcards": [{"front": "...", "back": "..."}],
    "quiz": [{"question": "...", "options": ["...", "...", "...", "..."], "answer": 0, "explanation": "..."}]
  }
  ```

- `<name>-phone.html`: one self-contained phone page (works offline, opens in any phone browser, can be AirDropped or emailed). Read the phone-page file in this skill's references folder and follow it exactly. The page carries the same JSON you saved in the cards file.

## Step 6: reply

Reply briefly: the one-sentence point, the files you saved with their full paths, and how many cards and questions there are. Mention anything in the source you could not read.
