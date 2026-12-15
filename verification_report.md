# Verification report: whole book

Made automatically by `tools/stages.py report` on 2026-12-15 20:41. The visual checks (tables cell by cell, flagged pages, 50 random pages) are added by hand in section 5.

## 1. Totals

| Item | Count |
|---|---|
| PDF pages | 4273 |
| Pages with text | 4271 |
| Pages without any text (pictures only / blank) | 2 |
| Pages whose words differ between PDF and book files | 0 |
| Pages with a difference that was looked at and explained (`tools/explained_pages.json`) | 23 |
| Page-turn word joins explained (not errors) | 717 |
| Chapters | 505 |
| Chapters passing every automatic check | 505 |
| Words in chapters (PDF / book) | 3,815,002 / 3,815,255 |
| Tables | 1437 |
| Tables that failed the first automatic grid check (all looked at since) | 414 |
| Tables without a verdict yet | 0 |
| Figure pictures | 13015 |
| Embedded images (unique per page) / saved | 30348 / 30348 |

## 2. What each check means

- **build**: the chapter's book files have exactly the PDF's words (running text, headings, captions, tables), and the running text is in the same order, word for word.
- **pages**: every page of the chapter with text has its `[p. N]` marker.
- **refs**: every Figure/Table X-Y mentioned in the chapter whose number is this chapter has its picture/table file.
- **images**: on every page, unique embedded images = image files saved.
- **page words**: for every page, words printed on it = words the book files carry for it (words joined across a page turn are explained, not errors).

## 3. Per chapter

