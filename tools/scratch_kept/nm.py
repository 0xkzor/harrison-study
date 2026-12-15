import sys,json; sys.path.insert(0,"C:/Users/ppriy/AppData/Local/Temp")
import prove as P; from prove import *
D=json.load(open("C:/Users/ppriy/AppData/Local/Temp/prove.json",encoding="utf8"))
for f,lab,p,st,why in D:
    if st=="ok" or not any("nomatch" in w for w in why): continue
    pg=d[p-1]; brk.cache.clear(); S=segs(pg); b=area(pg,S,lab)
    if b: S=[q for q in S if b.x0-3<=q["x0"]<=b.x1 and q["y"]>b.y1-1]
    s=open(f,encoding="utf8").read(); L=[l for l in s.split("\n") if l.startswith("|") and not re.match(r"^\|[-|: ]+\|$",l)]
    used=set(); k=0
    for r,row in enumerate(map(cells,L)):
        for c,t in enumerate(row):
            t=re.sub(r"\*\(added: [^)]*\)\*|</?u>","",t)
            if not t.strip(): continue
            pa=match(t,S,used)
            if pa is None:
                k+=1
                if k<=6: print(lab,p,f"r{r} c{c}",t[:130])
                continue
            used|={id(q) for q in pa}
    print("  ==",lab,k)
