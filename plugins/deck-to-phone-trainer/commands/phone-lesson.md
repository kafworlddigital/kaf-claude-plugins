---
description: Turn a deck or document into a 5-minute phone lesson, flashcards and a quiz
argument-hint: "[path to .pptx, .pdf, .docx or .md]"
allowed-tools: Read, Glob, Write, Bash(python3 *)
---

Use the deck-to-phone-trainer skill to turn this file into a 5-minute phone lesson, flashcards and a quiz: $ARGUMENTS

If no file was given, look in the current folder for .pptx, .pdf, .docx or .md files. If there is exactly one, use it and say so. If there are several, list them and ask which one.