| Ch | Status | Build | Words | Tables (without verdict) | Pages unmarked | Refs missing | Pages differ | Image mismatch |
|---|---|---|---|---|---|---|---|---|
| 1 | PASS | PASS | 9628 | 0 (0) | 0 | 0 | 0 | 0 |
| 2 | PASS | PASS | 6802 | 2 (0) | 0 | 0 | 0 | 0 |
| 3 | PASS | PASS | 6869 | 2 (0) | 0 | 0 | 0 | 0 |
| 4 | PASS | PASS | 10973 | 2 (0) | 0 | 0 | 0 | 0 |
| 5 | PASS | PASS | 5365 | 0 (0) | 0 | 0 | 0 | 0 |
| 6 | PASS | PASS | 4755 | 7 (0) | 0 | 0 | 0 | 0 |
| 7 | PASS | PASS | 4740 | 0 (0) | 0 | 0 | 0 | 0 |
| 8 | PASS | PASS | 6499 | 5 (0) | 0 | 0 | 0 | 0 |
| 9 | PASS | PASS | 3385 | 0 (0) | 0 | 0 | 0 | 0 |
| 10 | PASS | PASS | 5074 | 7 (0) | 0 | 0 | 0 | 0 |
| 11 | PASS | PASS | 8142 | 0 (0) | 0 | 0 | 0 | 0 |
| 12 | PASS | PASS | 5374 | 0 (0) | 0 | 0 | 0 | 0 |
| 13 | PASS | PASS | 20322 | 9 (0) | 0 | 0 | 0 | 0 |
| 14 | PASS | PASS | 8765 | 4 (0) | 0 | 0 | 0 | 0 |
| 15 | PASS | PASS | 6902 | 2 (0) | 0 | 0 | 0 | 0 |
| 16 | PASS | PASS | 4167 | 3 (0) | 0 | 0 | 0 | 0 |
| 17 | PASS | PASS | 4720 | 4 (0) | 0 | 0 | 0 | 0 |
| 18 | PASS | PASS | 9394 | 6 (0) | 0 | 0 | 0 | 0 |
| 19 | PASS | PASS | 4698 | 2 (0) | 0 | 0 | 0 | 0 |
| 20 | PASS | PASS | 3708 | 1 (0) | 0 | 0 | 0 | 0 |
| 21 | PASS | PASS | 7790 | 8 (0) | 0 | 0 | 0 | 0 |
| 22 | PASS | PASS | 5939 | 2 (0) | 0 | 0 | 0 | 0 |
| 23 | PASS | PASS | 5572 | 2 (0) | 0 | 0 | 0 | 0 |
| 24 | PASS | PASS | 3595 | 2 (0) | 0 | 0 | 0 | 0 |
| 25 | PASS | PASS | 2852 | 0 (0) | 0 | 0 | 0 | 0 |
| 26 | PASS | PASS | 3607 | 2 (0) | 0 | 0 | 0 | 0 |
| 27 | PASS | PASS | 4003 | 1 (0) | 0 | 0 | 0 | 0 |
| 28 | PASS | PASS | 5341 | 3 (0) | 0 | 0 | 0 | 0 |
| 29 | PASS | PASS | 5024 | 2 (0) | 0 | 0 | 0 | 0 |
| 30 | PASS | PASS | 6865 | 1 (0) | 0 | 0 | 0 | 0 |
| 31 | PASS | PASS | 6975 | 4 (0) | 0 | 0 | 0 | 0 |
| 32 | PASS | PASS | 9738 | 1 (0) | 0 | 0 | 0 | 0 |
| 33 | PASS | PASS | 12474 | 2 (0) | 0 | 0 | 0 | 0 |
| 34 | PASS | PASS | 16154 | 0 (0) | 0 | 0 | 0 | 0 |
| 35 | PASS | PASS | 5891 | 1 (0) | 0 | 0 | 0 | 0 |
| 36 | PASS | PASS | 8516 | 4 (0) | 0 | 0 | 0 | 0 |
| 37 | PASS | PASS | 8814 | 5 (0) | 0 | 0 | 0 | 0 |
| 38 | PASS | PASS | 7043 | 6 (0) | 0 | 0 | 0 | 0 |
| 39 | PASS | PASS | 3907 | 2 (0) | 0 | 0 | 0 | 0 |
| 40 | PASS | PASS | 2928 | 1 (0) | 0 | 0 | 0 | 0 |
| 41 | PASS | PASS | 2116 | 0 (0) | 0 | 0 | 0 | 0 |
| 42 | PASS | PASS | 3281 | 1 (0) | 0 | 0 | 0 | 0 |
| 43 | PASS | PASS | 2878 | 2 (0) | 0 | 0 | 0 | 0 |
| 44 | PASS | PASS | 8718 | 2 (0) | 0 | 0 | 0 | 0 |
| 45 | PASS | PASS | 927 | 0 (0) | 0 | 0 | 0 | 0 |
| 46 | PASS | PASS | 916 | 0 (0) | 0 | 0 | 0 | 0 |
| 47 | PASS | PASS | 3403 | 0 (0) | 0 | 0 | 0 | 0 |
| 48 | PASS | PASS | 5450 | 3 (0) | 0 | 0 | 0 | 0 |
| 49 | PASS | PASS | 11222 | 5 (0) | 0 | 0 | 0 | 0 |
| 50 | PASS | PASS | 1872 | 2 (0) | 0 | 0 | 0 | 0 |
| 51 | PASS | PASS | 3248 | 1 (0) | 0 | 0 | 0 | 0 |
| 52 | PASS | PASS | 5606 | 3 (0) | 0 | 0 | 0 | 0 |
| 53 | PASS | PASS | 3856 | 0 (0) | 0 | 0 | 0 | 0 |
| 54 | PASS | PASS | 7188 | 2 (0) | 0 | 0 | 0 | 0 |
| 55 | PASS | PASS | 6076 | 2 (0) | 0 | 0 | 0 | 0 |
| 56 | PASS | PASS | 17520 | 5 (0) | 0 | 0 | 0 | 0 |
| 57 | PASS | PASS | 4797 | 2 (0) | 0 | 0 | 0 | 0 |
| 58 | PASS | PASS | 10866 | 7 (0) | 0 | 0 | 0 | 0 |
| 59 | PASS | PASS | 3080 | 5 (0) | 0 | 0 | 0 | 0 |
| 60 | PASS | PASS | 8680 | 5 (0) | 0 | 0 | 0 | 0 |
| 61 | PASS | PASS | 17720 | 17 (0) | 0 | 0 | 0 | 0 |
| 62 | PASS | PASS | 6497 | 1 (0) | 0 | 0 | 0 | 0 |
| 63 | PASS | PASS | 9979 | 3 (0) | 0 | 0 | 0 | 0 |
| 64 | PASS | PASS | 8194 | 5 (0) | 0 | 0 | 0 | 0 |
| 65 | PASS | PASS | 3533 | 0 (0) | 0 | 0 | 0 | 0 |
| 66 | PASS | PASS | 6952 | 4 (0) | 0 | 0 | 0 | 0 |
| 67 | PASS | PASS | 9361 | 4 (0) | 0 | 0 | 0 | 0 |
| 68 | PASS | PASS | 5202 | 1 (0) | 0 | 0 | 0 | 0 |
| 69 | PASS | PASS | 6325 | 3 (0) | 0 | 0 | 0 | 0 |
| 70 | PASS | PASS | 6291 | 3 (0) | 0 | 0 | 0 | 0 |
| 71 | PASS | PASS | 8163 | 2 (0) | 0 | 0 | 0 | 0 |
| 72 | PASS | PASS | 4686 | 0 (0) | 0 | 0 | 0 | 0 |
| 73 | PASS | PASS | 6527 | 6 (0) | 0 | 0 | 0 | 0 |
| 74 | PASS | PASS | 4767 | 2 (0) | 0 | 0 | 0 | 0 |
| 75 | PASS | PASS | 9294 | 4 (0) | 0 | 0 | 0 | 0 |
| 76 | PASS | PASS | 8449 | 4 (0) | 0 | 0 | 0 | 0 |
| 77 | PASS | PASS | 21921 | 4 (0) | 0 | 0 | 0 | 0 |
| 78 | PASS | PASS | 24346 | 13 (0) | 0 | 0 | 0 | 0 |
| 79 | PASS | PASS | 9565 | 1 (0) | 0 | 0 | 0 | 0 |
| 80 | PASS | PASS | 11664 | 0 (0) | 0 | 0 | 0 | 0 |
| 81 | PASS | PASS | 11216 | 4 (0) | 0 | 0 | 0 | 0 |
| 82 | PASS | PASS | 3844 | 0 (0) | 0 | 0 | 0 | 0 |
| 83 | PASS | PASS | 16681 | 14 (0) | 0 | 0 | 0 | 0 |
| 84 | PASS | PASS | 8973 | 1 (0) | 0 | 0 | 0 | 0 |
| 85 | PASS | PASS | 11112 | 3 (0) | 0 | 0 | 0 | 0 |
| 86 | PASS | PASS | 6516 | 4 (0) | 0 | 0 | 0 | 0 |
| 87 | PASS | PASS | 9530 | 2 (0) | 0 | 0 | 0 | 0 |
| 88 | PASS | PASS | 4857 | 4 (0) | 0 | 0 | 0 | 0 |
| 89 | PASS | PASS | 10204 | 3 (0) | 0 | 0 | 0 | 0 |
| 90 | PASS | PASS | 2982 | 3 (0) | 0 | 0 | 0 | 0 |
| 91 | PASS | PASS | 3963 | 2 (0) | 0 | 0 | 0 | 0 |
| 92 | PASS | PASS | 10608 | 2 (0) | 0 | 0 | 0 | 0 |
| 93 | PASS | PASS | 4097 | 1 (0) | 0 | 0 | 0 | 0 |
| 94 | PASS | PASS | 6514 | 1 (0) | 0 | 0 | 0 | 0 |
| 95 | PASS | PASS | 9211 | 5 (0) | 0 | 0 | 0 | 0 |
| 96 | PASS | PASS | 4632 | 2 (0) | 0 | 0 | 0 | 0 |
| 97 | PASS | PASS | 4499 | 2 (0) | 0 | 0 | 0 | 0 |
| 98 | PASS | PASS | 6929 | 3 (0) | 0 | 0 | 0 | 0 |
| 99 | PASS | PASS | 7490 | 4 (0) | 0 | 0 | 0 | 0 |
| 100 | PASS | PASS | 6965 | 2 (0) | 0 | 0 | 0 | 0 |
| 101 | PASS | PASS | 3665 | 0 (0) | 0 | 0 | 0 | 0 |
| 102 | PASS | PASS | 5854 | 4 (0) | 0 | 0 | 0 | 0 |
| 103 | PASS | PASS | 10294 | 7 (0) | 0 | 0 | 0 | 0 |
| 104 | PASS | PASS | 10457 | 5 (0) | 0 | 0 | 0 | 0 |
| 105 | PASS | PASS | 15058 | 8 (0) | 0 | 0 | 0 | 0 |
| 106 | PASS | PASS | 1375 | 0 (0) | 0 | 0 | 0 | 0 |
| 107 | PASS | PASS | 10428 | 7 (0) | 0 | 0 | 0 | 0 |
| 108 | PASS | PASS | 6991 | 6 (0) | 0 | 0 | 0 | 0 |
| 109 | PASS | PASS | 9165 | 5 (0) | 0 | 0 | 0 | 0 |
| 110 | PASS | PASS | 9681 | 2 (0) | 0 | 0 | 0 | 0 |
| 111 | PASS | PASS | 5007 | 6 (0) | 0 | 0 | 0 | 0 |
| 112 | PASS | PASS | 7583 | 6 (0) | 0 | 0 | 0 | 0 |
| 113 | PASS | PASS | 11773 | 7 (0) | 0 | 0 | 0 | 0 |
| 114 | PASS | PASS | 3865 | 2 (0) | 0 | 0 | 0 | 0 |
| 115 | PASS | PASS | 12403 | 6 (0) | 0 | 0 | 0 | 0 |
| 116 | PASS | PASS | 10959 | 4 (0) | 0 | 0 | 0 | 0 |
| 117 | PASS | PASS | 5338 | 1 (0) | 0 | 0 | 0 | 0 |
| 118 | PASS | PASS | 9531 | 8 (0) | 0 | 0 | 0 | 0 |
| 119 | PASS | PASS | 7606 | 4 (0) | 0 | 0 | 0 | 0 |
| 120 | PASS | PASS | 6933 | 2 (0) | 0 | 0 | 0 | 0 |
| 121 | PASS | PASS | 8862 | 4 (0) | 0 | 0 | 0 | 0 |
| 122 | PASS | PASS | 4668 | 3 (0) | 0 | 0 | 0 | 0 |
| 123 | PASS | PASS | 16017 | 9 (0) | 0 | 0 | 0 | 0 |
| 124 | PASS | PASS | 6312 | 6 (0) | 0 | 0 | 0 | 0 |
| 125 | PASS | PASS | 10795 | 3 (0) | 0 | 0 | 0 | 0 |
| 126 | PASS | PASS | 15090 | 2 (0) | 0 | 0 | 0 | 0 |
| 127 | PASS | PASS | 8665 | 1 (0) | 0 | 0 | 0 | 0 |
| 128 | PASS | PASS | 4753 | 1 (0) | 0 | 0 | 0 | 0 |
| 129 | PASS | PASS | 8098 | 4 (0) | 0 | 0 | 0 | 0 |
| 130 | PASS | PASS | 11276 | 4 (0) | 0 | 0 | 0 | 0 |
| 131 | PASS | PASS | 12320 | 8 (0) | 0 | 0 | 0 | 0 |
| 132 | PASS | PASS | 2733 | 1 (0) | 0 | 0 | 0 | 0 |
| 133 | PASS | PASS | 12203 | 10 (0) | 0 | 0 | 0 | 0 |
| 134 | PASS | PASS | 6400 | 2 (0) | 0 | 0 | 0 | 0 |
| 135 | PASS | PASS | 6467 | 1 (0) | 0 | 0 | 0 | 0 |
| 136 | PASS | PASS | 7871 | 2 (0) | 0 | 0 | 0 | 0 |
| 137 | PASS | PASS | 7598 | 0 (0) | 0 | 0 | 0 | 0 |
| 138 | PASS | PASS | 5986 | 5 (0) | 0 | 0 | 0 | 0 |
| 139 | PASS | PASS | 4289 | 2 (0) | 0 | 0 | 0 | 0 |
| 140 | PASS | PASS | 9879 | 1 (0) | 0 | 0 | 0 | 0 |
| 141 | PASS | PASS | 15527 | 8 (0) | 0 | 0 | 0 | 0 |
| 142 | PASS | PASS | 8342 | 2 (0) | 0 | 0 | 0 | 0 |
| 143 | PASS | PASS | 10654 | 4 (0) | 0 | 0 | 0 | 0 |
| 144 | PASS | PASS | 5609 | 4 (0) | 0 | 0 | 0 | 0 |
| 145 | PASS | PASS | 5839 | 0 (0) | 0 | 0 | 0 | 0 |
| 146 | PASS | PASS | 4108 | 1 (0) | 0 | 0 | 0 | 0 |
| 147 | PASS | PASS | 7497 | 4 (0) | 0 | 0 | 0 | 0 |
| 148 | PASS | PASS | 12769 | 3 (0) | 0 | 0 | 0 | 0 |
| 149 | PASS | PASS | 14856 | 7 (0) | 0 | 0 | 0 | 0 |
| 150 | PASS | PASS | 6029 | 2 (0) | 0 | 0 | 0 | 0 |
| 151 | PASS | PASS | 8959 | 1 (0) | 0 | 0 | 0 | 0 |
| 152 | PASS | PASS | 10639 | 3 (0) | 0 | 0 | 0 | 0 |
| 153 | PASS | PASS | 9260 | 4 (0) | 0 | 0 | 0 | 0 |
| 154 | PASS | PASS | 8238 | 2 (0) | 0 | 0 | 0 | 0 |
| 155 | PASS | PASS | 5452 | 0 (0) | 0 | 0 | 0 | 0 |
| 156 | PASS | PASS | 3263 | 0 (0) | 0 | 0 | 0 | 0 |
| 157 | PASS | PASS | 3230 | 2 (0) | 0 | 0 | 0 | 0 |
| 158 | PASS | PASS | 6703 | 1 (0) | 0 | 0 | 0 | 0 |
| 159 | PASS | PASS | 5910 | 1 (0) | 0 | 0 | 0 | 0 |
| 160 | PASS | PASS | 8865 | 2 (0) | 0 | 0 | 0 | 0 |
| 161 | PASS | PASS | 8006 | 1 (0) | 0 | 0 | 0 | 0 |
| 162 | PASS | PASS | 5418 | 1 (0) | 0 | 0 | 0 | 0 |
| 163 | PASS | PASS | 3567 | 2 (0) | 0 | 0 | 0 | 0 |
| 164 | PASS | PASS | 6848 | 3 (0) | 0 | 0 | 0 | 0 |
| 165 | PASS | PASS | 4527 | 2 (0) | 0 | 0 | 0 | 0 |
| 166 | PASS | PASS | 14357 | 3 (0) | 0 | 0 | 0 | 0 |
| 167 | PASS | PASS | 3914 | 1 (0) | 0 | 0 | 0 | 0 |
| 168 | PASS | PASS | 5692 | 2 (0) | 0 | 0 | 0 | 0 |
| 169 | PASS | PASS | 3467 | 1 (0) | 0 | 0 | 0 | 0 |
| 170 | PASS | PASS | 8709 | 2 (0) | 0 | 0 | 0 | 0 |
| 171 | PASS | PASS | 7687 | 2 (0) | 0 | 0 | 0 | 0 |
| 172 | PASS | PASS | 4245 | 1 (0) | 0 | 0 | 0 | 0 |
| 173 | PASS | PASS | 5832 | 5 (0) | 0 | 0 | 0 | 0 |
| 174 | PASS | PASS | 5007 | 1 (0) | 0 | 0 | 0 | 0 |
| 175 | PASS | PASS | 5998 | 2 (0) | 0 | 0 | 0 | 0 |
| 176 | PASS | PASS | 9604 | 3 (0) | 0 | 0 | 0 | 0 |
| 177 | PASS | PASS | 4459 | 2 (0) | 0 | 0 | 0 | 0 |
| 178 | PASS | PASS | 1217 | 1 (0) | 0 | 0 | 0 | 0 |
| 179 | PASS | PASS | 3610 | 1 (0) | 0 | 0 | 0 | 0 |
| 180 | PASS | PASS | 3577 | 1 (0) | 0 | 0 | 0 | 0 |
| 181 | PASS | PASS | 4249 | 0 (0) | 0 | 0 | 0 | 0 |
| 182 | PASS | PASS | 10248 | 2 (0) | 0 | 0 | 0 | 0 |
| 183 | PASS | PASS | 25712 | 6 (0) | 0 | 0 | 0 | 0 |
| 184 | PASS | PASS | 11218 | 1 (0) | 0 | 0 | 0 | 0 |
| 185 | PASS | PASS | 4701 | 0 (0) | 0 | 0 | 0 | 0 |
| 186 | PASS | PASS | 11740 | 4 (0) | 0 | 0 | 0 | 0 |
| 187 | PASS | PASS | 8955 | 1 (0) | 0 | 0 | 0 | 0 |
| 188 | PASS | PASS | 3089 | 1 (0) | 0 | 0 | 0 | 0 |
| 189 | PASS | PASS | 4626 | 1 (0) | 0 | 0 | 0 | 0 |
| 190 | PASS | PASS | 4042 | 1 (0) | 0 | 0 | 0 | 0 |
| 191 | PASS | PASS | 6557 | 1 (0) | 0 | 0 | 0 | 0 |
| 192 | PASS | PASS | 10979 | 2 (0) | 0 | 0 | 0 | 0 |
| 193 | PASS | PASS | 3373 | 2 (0) | 0 | 0 | 0 | 0 |
| 194 | PASS | PASS | 10839 | 1 (0) | 0 | 0 | 0 | 0 |
| 195 | PASS | PASS | 6834 | 1 (0) | 0 | 0 | 0 | 0 |
| 196 | PASS | PASS | 11324 | 4 (0) | 0 | 0 | 0 | 0 |
| 197 | PASS | PASS | 11311 | 1 (0) | 0 | 0 | 0 | 0 |
| 198 | PASS | PASS | 4109 | 1 (0) | 0 | 0 | 0 | 0 |
| 199 | PASS | PASS | 3895 | 2 (0) | 0 | 0 | 0 | 0 |
| 200 | PASS | PASS | 5565 | 1 (0) | 0 | 0 | 0 | 0 |
| 201 | PASS | PASS | 3989 | 1 (0) | 0 | 0 | 0 | 0 |
| 202 | PASS | PASS | 2964 | 1 (0) | 0 | 0 | 0 | 0 |
| 203 | PASS | PASS | 6960 | 1 (0) | 0 | 0 | 0 | 0 |
| 204 | PASS | PASS | 9283 | 3 (0) | 0 | 0 | 0 | 0 |
| 205 | PASS | PASS | 5240 | 0 (0) | 0 | 0 | 0 | 0 |
| 206 | PASS | PASS | 6638 | 3 (0) | 0 | 0 | 0 | 0 |
| 207 | PASS | PASS | 5834 | 1 (0) | 0 | 0 | 0 | 0 |
| 208 | PASS | PASS | 70005 | 30 (0) | 0 | 0 | 0 | 0 |
| 209 | PASS | PASS | 4208 | 2 (0) | 0 | 0 | 0 | 0 |
| 210 | PASS | PASS | 6850 | 3 (0) | 0 | 0 | 0 | 0 |
| 211 | PASS | PASS | 4882 | 0 (0) | 0 | 0 | 0 | 0 |
| 212 | PASS | PASS | 3157 | 1 (0) | 0 | 0 | 0 | 0 |
| 213 | PASS | PASS | 3875 | 0 (0) | 0 | 0 | 0 | 0 |
| 214 | PASS | PASS | 4621 | 1 (0) | 0 | 0 | 0 | 0 |
| 215 | PASS | PASS | 23404 | 10 (0) | 0 | 0 | 0 | 0 |
| 216 | PASS | PASS | 5283 | 0 (0) | 0 | 0 | 0 | 0 |
| 217 | PASS | PASS | 4944 | 2 (0) | 0 | 0 | 0 | 0 |
| 218 | PASS | PASS | 3122 | 1 (0) | 0 | 0 | 0 | 0 |
| 219 | PASS | PASS | 3683 | 1 (0) | 0 | 0 | 0 | 0 |
| 220 | PASS | PASS | 4765 | 1 (0) | 0 | 0 | 0 | 0 |
| 221 | PASS | PASS | 3214 | 0 (0) | 0 | 0 | 0 | 0 |
| 222 | PASS | PASS | 5816 | 6 (0) | 0 | 0 | 0 | 0 |
| 223 | PASS | PASS | 5013 | 3 (0) | 0 | 0 | 0 | 0 |
| 224 | PASS | PASS | 5100 | 2 (0) | 0 | 0 | 0 | 0 |
| 225 | PASS | PASS | 3228 | 2 (0) | 0 | 0 | 0 | 0 |
| 226 | PASS | PASS | 5039 | 1 (0) | 0 | 0 | 0 | 0 |
| 227 | PASS | PASS | 4122 | 2 (0) | 0 | 0 | 0 | 0 |
| 228 | PASS | PASS | 4572 | 3 (0) | 0 | 0 | 0 | 0 |
| 229 | PASS | PASS | 11425 | 6 (0) | 0 | 0 | 0 | 0 |
| 230 | PASS | PASS | 6481 | 1 (0) | 0 | 0 | 0 | 0 |
| 231 | PASS | PASS | 15035 | 8 (0) | 0 | 0 | 0 | 0 |
| 232 | PASS | PASS | 6077 | 1 (0) | 0 | 0 | 0 | 0 |
| 233 | PASS | PASS | 6588 | 2 (0) | 0 | 0 | 0 | 0 |
| 234 | PASS | PASS | 7881 | 4 (0) | 0 | 0 | 0 | 0 |
| 235 | PASS | PASS | 7666 | 1 (0) | 0 | 0 | 0 | 0 |
| 236 | PASS | PASS | 4478 | 1 (0) | 0 | 0 | 0 | 0 |
| 237 | PASS | PASS | 1435 | 0 (0) | 0 | 0 | 0 | 0 |
| 238 | PASS | PASS | 3418 | 1 (0) | 0 | 0 | 0 | 0 |
| 239 | PASS | PASS | 4635 | 1 (0) | 0 | 0 | 0 | 0 |
| 240 | PASS | PASS | 5725 | 1 (0) | 0 | 0 | 0 | 0 |
| 241 | PASS | PASS | 6522 | 3 (0) | 0 | 0 | 0 | 0 |
| 242 | PASS | PASS | 6860 | 1 (0) | 0 | 0 | 0 | 0 |
| 243 | PASS | PASS | 2895 | 1 (0) | 0 | 0 | 0 | 0 |
| 244 | PASS | PASS | 7885 | 2 (0) | 0 | 0 | 0 | 0 |
| 245 | PASS | PASS | 4829 | 1 (0) | 0 | 0 | 0 | 0 |
| 246 | PASS | PASS | 9704 | 1 (0) | 0 | 0 | 0 | 0 |
| 247 | PASS | PASS | 5953 | 1 (0) | 0 | 0 | 0 | 0 |
| 248 | PASS | PASS | 18930 | 3 (0) | 0 | 0 | 0 | 0 |
| 249 | PASS | PASS | 6378 | 3 (0) | 0 | 0 | 0 | 0 |
| 250 | PASS | PASS | 6834 | 2 (0) | 0 | 0 | 0 | 0 |
| 251 | PASS | PASS | 4637 | 2 (0) | 0 | 0 | 0 | 0 |
| 252 | PASS | PASS | 5822 | 2 (0) | 0 | 0 | 0 | 0 |
| 253 | PASS | PASS | 1596 | 2 (0) | 0 | 0 | 0 | 0 |
| 254 | PASS | PASS | 1449 | 1 (0) | 0 | 0 | 0 | 0 |
| 255 | PASS | PASS | 1412 | 0 (0) | 0 | 0 | 0 | 0 |
| 256 | PASS | PASS | 3472 | 0 (0) | 0 | 0 | 0 | 0 |
| 257 | PASS | PASS | 1493 | 0 (0) | 0 | 0 | 0 | 0 |
| 258 | PASS | PASS | 6924 | 3 (0) | 0 | 0 | 0 | 0 |
| 259 | PASS | PASS | 4177 | 0 (0) | 0 | 0 | 0 | 0 |
| 260 | PASS | PASS | 2307 | 0 (0) | 0 | 0 | 0 | 0 |
| 261 | PASS | PASS | 4302 | 2 (0) | 0 | 0 | 0 | 0 |
| 262 | PASS | PASS | 2552 | 1 (0) | 0 | 0 | 0 | 0 |
| 263 | PASS | PASS | 1787 | 0 (0) | 0 | 0 | 0 | 0 |
| 264 | PASS | PASS | 10663 | 8 (0) | 0 | 0 | 0 | 0 |
| 265 | PASS | PASS | 14661 | 3 (0) | 0 | 0 | 0 | 0 |
| 266 | PASS | PASS | 1529 | 2 (0) | 0 | 0 | 0 | 0 |
| 267 | PASS | PASS | 5335 | 2 (0) | 0 | 0 | 0 | 0 |
| 268 | PASS | PASS | 4824 | 0 (0) | 0 | 0 | 0 | 0 |
| 269 | PASS | PASS | 4545 | 1 (0) | 0 | 0 | 0 | 0 |
| 270 | PASS | PASS | 5969 | 2 (0) | 0 | 0 | 0 | 0 |
| 271 | PASS | PASS | 4993 | 2 (0) | 0 | 0 | 0 | 0 |
| 272 | PASS | PASS | 7598 | 3 (0) | 0 | 0 | 0 | 0 |
| 273 | PASS | PASS | 4402 | 1 (0) | 0 | 0 | 0 | 0 |
| 274 | PASS | PASS | 3933 | 1 (0) | 0 | 0 | 0 | 0 |
| 275 | PASS | PASS | 4492 | 2 (0) | 0 | 0 | 0 | 0 |
| 276 | PASS | PASS | 1998 | 0 (0) | 0 | 0 | 0 | 0 |
| 277 | PASS | PASS | 2777 | 1 (0) | 0 | 0 | 0 | 0 |
| 278 | PASS | PASS | 1636 | 1 (0) | 0 | 0 | 0 | 0 |
| 279 | PASS | PASS | 3116 | 0 (0) | 0 | 0 | 0 | 0 |
| 280 | PASS | PASS | 7913 | 4 (0) | 0 | 0 | 0 | 0 |
| 281 | PASS | PASS | 5378 | 2 (0) | 0 | 0 | 0 | 0 |
| 282 | PASS | PASS | 2638 | 1 (0) | 0 | 0 | 0 | 0 |
| 283 | PASS | PASS | 2071 | 1 (0) | 0 | 0 | 0 | 0 |
| 284 | PASS | PASS | 15751 | 7 (0) | 0 | 0 | 0 | 0 |
| 285 | PASS | PASS | 5829 | 4 (0) | 0 | 0 | 0 | 0 |
| 286 | PASS | PASS | 13369 | 3 (0) | 0 | 0 | 0 | 0 |
| 287 | PASS | PASS | 6084 | 0 (0) | 0 | 0 | 0 | 0 |
| 288 | PASS | PASS | 17347 | 5 (0) | 0 | 0 | 0 | 0 |
| 289 | PASS | PASS | 3386 | 2 (0) | 0 | 0 | 0 | 0 |
| 290 | PASS | PASS | 7008 | 7 (0) | 0 | 0 | 0 | 0 |
| 291 | PASS | PASS | 6871 | 1 (0) | 0 | 0 | 0 | 0 |
| 292 | PASS | PASS | 7547 | 1 (0) | 0 | 0 | 0 | 0 |
| 293 | PASS | PASS | 6009 | 3 (0) | 0 | 0 | 0 | 0 |
| 294 | PASS | PASS | 9054 | 2 (0) | 0 | 0 | 0 | 0 |
| 295 | PASS | PASS | 2717 | 1 (0) | 0 | 0 | 0 | 0 |
| 296 | PASS | PASS | 6142 | 0 (0) | 0 | 0 | 0 | 0 |
| 297 | PASS | PASS | 7288 | 0 (0) | 0 | 0 | 0 | 0 |
| 298 | PASS | PASS | 12196 | 6 (0) | 0 | 0 | 0 | 0 |
| 299 | PASS | PASS | 6562 | 4 (0) | 0 | 0 | 0 | 0 |
| 300 | PASS | PASS | 7118 | 2 (0) | 0 | 0 | 0 | 0 |
| 301 | PASS | PASS | 2935 | 1 (0) | 0 | 0 | 0 | 0 |
| 302 | PASS | PASS | 4331 | 0 (0) | 0 | 0 | 0 | 0 |
| 303 | PASS | PASS | 9762 | 1 (0) | 0 | 0 | 0 | 0 |
| 304 | PASS | PASS | 7040 | 1 (0) | 0 | 0 | 0 | 0 |
| 305 | PASS | PASS | 3524 | 2 (0) | 0 | 0 | 0 | 0 |
| 306 | PASS | PASS | 1755 | 1 (0) | 0 | 0 | 0 | 0 |
| 307 | PASS | PASS | 3853 | 1 (0) | 0 | 0 | 0 | 0 |
| 308 | PASS | PASS | 5658 | 3 (0) | 0 | 0 | 0 | 0 |
| 309 | PASS | PASS | 5621 | 3 (0) | 0 | 0 | 0 | 0 |
| 310 | PASS | PASS | 2020 | 1 (0) | 0 | 0 | 0 | 0 |
| 311 | PASS | PASS | 8516 | 2 (0) | 0 | 0 | 0 | 0 |
| 312 | PASS | PASS | 4376 | 3 (0) | 0 | 0 | 0 | 0 |
| 313 | PASS | PASS | 5273 | 4 (0) | 0 | 0 | 0 | 0 |
| 314 | PASS | PASS | 7450 | 4 (0) | 0 | 0 | 0 | 0 |
| 315 | PASS | PASS | 8018 | 2 (0) | 0 | 0 | 0 | 0 |
| 316 | PASS | PASS | 6621 | 3 (0) | 0 | 0 | 0 | 0 |
| 317 | PASS | PASS | 8504 | 5 (0) | 0 | 0 | 0 | 0 |
| 318 | PASS | PASS | 9773 | 3 (0) | 0 | 0 | 0 | 0 |
| 319 | PASS | PASS | 10065 | 3 (0) | 0 | 0 | 0 | 0 |
| 320 | PASS | PASS | 7072 | 1 (0) | 0 | 0 | 0 | 0 |
| 321 | PASS | PASS | 12160 | 3 (0) | 0 | 0 | 0 | 0 |
| 322 | PASS | PASS | 12252 | 5 (0) | 0 | 0 | 0 | 0 |
| 323 | PASS | PASS | 4707 | 0 (0) | 0 | 0 | 0 | 0 |
| 324 | PASS | PASS | 3133 | 0 (0) | 0 | 0 | 0 | 0 |
| 325 | PASS | PASS | 6684 | 4 (0) | 0 | 0 | 0 | 0 |
| 326 | PASS | PASS | 17213 | 7 (0) | 0 | 0 | 0 | 0 |
| 327 | PASS | PASS | 7227 | 1 (0) | 0 | 0 | 0 | 0 |
| 328 | PASS | PASS | 6456 | 3 (0) | 0 | 0 | 0 | 0 |
| 329 | PASS | PASS | 4701 | 1 (0) | 0 | 0 | 0 | 0 |
| 330 | PASS | PASS | 5998 | 0 (0) | 0 | 0 | 0 | 0 |
| 331 | PASS | PASS | 3655 | 2 (0) | 0 | 0 | 0 | 0 |
| 332 | PASS | PASS | 5714 | 2 (0) | 0 | 0 | 0 | 0 |
| 333 | PASS | PASS | 11444 | 3 (0) | 0 | 0 | 0 | 0 |
| 334 | PASS | PASS | 9336 | 0 (0) | 0 | 0 | 0 | 0 |
| 335 | PASS | PASS | 25646 | 10 (0) | 0 | 0 | 0 | 0 |
| 336 | PASS | PASS | 10179 | 6 (0) | 0 | 0 | 0 | 0 |
| 337 | PASS | PASS | 18882 | 10 (0) | 0 | 0 | 0 | 0 |
| 338 | PASS | PASS | 6938 | 4 (0) | 0 | 0 | 0 | 0 |
| 339 | PASS | PASS | 7961 | 6 (0) | 0 | 0 | 0 | 0 |
| 340 | PASS | PASS | 2692 | 1 (0) | 0 | 0 | 0 | 0 |
| 341 | PASS | PASS | 3697 | 3 (0) | 0 | 0 | 0 | 0 |
| 342 | PASS | PASS | 3715 | 5 (0) | 0 | 0 | 0 | 0 |
| 343 | PASS | PASS | 7160 | 4 (0) | 0 | 0 | 0 | 0 |
| 344 | PASS | PASS | 10884 | 2 (0) | 0 | 0 | 0 | 0 |
| 345 | PASS | PASS | 3655 | 3 (0) | 0 | 0 | 0 | 0 |
| 346 | PASS | PASS | 9027 | 0 (0) | 0 | 0 | 0 | 0 |
| 347 | PASS | PASS | 7513 | 6 (0) | 0 | 0 | 0 | 0 |
| 348 | PASS | PASS | 3871 | 1 (0) | 0 | 0 | 0 | 0 |
| 349 | PASS | PASS | 5897 | 2 (0) | 0 | 0 | 0 | 0 |
| 350 | PASS | PASS | 26561 | 8 (0) | 0 | 0 | 0 | 0 |
| 351 | PASS | PASS | 7256 | 2 (0) | 0 | 0 | 0 | 0 |
| 352 | PASS | PASS | 28862 | 6 (0) | 0 | 0 | 0 | 0 |
| 353 | PASS | PASS | 2495 | 2 (0) | 0 | 0 | 0 | 0 |
| 354 | PASS | PASS | 8860 | 2 (0) | 0 | 0 | 0 | 0 |
| 355 | PASS | PASS | 10788 | 3 (0) | 0 | 0 | 0 | 0 |
| 356 | PASS | PASS | 8759 | 5 (0) | 0 | 0 | 0 | 0 |
| 357 | PASS | PASS | 11817 | 3 (0) | 0 | 0 | 0 | 0 |
| 358 | PASS | PASS | 4434 | 3 (0) | 0 | 0 | 0 | 0 |
| 359 | PASS | PASS | 11704 | 7 (0) | 0 | 0 | 0 | 0 |
| 360 | PASS | PASS | 24625 | 17 (0) | 0 | 0 | 0 | 0 |
| 361 | PASS | PASS | 6923 | 8 (0) | 0 | 0 | 0 | 0 |
| 362 | PASS | PASS | 10995 | 2 (0) | 0 | 0 | 0 | 0 |
| 363 | PASS | PASS | 7521 | 1 (0) | 0 | 0 | 0 | 0 |
| 364 | PASS | PASS | 3382 | 1 (0) | 0 | 0 | 0 | 0 |
| 365 | PASS | PASS | 3138 | 0 (0) | 0 | 0 | 0 | 0 |
| 366 | PASS | PASS | 2210 | 3 (0) | 0 | 0 | 0 | 0 |
| 367 | PASS | PASS | 6146 | 3 (0) | 0 | 0 | 0 | 0 |
| 368 | PASS | PASS | 8412 | 2 (0) | 0 | 0 | 0 | 0 |
| 369 | PASS | PASS | 2100 | 2 (0) | 0 | 0 | 0 | 0 |
| 370 | PASS | PASS | 14710 | 4 (0) | 0 | 0 | 0 | 0 |
| 371 | PASS | PASS | 5406 | 4 (0) | 0 | 0 | 0 | 0 |
| 372 | PASS | PASS | 13509 | 7 (0) | 0 | 0 | 0 | 0 |
| 373 | PASS | PASS | 2488 | 3 (0) | 0 | 0 | 0 | 0 |
| 374 | PASS | PASS | 12207 | 8 (0) | 0 | 0 | 0 | 0 |
| 375 | PASS | PASS | 14948 | 7 (0) | 0 | 0 | 0 | 0 |
| 376 | PASS | PASS | 1611 | 1 (0) | 0 | 0 | 0 | 0 |
| 377 | PASS | PASS | 6599 | 2 (0) | 0 | 0 | 0 | 0 |
| 378 | PASS | PASS | 2199 | 0 (0) | 0 | 0 | 0 | 0 |
| 379 | PASS | PASS | 7693 | 3 (0) | 0 | 0 | 0 | 0 |
| 380 | PASS | PASS | 3197 | 1 (0) | 0 | 0 | 0 | 0 |
| 381 | PASS | PASS | 4025 | 1 (0) | 0 | 0 | 0 | 0 |
| 382 | PASS | PASS | 8830 | 5 (0) | 0 | 0 | 0 | 0 |
| 383 | PASS | PASS | 7678 | 1 (0) | 0 | 0 | 0 | 0 |
| 384 | PASS | PASS | 5348 | 3 (0) | 0 | 0 | 0 | 0 |
| 385 | PASS | PASS | 2729 | 3 (0) | 0 | 0 | 0 | 0 |
| 386 | PASS | PASS | 7847 | 3 (0) | 0 | 0 | 0 | 0 |
| 387 | PASS | PASS | 3145 | 0 (0) | 0 | 0 | 0 | 0 |
| 388 | PASS | PASS | 3204 | 2 (0) | 0 | 0 | 0 | 0 |
| 389 | PASS | PASS | 6968 | 2 (0) | 0 | 0 | 0 | 0 |
| 390 | PASS | PASS | 3821 | 1 (0) | 0 | 0 | 0 | 0 |
| 391 | PASS | PASS | 6203 | 4 (0) | 0 | 0 | 0 | 0 |
| 392 | PASS | PASS | 12012 | 8 (0) | 0 | 0 | 0 | 0 |
| 393 | PASS | PASS | 5378 | 2 (0) | 0 | 0 | 0 | 0 |
| 394 | PASS | PASS | 7174 | 2 (0) | 0 | 0 | 0 | 0 |
| 395 | PASS | PASS | 4981 | 3 (0) | 0 | 0 | 0 | 0 |
| 396 | PASS | PASS | 8529 | 3 (0) | 0 | 0 | 0 | 0 |
| 397 | PASS | PASS | 8708 | 3 (0) | 0 | 0 | 0 | 0 |
| 398 | PASS | PASS | 15939 | 10 (0) | 0 | 0 | 0 | 0 |
| 399 | PASS | PASS | 4614 | 3 (0) | 0 | 0 | 0 | 0 |
| 400 | PASS | PASS | 9752 | 5 (0) | 0 | 0 | 0 | 0 |
| 401 | PASS | PASS | 4888 | 4 (0) | 0 | 0 | 0 | 0 |
| 402 | PASS | PASS | 6599 | 5 (0) | 0 | 0 | 0 | 0 |
| 403 | PASS | PASS | 21451 | 6 (0) | 0 | 0 | 0 | 0 |
| 404 | PASS | PASS | 6991 | 3 (0) | 0 | 0 | 0 | 0 |
| 405 | PASS | PASS | 5372 | 1 (0) | 0 | 0 | 0 | 0 |
| 406 | PASS | PASS | 2954 | 1 (0) | 0 | 0 | 0 | 0 |
| 407 | PASS | PASS | 7358 | 2 (0) | 0 | 0 | 0 | 0 |
| 408 | PASS | PASS | 5802 | 3 (0) | 0 | 0 | 0 | 0 |
| 409 | PASS | PASS | 7284 | 4 (0) | 0 | 0 | 0 | 0 |
| 410 | PASS | PASS | 5997 | 0 (0) | 0 | 0 | 0 | 0 |
| 411 | PASS | PASS | 9630 | 6 (0) | 0 | 0 | 0 | 0 |
| 412 | PASS | PASS | 3179 | 3 (0) | 0 | 0 | 0 | 0 |
| 413 | PASS | PASS | 6635 | 2 (0) | 0 | 0 | 0 | 0 |
| 414 | PASS | PASS | 6729 | 5 (0) | 0 | 0 | 0 | 0 |
| 415 | PASS | PASS | 11007 | 2 (0) | 0 | 0 | 0 | 0 |
| 416 | PASS | PASS | 18722 | 9 (0) | 0 | 0 | 0 | 0 |
| 417 | PASS | PASS | 9336 | 1 (0) | 0 | 0 | 0 | 0 |
| 418 | PASS | PASS | 6416 | 2 (0) | 0 | 0 | 0 | 0 |
| 419 | PASS | PASS | 17038 | 4 (0) | 0 | 0 | 0 | 0 |
| 420 | PASS | PASS | 6624 | 1 (0) | 0 | 0 | 0 | 0 |
| 421 | PASS | PASS | 12894 | 6 (0) | 0 | 0 | 0 | 0 |
| 422 | PASS | PASS | 20653 | 6 (0) | 0 | 0 | 0 | 0 |
| 423 | PASS | PASS | 19464 | 8 (0) | 0 | 0 | 0 | 0 |
| 424 | PASS | PASS | 8497 | 2 (0) | 0 | 0 | 0 | 0 |
| 425 | PASS | PASS | 12615 | 6 (0) | 0 | 0 | 0 | 0 |
| 426 | PASS | PASS | 4609 | 2 (0) | 0 | 0 | 0 | 0 |
| 427 | PASS | PASS | 2290 | 1 (0) | 0 | 0 | 0 | 0 |
| 428 | PASS | PASS | 9971 | 3 (0) | 0 | 0 | 0 | 0 |
| 429 | PASS | PASS | 5547 | 3 (0) | 0 | 0 | 0 | 0 |
| 430 | PASS | PASS | 9403 | 3 (0) | 0 | 0 | 0 | 0 |
| 431 | PASS | PASS | 3931 | 3 (0) | 0 | 0 | 0 | 0 |
| 432 | PASS | PASS | 2555 | 1 (0) | 0 | 0 | 0 | 0 |
| 433 | PASS | PASS | 6833 | 1 (0) | 0 | 0 | 0 | 0 |
| 434 | PASS | PASS | 9299 | 4 (0) | 0 | 0 | 0 | 0 |
| 435 | PASS | PASS | 16922 | 1 (0) | 0 | 0 | 0 | 0 |
| 436 | PASS | PASS | 17839 | 11 (0) | 0 | 0 | 0 | 0 |
| 437 | PASS | PASS | 7677 | 0 (0) | 0 | 0 | 0 | 0 |
| 438 | PASS | PASS | 13860 | 5 (0) | 0 | 0 | 0 | 0 |
| 439 | PASS | PASS | 5603 | 2 (0) | 0 | 0 | 0 | 0 |
| 440 | PASS | PASS | 4266 | 2 (0) | 0 | 0 | 0 | 0 |
| 441 | PASS | PASS | 10375 | 8 (0) | 0 | 0 | 0 | 0 |
| 442 | PASS | PASS | 11473 | 0 (0) | 0 | 0 | 0 | 0 |
| 443 | PASS | PASS | 2777 | 0 (0) | 0 | 0 | 0 | 0 |
| 444 | PASS | PASS | 2518 | 0 (0) | 0 | 0 | 0 | 0 |
| 445 | PASS | PASS | 2193 | 1 (0) | 0 | 0 | 0 | 0 |
| 446 | PASS | PASS | 15550 | 5 (0) | 0 | 0 | 0 | 0 |
| 447 | PASS | PASS | 12947 | 2 (0) | 0 | 0 | 0 | 0 |
| 448 | PASS | PASS | 5793 | 4 (0) | 0 | 0 | 0 | 0 |
| 449 | PASS | PASS | 8659 | 3 (0) | 0 | 0 | 0 | 0 |
| 450 | PASS | PASS | 5021 | 1 (0) | 0 | 0 | 0 | 0 |
| 451 | PASS | PASS | 8596 | 2 (0) | 0 | 0 | 0 | 0 |
| 452 | PASS | PASS | 6219 | 2 (0) | 0 | 0 | 0 | 0 |
| 453 | PASS | PASS | 11436 | 4 (0) | 0 | 0 | 0 | 0 |
| 454 | PASS | PASS | 7493 | 2 (0) | 0 | 0 | 0 | 0 |
| 455 | PASS | PASS | 11630 | 7 (0) | 0 | 0 | 0 | 0 |
| 456 | PASS | PASS | 4487 | 3 (0) | 0 | 0 | 0 | 0 |
| 457 | PASS | PASS | 20259 | 12 (0) | 0 | 0 | 0 | 0 |
| 458 | PASS | PASS | 7315 | 3 (0) | 0 | 0 | 0 | 0 |
| 459 | PASS | PASS | 8591 | 5 (0) | 0 | 0 | 0 | 0 |
| 460 | PASS | PASS | 12715 | 8 (0) | 0 | 0 | 0 | 0 |
| 461 | PASS | PASS | 2228 | 3 (0) | 0 | 0 | 0 | 0 |
| 462 | PASS | PASS | 5099 | 1 (0) | 0 | 0 | 0 | 0 |
| 463 | PASS | PASS | 19800 | 11 (0) | 0 | 0 | 0 | 0 |
| 464 | PASS | PASS | 7971 | 3 (0) | 0 | 0 | 0 | 0 |
| 465 | PASS | PASS | 4797 | 2 (0) | 0 | 0 | 0 | 0 |
| 466 | PASS | PASS | 3012 | 0 (0) | 0 | 0 | 0 | 0 |
| 467 | PASS | PASS | 3909 | 2 (0) | 0 | 0 | 0 | 0 |
| 468 | PASS | PASS | 6223 | 1 (0) | 0 | 0 | 0 | 0 |
| 469 | PASS | PASS | 4790 | 2 (0) | 0 | 0 | 0 | 0 |
| 470 | PASS | PASS | 11699 | 9 (0) | 0 | 0 | 0 | 0 |
| 471 | PASS | PASS | 11233 | 4 (0) | 0 | 0 | 0 | 0 |
| 472 | PASS | PASS | 10414 | 0 (0) | 0 | 0 | 0 | 0 |
| 473 | PASS | PASS | 2640 | 0 (0) | 0 | 0 | 0 | 0 |
| 474 | PASS | PASS | 6328 | 2 (0) | 0 | 0 | 0 | 0 |
| 475 | PASS | PASS | 7184 | 1 (0) | 0 | 0 | 0 | 0 |
| 476 | PASS | PASS | 7811 | 2 (0) | 0 | 0 | 0 | 0 |
| 477 | PASS | PASS | 4072 | 4 (0) | 0 | 0 | 0 | 0 |
| 478 | PASS | PASS | 3864 | 2 (0) | 0 | 0 | 0 | 0 |
| 479 | PASS | PASS | 19707 | 7 (0) | 0 | 0 | 0 | 0 |
| 480 | PASS | PASS | 6224 | 2 (0) | 0 | 0 | 0 | 0 |
| 481 | PASS | PASS | 10889 | 3 (0) | 0 | 0 | 0 | 0 |
| 482 | PASS | PASS | 3622 | 1 (0) | 0 | 0 | 0 | 0 |
| 483 | PASS | PASS | 8359 | 5 (0) | 0 | 0 | 0 | 0 |
| 484 | PASS | PASS | 13499 | 0 (0) | 0 | 0 | 0 | 0 |
| 485 | PASS | PASS | 11125 | 2 (0) | 0 | 0 | 0 | 0 |
| 486 | PASS | PASS | 5954 | 2 (0) | 0 | 0 | 0 | 0 |
| 487 | PASS | PASS | 7772 | 0 (0) | 0 | 0 | 0 | 0 |
| 488 | PASS | PASS | 6008 | 0 (0) | 0 | 0 | 0 | 0 |
| 489 | PASS | PASS | 17762 | 15 (0) | 0 | 0 | 0 | 0 |
| 490 | PASS | PASS | 1891 | 1 (0) | 0 | 0 | 0 | 0 |
| 491 | PASS | PASS | 7302 | 0 (0) | 0 | 0 | 0 | 0 |
| 492 | PASS | PASS | 4537 | 6 (0) | 0 | 0 | 0 | 0 |
| 493 | PASS | PASS | 2937 | 1 (0) | 0 | 0 | 0 | 0 |
| 494 | PASS | PASS | 11590 | 2 (0) | 0 | 0 | 0 | 0 |
| 495 | PASS | PASS | 6561 | 3 (0) | 0 | 0 | 0 | 0 |
| 496 | PASS | PASS | 5629 | 1 (0) | 0 | 0 | 0 | 0 |
| 497 | PASS | PASS | 7666 | 0 (0) | 0 | 0 | 0 | 0 |
| 498 | PASS | PASS | 12552 | 4 (0) | 0 | 0 | 0 | 0 |
| 499 | PASS | PASS | 4931 | 2 (0) | 0 | 0 | 0 | 0 |
| 500 | PASS | PASS | 5951 | 0 (0) | 0 | 0 | 0 | 0 |
| 501 | PASS | PASS | 4069 | 3 (0) | 0 | 0 | 0 | 0 |
| 502 | PASS | PASS | 5672 | 1 (0) | 0 | 0 | 0 | 0 |
| 503 | PASS | PASS | 9215 | 0 (0) | 0 | 0 | 0 | 0 |
| 504 | PASS | PASS | 5482 | 0 (0) | 0 | 0 | 0 | 0 |
| 505 | PASS | PASS | 4734 | 4 (0) | 0 | 0 | 0 | 0 |

