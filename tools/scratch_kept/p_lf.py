p="tools/listfix.py"; s=open(p,encoding="utf-8").read()
old="""for r in rows:
    nonempty"""
new="""def glue(a, b):
    if b.startswith(("<sup>", "<sub>")) or a.endswith("-"):
        return a + b
    return a + " " + b

if "--rows" in sys.argv:
    # one-column outline whose pieces were spread over columns: each row is one line
    for r in rows:
        nonempty = [c for c in r if c]
        if not nonempty:
            continue
        line = nonempty[0]
        for c in nonempty[1:]:
            line = glue(line, c)
        if items and not mark.match(line) and not line.startswith("**") and not items[-1].startswith("**"):
            items[-1] = glue(items[-1], line)
        else:
            items.append(line)
    rows = []

for r in rows:
    nonempty"""
assert s.count(old)==1; s=s.replace(old,new)
s=s.replace('usage: python tools/listfix.py TABLE "note" [--dry]','usage: python tools/listfix.py TABLE "note" [--dry] [--rows]\n--rows: a ONE-column outline whose pieces were spread over columns (each row = one line).')
open(p,"w",encoding="utf-8",newline="").write(s); print("ok")
