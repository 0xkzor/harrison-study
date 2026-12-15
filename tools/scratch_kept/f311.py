import json,glob
p=glob.glob('tables/*/ch311_table311-2.md')[0]; t=open(p,encoding='utf8').read()
fx=json.load(open('tools/table_fixes.json',encoding='utf8'))
def add(old,new,why):
    assert t.count(old)==1,old[:60]; fx.append({"table":"311-2","old":old,"new":new,"why":why})
a=t.index('| Oxygenation'); b=t.index('\n',a)
add(t[a:b],"| Oxygenation<br>If FIo<sub>2</sub> >0.5, use (A – a) Do<sub>2</sub> | ≥500 | 350–499 | 200–349 |  | <200 |  |  |  |  |\n| If FIo<sub>2</sub> ≤0.5, use Pao<sub>2</sub> |  |  |  |  | >70 | 61–70 |  | 55–60 | <55 |",
 "oxygenation: the FIo2 >0.5 and ≤0.5 lines each get their own row so every value sits on its line (picture p. 2335)")
a=t.index('| EYE OPENING'); b=t.index('\n\n',a)
add(t[a:b],"""| EYE OPENING | VERBAL (NONINTUBATED) | VERBAL (INTUBATED) | MOTOR ACTIVITY |
|---|---|---|---|
| 4—Spontaneous | 5—Oriented and talks | 5—Seems able to talk | 6—Verbal command |
| 3—Verbal stimuli | 4—Disoriented and talks | 3—Questionable ability to talk | 5—Localizes to pain |
| 2—Painful stimuli | 3—Inappropriate words | 1—Generally unresponsive | 4—Withdraws from pain |
| 1—No response | 2—Incomprehensible sounds<br>1—No response |  | 3—Decorticate<br>2—Decerebrate<br>1—No response |""","Glasgow block: 4 real columns, each listed grade on its own line")
a=t.index('| AGE, YEARS'); b=t.index('\n\n',a)
add(t[a:b],"""| AGE, YEARS | SCORE |
|---|---|
| <45 | 0 |
| 45–54 | 2 |
| 55–64 | 3 |
| 65–74 | 5 |
| ≥75 | 6 |

| CHRONIC HEALTH (HISTORY OF CHRONIC CONDITIONS)<sup>d</sup> | SCORE |
|---|---|
| None | 0 |
| If patient is admitted after elective surgery | 2 |
| If patient is admitted after emergency surgery or for reason other than after elective surgery | 5 |""","age and chronic-health parts as two small 2-column tables; footnote d back on its heading")
json.dump(fx,open('tools/table_fixes.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
