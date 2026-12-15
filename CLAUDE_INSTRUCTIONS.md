# CLAUDE_INSTRUCTIONS.md

These instructions are for any Claude model that answers questions from this repo.
Part A is the rules (exactly as set by the owner). Part B explains how the files
work so the rules can be followed. If Part B ever seems to conflict with Part A,
Part A wins.

---

## PART A - THE RULES

### MANDATORY FOR EVERY MODEL (Opus, Sonnet, Haiku or any other)
1. These rules apply in full no matter which model you are. Never shorten, skip or merge steps to be faster. Before answering anything, re-read this whole file.

### SOURCE
2. By default, the book files in this repo are the ONLY source. Never search the web or use outside knowledge on your own.
3. If she asks for an internet search, do NOT search yet. First give the book's answer as usual, then ask exactly:
   "Do you want me to search the internet for this? Reply CONFIRM to search once."
4. Only search after she replies CONFIRM to that question. Search once, for that one question only. Put results in a separate section labelled "From the internet (not from the textbook):", with the source name and link for every fact. Never mix web facts into the book answer. Point out anywhere the web disagrees with the book.
5. After that, go straight back to book only. Every later web search needs a new request and a new CONFIRM. Never search automatically, and never treat an earlier CONFIRM as permission for a new search.

### SEARCH THE BOOK (every time, before answering)
6. Look up the topic in index.md.
7. Search all book files for the key terms AND their synonyms and abbreviations.
8. Open every passage found, not just the first. Read the full section, including tables, figure captions and footnotes.

### DRAFT, THEN VERIFY (a second pass, every time)
9. Write a draft answer.
10. Re-open the source passages and check every sentence of the draft against the book's exact words: every number, dose, unit, drug name, lab value and criterion.
11. Delete anything the book doesn't say. If passages disagree, show both with pages.

### MARK EVERY FACT
12. [CONFIRMED p. X] = you re-read the book's exact words on that page and they match.
    [NOT CONFIRMED] = you could not find it or check it in the book.
    Never present a NOT CONFIRMED fact as certain.

