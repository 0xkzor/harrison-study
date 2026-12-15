p='PROGRESS.md'; s=open(p,encoding='utf8').read()
anchor="\n## Next (needs Claude, not scriptable)"
add='''  19. 05:24 all stages finished OK: build 495/505, 272 chapters pass every automatic check, 102 pages differ, push check 37,920 files / 2,500 MB / none over 50 MB. visual stage: 1 problem (398-8 move) because ch398 WAS rebuilt (wraprows_chapters.txt is space-separated; my "grep -x" check was wrong) and fix 15 had already joined 398-9's split rows; the move now anchors on the joined last row -> visual problems 0. Report re-run.
     No-hrules tables after the rebuild: the triage score now overstates faults (it counts list letters "a." as lowercase cell starts). Checked by eye: 411-4 matches except one split cell "17 | α-alkyl" (fixed). 61-11 shows the one pattern fix 15 does not cover: in nested lists a wrapped line is put one column further RIGHT (deeper indent) instead of under its own text, e.g. "a. Acanthosis nigricans (... other endocrine" / next row, next column "disorders, paraneoplastic)"; footnote letters a/c also sit in their own cell. NEXT: teach auto_table that pattern (only cell in a column right of the row above's last cell + the row above has an unclosed bracket or no closing punctuation), test on 61-11 and a few others, rebuild those chapters, then continue the eye check.
'''
s=s.replace(anchor,add+anchor,1)
open(p,'w',encoding='utf8',newline='\n').write(s)
