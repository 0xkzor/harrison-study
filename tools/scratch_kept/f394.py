import json
T='<sub>4</sub>'; U='<sub>3</sub>'
old=(f"**TABLE 394-1 Characteristics of Circulating T{T} and T{U} HORMONE PROPERTY T{T} T{U} Serum concentrations**\n\n|  |  |  |\n|---|---|---|\n"
"| Total hormone<br>Fraction of total hormone in the unbound form Unbound (free) hormone | 8 μg/dL<br>0.02%<br>21 × 10<sup>–12</sup>M | 0.14 μg/dL 0.3%<br>6 × 10<sup>–12</sup>M |")
new=(f"**TABLE 394-1 Characteristics of Circulating T{T} and T{U}**\n\n| HORMONE PROPERTY | T{T} | T{U} |\n|---|---|---|\n| Serum concentrations |  |  |\n"
"| Total hormone | 8 μg/dL | 0.14 μg/dL |\n| Fraction of total hormone in the unbound form | 0.02% | 0.3% |\n| Unbound (free) hormone | 21 × 10<sup>–12</sup>M | 6 × 10<sup>–12</sup>M |")
fx=json.load(open('tools/table_fixes.json',encoding='utf8'))
fx.append({"table":"394-1","old":old,"new":new,"why":"column heads had been read into the title; serum-concentration lines one row each (picture p. 3067)"})
json.dump(fx,open('tools/table_fixes.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
