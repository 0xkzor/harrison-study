import json
old=[l for l in open('tables/12-endocrinology-and-metabolism/ch398_table398-8.md',encoding='utf8').read().split('\n') if l.startswith('| Combined pituitary')][0]
ab="Abbreviations: AVP, arginine vasopressin; TSH, thyroid-stimulating hormone."
new=("| Combined pituitary hormone deficiency (CPHD) | PROP-1 | Progressive development of CPHD in the order GH, PRL, TSH, LH/FSH, ACTH |\n"
"|  | HESX1 | CPHD and septo-optic dysplasia |\n|  | LHX3 | CPHD and limited neck rotation, sensorineural deafness |\n"
"|  | LHX4 | CPHD and cerebellar abnormalities |\n|  | SOX3 | CPHD and variable mental retardation |")
t=open('tables/12-endocrinology-and-metabolism/ch398_table398-9.md',encoding='utf8').read()
assert ab in old and t.count("| deficiency of POMC-derived peptides) |")==1
fx=json.load(open('tools/table_fixes.json',encoding='utf8'))
fx.append({"table":"398-8","old":old,"new":new,"to":"398-9","to_old":"| deficiency of POMC-derived peptides) |",
 "to_new":"| deficiency of POMC-derived peptides) |\n\n"+ab.strip(),
 "why":"side-by-side with 398-9: 398-9's abbreviations line was read into the CPHD cell; one row per gene; the line moved to 398-9 (picture p. 3111)"})
json.dump(fx,open('tools/table_fixes.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
