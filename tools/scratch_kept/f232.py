import json,glob
p=glob.glob('tables/*/ch232_table232-1.md')[0]; t=open(p,encoding='utf8').read()
a=t.index('| Mild to Moderate'); b=t.index('| **Severe')
old=t[a:b]
new=("| **Mild to Moderate B. microti Infection<sup>a</sup>** |  |\n"
"| Atovaquone (750 mg q12h PO) plus<br>Azithromycin (500 mg/d PO on day 1 followed by 250 mg/d PO on subsequent days) | Atovaquone (20 mg/kg q12h PO; maximum, 750 mg/dose) plus<br>Azithromycin (10 mg/kg qd PO on day 1 [maximum, 500 mg], 5 mg/kg qd PO thereafter [maximum, 250 mg]) |\n")
fx=json.load(open('tools/table_fixes.json',encoding='utf8'))
fx.append({"table":"232-1","old":old,"new":new,"why":"heading row 'Mild to Moderate ... Infection a' was glued into the first cell (picture p. 1823)"})
c=t.index('| Preferred<sup>d</sup>'); d=t.index('\n',c)
o2=t[c:d]
n2=(o2.replace('| Preferred<sup>d</sup>','| **Preferred<sup>d</sup>**').replace('qd PO) Alternative<sup>e,f</sup>','qd PO)<br>**Alternative<sup>e,f</sup>**')
 .replace('q6–8h PO) Consider','q6–8h PO)<br>Consider').replace('| Preferred<br>','| **Preferred**<br>').replace('[maximum, 500 mg]) Alternative<br>','[maximum, 500 mg])<br>**Alternative**<br>')
 .replace('650 mg/dose) Consider','650 mg/dose)<br>Consider').replace('followed by<br>10 mg/kg','followed by 10 mg/kg'))
assert n2.count('Consider')==2 and n2.count('<br>Consider')==2, n2
fx.append({"table":"232-1","old":o2,"new":n2,"why":"Preferred / Alternative / Consider exchange transfusion each on its own line, as printed"})
json.dump(fx,open('tools/table_fixes.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
