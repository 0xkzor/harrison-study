p="tools/listfix.py"; s=open(p,encoding="utf-8").read()
old="""        line = nonempty[0]
        for c in nonempty[1:]:
            line = glue(line, c)
        if items"""
new="""        line = nonempty[0]
        for c in nonempty[1:]:
            line = glue(line, c)
        if foot or (r[0].startswith("<sup>") and items):
            foot.append(line); continue     # table footnotes that were taken into the grid
        if items"""
assert s.count(old)==1; s=s.replace(old,new)
s=s.replace("cols = {}           # column -> list of items in the current section","cols = {}           # column -> list of items in the current section\nfoot = []           # --rows: footnote lines found inside the grid (put back under it)")
old2='new = "\\n".join(["|  |", "|---|"] + [f"| {x} |" for x in items])'
assert s.count(old2)==1
s=s.replace(old2, old2+"""
if foot:
    ft = foot[0]
    for x in foot[1:]:
        ft = glue(ft, x)
    new += "\\n\\n" + ft""")
open(p,"w",encoding="utf-8",newline="").write(s); print("ok")
