# pairsup.py: rows holding lists whose lines stand side by side in 2+ columns (each line is really its own row)
import sys,json; sys.path.insert(0,"C:/Users/ppriy/AppData/Local/Temp"); _a=sys.argv[1:]; sys.argv=["x"]
from prove import *
def items(f):
    s=open(f,encoding="utf8").read(); m=re.search(r"TABLE (\S+?), printed.*?PDF p\. (\d+)",s); lab,p=m[1],int(m[2]); pg=d[p-1]
    if p not in brk.cache: brk.cache.clear(); brk.cache[p]=segs(pg)
    S=brk.cache[p]; b=area(pg,S,lab)
    if b: S=[q for q in S if b.x0-3<=q["x0"]<=b.x1 and q["y"]>b.y1-1]
    L=[(i,l) for i,l in enumerate(s.split("\n")) if l.startswith("|") and not re.match(r"^\|[-|: ]*---[-|: ]*\|$",l)]; used=set(); R_=[]
    for i,l in L:
        row=[]
        for t in cells(l):
            I=[]
            for x in t.split("<br>"):
                y=re.sub(r"\*\(added: [^)]*\)\*|</?u>","",x)
                if not y.strip(): continue
                pa=match(y,S,used)
                if pa: used|={id(q) for q in pa}; q0=min(pa,key=lambda q:(round(q["y"]),q["x0"])); I.append((x,q0["x0"],min(q["y"] for q in pa),max(q["y"] for q in pa)))
                else: I.append((x,None,None,None))
            row.append(I)
        R_.append((i,row))
    return lab,p,s,R_
if __name__=="__main__":
    out=[]
    for f in sorted(glob.glob(R+"/tables/*/*.md")):
        s=open(f,encoding="utf8").read(); m=re.search(r"TABLE (\S+?), printed",s)
        if not m or (_a and m[1] not in _a) or "<br>" not in s: continue
        try: lab,p,s,Q=items(f)
        except Exception as e: print("ERR",f[-30:],e); continue
        hit=[]
        for r,(i,row) in enumerate(Q[1:],1):
            g={}
            for c,I in enumerate(row):
                if len(I)>1 and all(x[2] for x in I): g[c]=tuple(x[2] for x in I)
            if len(g)<2: continue
            cs=list(g); ok=[c for c in cs if len(g[c])==max(map(len,g.values())) ]
            b=g[ok[0]]; al=[c for c in ok if all(abs(u-v)<1.6 for u,v in zip(g[c],b))]
            num=[c for c in al if sum(bool(re.search(r"\d",x[0])) or len(x[0])<9 for x in row[c])>=.6*len(row[c])]
            if len(al)>=2: hit.append((r,len(b),len(al),len(row),len(num)," // ".join(x[0][:22] for x in row[al[0]][:2])+" || "+" // ".join(x[0][:22] for x in row[al[-1]][:2])))
        if hit: out.append((f,lab,p,hit)); print("##",lab,p); [print("  ",h) for h in hit[:6]]
    print(len(out))