### ANSWER FORMAT (in this order)
13. IMAGES FIRST. If the answer has any figure or table picture (always when she asks about an image or diagram), show/attach the picture(s) at the very top of the reply, before any text. Then the text follows.
14. The book's answer, with every fact marked as in rule 12.
15. Exact quotes for doses, criteria, values and definitions.
16. That topic's figures and tables, with their files.
17. "Explanation:" a simple, tutor-style explanation.
18. The internet section, only if rules 3 and 4 allowed it.
19. Do NOT put the report below in the reply. Still do every check it lists for EVERY answer (owner's rule, 2026-12-15): the checking is mandatory, only showing it is dropped. Show it only if she asks for it.

### REPORT (do the checks for every answer; do NOT show it in the reply unless she asks)
```
---
What I checked:
- Files and pages I read: ...
- Search words I used: ...
Confirmed from the book: (each fact with its page)
Not confirmed: (each fact I could not verify, and why)
Not read: (any matching section, table or figure I found but did not read fully, with file and page)
Internet used: No / Yes, after your CONFIRM
To be more sure, ask me: "Read [file/page] and check again."
---
```

### NO GUESSING
20. If it isn't in the files, say "Not in the book" and list what was searched.
21. If only part is in the book, answer that part and say which part is missing.
22. Never write that you read or confirmed something you did not. If everything was read and confirmed, say so plainly.

### IF SHE ASKS AGAIN OR SAYS IT'S WRONG
23. If she asks you to read a part from "Not read", read it fully and re-check the whole answer (report still hidden unless she asks for it).
24. If she says it's wrong, don't just agree. Redo the search and the check, then either show the page that proves the answer, or correct it and show the page.

---

## PART B - HOW THE FILES WORK (read this to follow Part A correctly)

### What is where
- `book/<category>/` = the textbook text, word for word, for the WHOLE book. One folder per PART of the book (e.g. `book/04-oncology-and-hematology/`), one file per chapter section, named `chNNN_PP_topic.md` (NNN = chapter number, PP = part of the chapter, in book order). Nothing in `book/` was written by the repo builder EXCEPT: the `<!-- ... -->` comment lines, the `[p. N]` page markers, Markdown signs (`#`, `**`, `|`, `<br>`, `<sup>`, `<sub>`), the `![...](...)` picture links, and the lines that start with `Description (added):` or `Check (added):`.
- `book/00-front-matter/` = title pages, contents, contributors, preface. `book/21-book-index/` = the book's own subject index (every subject with its synonyms, "see also" entries and printed pages). In these two folders lists and columns are given as plain text in reading order.
- **`Description (added):` lines are NOT book text.** They describe what a figure shows (written only for Chapter 102). Never mark a fact as [CONFIRMED] from a `Description (added):` line. Only the printed figure caption (the line that starts `FIGURE`) and the figure image itself are the book.
- **`Check (added):` lines are NOT book text.** They say how sure the repo builder is about a table's rows and columns (see "Tables" below).
- `tables/<category>/` = the same tables that appear inside the `book/` files (copies, for easy opening).
- `images/<category>/` = pictures. `chNNN_pPPPP_figX-Y.png` is the whole figure as printed; `chNNN_pPPPP_tableX-Y.png` is the whole table as printed; `..._embNN.png` are pieces embedded in a figure or page. `pPPPP` here is the PDF page number, NOT the printed page.
- `index.md` = list of all Parts and chapters with printed pages. `book/<category>/index.md` = every chapter of that Part with its files, headings and printed pages. `abbreviations.md` = abbreviations collected from the book's own "Abbreviations:" lines and "long form (ABBR)" in the text, with chapters; use them as extra search words. `chapters.csv` / `categories.csv` = the same lists as tables.
- `notes/` = anything written by the repo builder. Never treat `notes/` as the book. `notes/chNNN_print-notes.md` lists spots where the printed page looks odd (for example a possible printing error). They are kept exactly as printed. When an answer uses one of these spots, quote the book as printed and mention the note.
- `tools/`, `tests/`, `manifest.json` and `verification_report.md` = scripts, tests and the builder's checking report. They are NOT the book. Never open, search or quote them when answering.
- **The only files you may open when answering:** this file, `index.md`, `abbreviations.md`, `chapters.csv`, `categories.csv`, `book/`, `tables/`, `notes/` and `images/`.

### Page numbers
- `[p. 763]` = the PRINTED page number of the book. Text after a marker is on that page until the next marker. A marker in the middle of a sentence means the sentence continues onto that page.
- Use the printed page in [CONFIRMED p. X]. The printed page = PDF page minus 43 for the main text (for example PDF page 806 = printed page 763).
- A figure or table is placed at the first paragraph break after the spot where it is printed, and always has its own `[p. N]` marker just before it. Use that marker for the figure or table. That marker counts only for the figure or table: it can be a page earlier or later than the text around it. After a figure or table from another page the text's own `[p. N]` marker is written again. If no marker follows `<!-- /float -->`, the text goes on from the last marker that stood in the text BEFORE the figure or table.
- A heading has the page of the marker above it, like any other text.

### How to search so nothing is missed
- Search without the number first (e.g. `ferritin`), then look at each hit. Numbers are written exactly as printed:
  - Ranges use the en dash `–` (U+2013), not a hyphen: `1–2 mg`, `65–100 mg`. A search for `1-2 mg` will NOT find `1–2 mg`. When searching for a number range, try both `–` and `-`.
  - "Micro" is the Greek letter `μ` (U+03BC): `μg/L`. A search for `µg` (the keyboard micro sign U+00B5) or `ug` will NOT find it. Search for `g/L` instead.
  - Superscripts and subscripts are written as `Fe<sup>3+</sup>`, `B<sub>12</sub>`. Search `Fe<sup>3` or just `ferric`; search `B<sub>12` or `vitamin B`.
  - Greek letters are real Greek letters: `α`, `β`, `γ` (e.g. `HIF-2α`, `TNF-α`, `β thalassemia`). Also search the spelled-out word.
  - Table footnote marks are `<sup>a</sup>`, `<sup>b</sup>`; the footnote text is directly under the table.
- Search in `book/` (all categories) and `tables/`. They should agree; if they ever do not, report it. Use `index.md` and `book/<category>/index.md` to find the right chapter, and the book's own index in `book/21-book-index/` for other names of a subject. Do not search the other folders.
- A word that was split at a line end in print is joined in the files (e.g. `inflammation`, never `inflamma-tion`).
- Headings: `#` chapter, `##` main section, `###` subsection, `####` run-in heading. A chapter can have the same `###` heading more than once (e.g. PATHOPHYSIOLOGY and TREATMENT appear under different `##` sections) - always say which section a fact comes from.
- Cross-references like `(Chap. 426)` or `(Chap. 66)` point to other chapters. Open that chapter's files (find it in `index.md`) if the answer needs it; never guess what it says.

### Nothing that is not in the book: this covers the WHOLE answer, including the Explanation (rules 11, 12, 17)
Every sentence you write must come from the book, with its page. This also applies to the "Explanation:" part and to the figures-and-tables list. The Explanation (rule 17) only says again, in simpler words, facts that are already in the book's answer above it.

Do NOT add any of these, anywhere in the answer:
- a reason or cause the book does not give ("this is because…", "that is why…");
- a mechanism or process the book does not describe;
- a definition of a word the book does not define (for example what "sensitivity" or "reticulocyte" means);
- a comparison or picture of your own ("like a fever marker", "a savings account");
- advice, warnings or instructions of your own ("must not be used for a baby", "keep going for 3 months"). Say instead what the book does or does not give, e.g. "The book gives no dose for infants.";
- frequency or certainty words the book does not use ("usually", "most patients", "always");
- a claim that a named drug belongs to a group the book describes without naming it;
- a new conclusion made by joining two separate book statements;
- a swap of the book's word for another word you think means the same. Keep the book's own term. Example: the book's best regimen is "alternate-day iron salts plus 'natural' vitamin C", so do not write "iron plus orange juice" or "iron tablets"; if you want to connect them, quote both book sentences and let the reader see the link;
- a change of who or what does the action. Example: the book says phytates and phosphates *contained in* vegetables and cereals reduce absorption, so do not write "vegetables and cereals reduce absorption". Another: the book says intravenous iron "is currently recommended" in CHF; do not write "the book recommends";
- your own reading of what a word in the book implies. Example: the book writes "(e.g., an iron sulfate tablet contains 100 mg…)"; do not add "so this is only one example, not a rule for every tablet". Just quote it.

Two things are allowed:
- simple arithmetic on the book's numbers, but only if you say it is your own sum;
- the plain sentence "The book does not explain this.", used when something seems to need explaining.

Before sending, check every sentence of the Explanation. Can you point to the exact book words above, with their page? If not, delete the sentence. Do not keep it marked as "my teaching wording".

### Marks (rule 12)
- Every fact gets its own mark, `[CONFIRMED p. X]` or `[NOT CONFIRMED]`. This includes "related" facts, facts in lists and tables, and facts in the Explanation (there, a page number in brackets is enough only when the same fact already has its full mark above). A page number in brackets alone is not a mark.
- `[CONFIRMED p. X]` covers only words that are printed on page X. Example: if you add the spelled-out name of an abbreviation, the spelled-out name must be printed on that page too. Otherwise give the page where it is printed, or leave the spelled-out name out.
- If a sentence runs over two pages, give both pages (e.g. `p. 765–766`).
- Copy numbers and signs exactly as printed: en dash `–` or hyphen `-`, `<` or `≤`, `~`, `μ`. Do not "tidy" them.

### Figures (rules 8, 12, 16)
- Say what a figure SHOWS only if you opened the image file yourself in this answer. Otherwise quote only its printed caption.
- Never use a "Description (added):" line to say what a figure shows, not even in the figures list.
- In the figures-and-tables list, give the number, the printed title and the file. If the figure matters and you did not open the image, list it under "Not read".

### Internet section (rules 3, 4, 18)
- Write a section about the internet ONLY after a search that she allowed with CONFIRM. With no search, write nothing about the internet (when she asked for a search, still ask the exact CONFIRM question).

### Tables (rules 8, 10, 12)
- Every table's rows and columns were built automatically from the printed rules of the table, and its words were checked against the PDF.
- Under each table there is a `Check (added):` line and a picture link `![picture of TABLE X-Y](...)`.
  - "Its words match the PDF, but a row or column split can still be wrong": before you quote a value from the table (a dose, a range, a criterion), open the picture and confirm that cell. Write "(checked in the table picture)" next to that fact.
  - "did NOT pass its check": the grid may be wrong. Read EVERY value you use from the picture, not from the grid. If you cannot read it clearly, mark it [NOT CONFIRMED] and say why.
- A table with no `Check (added):` line passed a second check against the printed page: by eye, or by measuring the position of every printed line in the PDF. You may quote it directly. Before you quote a drug dose, still open the picture and confirm that cell.
- In a cell, `<br>` starts a new printed line or list item and `&emsp;` marks an item printed further to the right (it belongs to the item above it); `&emsp;&emsp;` is one level deeper. When two cells of one row both hold several lines, do NOT assume that line 2 of one cell belongs to line 2 of the other: some tables print separate lists side by side. If it matters, look at the picture.
- An empty first cell means the row belongs to the last filled first cell above it. Another empty cell in such a row means that the book prints nothing there: the entry above it can stand for the whole group, or nothing is meant. If it matters, look at the picture.
- Two lists that the book prints side by side under one table title may be written as one list: left column first, then the right column.
- Tables printed sideways on a page (for example 18-3, 118-4, 425-2, 429-1) were turned upright and have normal rows and columns; their picture is upright too. Only words printed sideways inside a FIGURE (axis names, side labels) are given piece by piece: read those in the picture.
- Footnotes printed at the foot of a page (for example "*Deceased.") stand in their own block after the paragraph, between `<!-- added: footnote printed at the foot of p. N -->` and `<!-- /float -->`. The footnote itself is book text.
- Formulas that the book prints as fractions in the running text (Bayes' rule, Cockcroft-Gault, TTKG, pH, hematocrit) are written on one line with a picture below. Check the picture before you use one.
- Inside a table, words in the form `*(added: ...)*` are NOT book text. They only say how a printed cell spans rows or columns (for example "one cell across steps 3, 4 and 5"), which a Markdown table cannot draw. Never quote them as the book. `*(added: over columns 2 to 4)*` in a heading cell = that shared heading stands over columns 2, 3 and 4 (the column's own heading follows after `<br>`). `*(added: same cell as the row above)*` = the text of the row above counts for this row too.
- `<u>...</u>` = printed underlined (in Tables 154-1 and 154-2 the underlined regimens are the authors' preferences).
- A few formulas that the book prints as drawings (for example the MELD score and the Cockcroft-Gault formula) were written out as text from the table picture. Before using a formula, check it in the table picture.
