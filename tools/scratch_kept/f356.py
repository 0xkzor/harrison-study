import json,glob
p=glob.glob('tables/*/ch356_table356-3.md')[0]; t=open(p,encoding='utf8').read()
a=t.index('| The Model for End-Stage'); b=t.index('| Online calculators')
e='<sub>e</sub>'
new=("| The Model for End-Stage Liver Disease (MELD) score, on a continuous scale, determines allocation of the remainder of donor organs<sup>b</sup>. |  |\n"
"| Candidates who are **at least 18 years old** at the time of registration receive an initial MELD score equal to:<br>"
f"1.33 (if female) + [4.56 × log{e}(bilirubin)] + [0.82 × (137 – sodium)] – [0.24 × (137 – sodium) × log{e}(bilirubin)] + [9.09 × log{e}(INR)] + [11.14 × log{e}(creatinine)] + [1.85 × (3.5 – albumin)] – [1.83 × (3.5 – albumin) × log{e}(creatinine)] + 6<br>"
"Candidates who are currently **at least 12 years** old and were less than 18 years old at the time of registration receive a MELD score equal to:<br>"
f"[4.56 × log{e}(bilirubin)] + [0.82 × (137 – sodium)] – [0.24 × 137 – sodium) × log{e}(bilirubin)] + [9.09 × log{e}(INR)] + 11.14 × log{e}(creatinine)] + [1.85 × (3.5 – albumin)] – [1.83 × (3.5 – albumin)] – [1.83 × (3.5 – albumin) × log{e}(creatinine)] + 7.33<br>"
"The **PELD calculator is for candidates under the age of 12.** |  |\n")
fx=json.load(open('tools/table_fixes.json',encoding='utf8'))
fx.append({"table":"356-3","old":t[a:b],"new":new,"equation":True,"why":"MELD formulas were split across two cells mid-line; written out line by line from the picture p. 2763 (printed brackets kept as printed)"})
json.dump(fx,open('tools/table_fixes.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
