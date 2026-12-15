p='PROGRESS.md'; s=open(p,encoding='utf8').read()
anchor="\n## Next (needs Claude, not scriptable)"
add='''
  17. 05:15 the 193-chapter rebuild (fix 15) finished: 0 chapters went PASS -> FAIL, 0 FAIL -> PASS (still 495/505), tables not verified 394 -> 394 (fix 15 changes how rows are joined, not the word check), so nothing was put back. 05:16 started place -> front -> pagecheck -> checks -> visual -> manifest -> indexes -> report -> pushprep (log lines "wraprows: stage ..."). visual is now a real stage in tools/stages.py (runs tools/visual.py, logs its last line) and the report section 5 counts the verdicts. Backup _backup/stages.before-visual.py.
  18. Visual check, the whole ruled / no-vrules list is DONE (05:40). New tools: tools/brfix.py TABLE "note" "a|b" ... (adds a line break between two words inside a cell, letters unchanged); visual.py move fixes ("to": a side-by-side table's footnotes/source go to the table they belong to; both edits or none); "*(added: ...)*" notes are allowed in a fix (e.g. "over the next 2 columns" for a heading that spans columns, which markdown cannot draw) and are ignored by the letter check - they are the only words I add. Backup _backup/visual.before-addednote.py.
     Verdicts now: OK 3-2 59-1 59-3 374-2 416-6; FIXED 14-1 14-4 28-3 55-2 56-3 58-1 75-2 92-1 121-1 129-1 131-8 144-2 171-2 183-4 186-3 208-23 215-2 215-3 232-1 285-2 298-5 311-2 331-2 350-7 351-1 352-2 356-3 358-1 374-7 394-1 398-8 414-4 438-1 438-4 461-1 489-7; WRONG (Check line + picture kept) 78-5 402-4 407-1 420-1 470-4.
     Side-by-side tables fixed by moving text: 129-1 -> 129-2 (footnotes a-f + source), 208-23 -> 208-25 (footnote a + source), 398-8 -> 398-9 (abbreviations line). Table 374-7 (the one real build FAIL) now reads item by item like the picture.
     Formulas written from the picture ("equation", listed every run): 55-2 56-3 58-1 75-2 356-3 (MELD) 489-7 (Cockcroft-Gault).
     NEXT: the 370 no-hrules tables (rerun python tools/table_triage.py first; easiest = score 0 first), then flagged pages + 50 random pages.
'''
assert s.count(anchor)==1; s=s.replace(anchor,add+anchor)
open(p,'w',encoding='utf8',newline='\n').write(s)