## 4. STILL FAILING (the book is not done until this list is empty)

Nothing. Every automatic check passes.

## 5. Visual checks (by hand)

Every table has a verdict in `_build/table_visual.csv` (1352 tables): 65 compared or tested and left as they were, 438 corrected, 849 proven by measurement only, 0 still wrong. The note of each table says what was done: many corrected tables were compared with the picture by eye, others were solved from the exact printed positions and not viewed.
'MEASURED' means: the position of every printed line in the PDF was compared with the cell it stands in (nothing missing, columns and rows in order). Nobody looked at those one by one. A random sample of 18 of them was compared with the pictures: every value stood in its right cell; one indent was corrected.

Every fix is listed in `tools/table_fixes.json`. Before using a drug dose from any table, open its picture.

**Pages opened and compared with the book (2026-12-15)**

1. Flagged pages. Every page of the book is compared word by word with the files. Pages that still differ after that are listed with their reason in `tools/explained_pages.json` (23 pages). All were opened. No text is missing on them: the differences are, for example, letters drawn inside a picture or a formula that the book prints on several lines.
2. 50 random pages. For each one the blocks of the files were numbered on a picture of the printed page, to see the reading order, headings, tables and figures.
   PDF pages: 229 288 303 314 424 491 536 592 653 829 989 1062 1091 1102 1140 1200 1205 1391 1393 1503 1730 1880 2016 2031 2145 2192 2199 2209 2227 2242 2292 2302 2363 2394 2434 2644 2649 2726 2895 2947 2965 3118 3141 3145 3182 3296 3343 3495 3821 4023 (printed page = PDF page minus 43).
   - Reading order: right on all 50.
   - Four kinds of faults found. No words were missing, only their form was wrong. Each was then searched and fixed in the WHOLE book, not only on the page where it was seen:
     a. headings in bold italics (bacteria, viruses) or starting with a Greek letter stood as plain text (about 90);
     b. headings printed as "Pain • FREQUENCY": the second half stood in the text (about 80);
     c. the second line of the authors' names stood as a heading (91 chapters);
     d. a reference was cut in two before its year or volume number (25).

What this does not prove: the other pages were compared by program, not opened one by one.

## 6. Other references

Figures/Tables of OTHER chapters mentioned in a chapter but with no file are listed in `_build/checks/checks.json` (`refs_missing_other`); most point to online-only material.
