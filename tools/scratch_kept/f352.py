import json,glob
p=glob.glob('tables/*/ch352_table352-2.md')[0]; t=open(p,encoding='utf8').read()
a=t.index('|  | HISTOLOGIC ACTIVITY'); b=t.index('\n\n',a)
new="""| HISTOLOGIC FEATURE | HAI<sup>a</sup>: SEVERITY | HAI: SCORE | METAVIR<sup>b</sup>: SEVERITY | METAVIR: SCORE |
|---|---|---|---|---|
| **Necroinflammatory Activity (grade)** |  |  |  |  |
| Periportal necrosis, including piecemeal necrosis and/or bridging necrosis (BN) | None<br>Mild<br>Mild/moderate<br>Moderate<br>Severe | 0<br>1<br>2<br>3<br>4 | None<br>Mild<br>Moderate<br>Severe<br>Bridging necrosis | 0<br>1<br>2<br>3<br>Yes<br>No |
| Intralobular necrosis<br>Confluent | —None<br>—Focal<br>—Zone 3 some<br>—Zone 3 most<br>—Zone 3 + BN few<br>—Zone 3 + BN multiple<br>—Panacinar/multiacinar | 0<br>1<br>2<br>3<br>4<br>5<br>6 | None or mild<br>Moderate<br>Severe | 0<br>1<br>2 |
| Focal | —None<br>—≤1 focus/10× field<br>—2–4 foci/10× field<br>—5–10 foci/10× field<br>—>10 foci/10× field | 0<br>1<br>2<br>3<br>4 |  |  |
| Portal inflammation | None<br>Mild<br>Moderate<br>Moderate/marked<br>Marked | 0<br>1<br>2<br>3<br>4 |  |  |
|  | Total | 0–18 | A0–A3<sup>c</sup> |  |
| **Fibrosis (stage)** |  |  |  |  |
| None |  | 0 | F0 |  |
| Portal fibrosis—some |  | 1 | F1 |  |
| Portal fibrosis—most |  | 2 | F1 |  |
| Bridging fibrosis—few |  | 3 | F2 |  |
| Bridging fibrosis—many |  | 4 | F3 |  |
| Incomplete cirrhosis |  | 5 | F4 |  |
| Cirrhosis |  | 6 | F4 |  |
|  | Total | 6 | 4 |  |"""
# header: original letters = "HISTOLOGIC ACTIVITY INDEX (HAI)" a METAVIR b ... ; keep exact letters:
new=new.replace("| HISTOLOGIC FEATURE | HAI<sup>a</sup>: SEVERITY | HAI: SCORE | METAVIR<sup>b</sup>: SEVERITY | METAVIR: SCORE |",
 "|  | HISTOLOGIC ACTIVITY INDEX (HAI)<sup>a</sup> *(added: over the next 2 columns)* |  | METAVIR<sup>b</sup> *(added: over the next 2 columns)* |  |\n|---|---|---|---|---|\n| HISTOLOGIC FEATURE | SEVERITY | SCORE | SEVERITY | SCORE |",1)
new=new.replace("|  |\n|---|---|---|---|---|\n| **Necro","|  |\n| **Necro",1)
fx=json.load(open('tools/table_fixes.json',encoding='utf8'))
fx.append({"table":"352-2","old":t[a:b],"new":new,"why":"listed grades each on their own line, Total rows as printed, fibrosis one row per stage (picture p. 2717)"})
json.dump(fx,open('tools/table_fixes.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print(new[:400])
