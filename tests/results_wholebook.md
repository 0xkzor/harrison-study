# 20-question test, whole book (2026-12-15)

Questions: tests/questions_wholebook.md (one per Part). Key: tests/answer_key_wholebook.md.
Answers: tests/run_wholebook/opus/ and tests/run_wholebook/haiku/ (qNN.md). Both models read CLAUDE_INSTRUCTIONS.md first and used only book/, tables/, images/ and the indexes (no PDF, no internet).

| Q | Chapter | Opus | Haiku |
|---|---|---|---|
| 1 | 13 | right | right |
| 2 | 42 | right | right |
| 3 | 71 | right | right |
| 4 | 87 | right | right |
| 5 | 224 | right | WRONG: said "not in the book" (it is: ch224_01, p. 1720) |
| 6 | 247 | right | right |
| 7 | 307 | right | right |
| 8 | 316 | right | right |
| 9 | 322 | right | right |
| 10 | 348 | right | right |
| 11 | 373 | right | right |
| 12 | 431 | right | right |
| 13 | 466 | right | right |
| 14 | 471 | right | WRONG: said the dose is not in the book (it is: ch471_02, p. 3721) |
| 15 | 473 | right | right |
| 16 | 479 | right | WRONG: missed the sentence naming cystic fibrosis, cancers, hemophilia, sickle cell (ch479_01, p. 3798) |
| 17 | 486 | right (gave both years the book prints) | right (same) |
| 18 | 488 | right | right |
| 19 | 492 | right | right |
| 20 | 498 | right | right |
| **Total** | | **20/20** | **17/20** |

All three Haiku misses: the text IS in the files and Haiku's search did not find it. No model invented an answer.
Advice for the student: use Opus (or Sonnet) for questions; with Haiku, ask it to search again before accepting "not in the book".

Things the test found in the repo (all settled 2026-12-15):
- index.md, book/<category>/index.md and abbreviations.md are written.
- Page markers of ch013: a figure or table of the next page stands between two paragraphs, so [p. 76] can come before [p. 75]; each marker is right for the text after it.
- ch471: antivenom reactions (with serum sickness) stand on p. 3719-3720 and the discharge warning on p. 3722; the markers there were corrected.
