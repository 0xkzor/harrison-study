import sys; a=sys.argv[1:]; sys.argv=["x"]; sys.path.insert(0,"C:/Users/ppriy/AppData/Local/Temp")
from b2 import *
# print md rows of open tables: only rows with an unmatched cell or an overlap, next to the printed lines of that strip
P=json.load(open(T+"/prove.json",encoding="utf8"))
for f,lab,p,s,w in P:
    if s=="ok" or lab not in a: continue
    t=open(f,encoding="utf8").read(); pg=d[p-1]; S=segs(pg); b=area(pg,S,lab)
    if b: S=[q for q in S if b.x0-3<=q["x0"]<=b.x1 and q["y"]>b.y1-1]
    print("#####",lab,p,w)
    used=set(); rows=[l for l in t.split("\n") if l.startswith("|") and not re.match(r"^\|[-|: ]+\|$",l)]
    ov={int(re.search(r"r(\d+)",v)[1]) for v in w if v.startswith("rows")}
    for r,l in enumerate(rows):
        flag=[]; ys=[]
        for c in cells(l):
            x=re.sub(r"\*\(added: [^)]*\)\*","",c)
            if not x.strip(): flag.append("."); continue
            pa=match(x,S,used); 
            if pa: used|={id(q) for q in pa}; flag.append("%d"%pa[0]["y"])
            else: flag.append("X")
        if "X" in flag or r in ov or r+1 in ov: print("  r%d [%s]"%(r," ".join(flag)),l[:700])
    print("  -- printed, unmatched:")
    for q in S:
        if id(q) not in used and q["k"]: print("     y%d x%d-%d %s"%(q["y"],q["x0"],q["x1"],q["t"][:90]))
