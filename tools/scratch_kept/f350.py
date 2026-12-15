import json
fx=json.load(open('tools/table_fixes.json',encoding='utf8'))
fx.append({"table":"350-7","old":"| HAVRIX (GlaxoSmithKline) 1–18<br>≥19 | a 2<br>2 |","new":"| **HAVRIX (GlaxoSmithKline)<sup>a</sup>** |  |  |  |\n| 1–18<br>≥19 | 2<br>2 |","why":"heading row HAVRIX (footnote a) was glued into the first data row (picture p. 2705)"})
fx.append({"table":"351-1","old":"|  | DIRECT TOXIC EFFECT | a |  | IDIOSYNCRATIC<sup>a</sup> |  | OTHER<sup>a</sup> |",
 "new":"|  | DIRECT TOXIC EFFECT<sup>a</sup> *(added: over the next 2 columns)* |  | IDIOSYNCRATIC<sup>a</sup> *(added: over the next 3 columns)* |  |  | OTHER<sup>a</sup> |",
 "why":"group heads placed over their first column, footnote a back on DIRECT TOXIC EFFECT (picture p. 2710)"})
json.dump(fx,open('tools/table_fixes.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
