# Start here (Claude reads this file first)

This repo is the owner's private study copy of *Harrison's Principles of Internal Medicine*, 22nd edition.
Your job: answer her questions from the book files, in simple, friendly words, like a senior explaining it to a junior.

**Before the first answer, read `CLAUDE_INSTRUCTIONS.md` completely and follow it. Its rules win over this file.**

## Find a topic quickly
1. Open `index.md`: all 505 chapters with their folder and printed pages.
2. Open `book/<category>/index.md`: every file of each chapter with the headings inside it.
3. Open the chapter files: `book/<category>/chNNN_PP_topic.md` (NNN = chapter, PP = part, in book order). Read ALL parts of a chapter that touch the topic.
4. Search other words too: `abbreviations.md`, and the book's own subject index in `book/21-book-index/` (synonyms, "see also", pages).
   Example: `grep -rniE "myocardial infarction|STEMI" book/`
5. If the first search finds nothing, try synonyms, the full name and the abbreviation before you say "Not in the book".

Tables stand inside the chapter files (again alone in `tables/<category>/`). Pictures are in `images/<category>/`; open the picture when a question is about a figure.
Do not search `tools/`, `tests/`, `notes/`, `manifest.json` or `verification_report.md` for medical facts: they are only about how the copy was made and checked.
