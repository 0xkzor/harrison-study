# vmerge.py [--write] [labels]: a cell that spans several rows was cut over those rows -> put its text back in the first one
import sys; sys.path.insert(0,"C:/Users/ppriy/AppData/Local/Temp")
from brk import *
WR="--write" in sys.argv; only={a for a in sys.argv[1:] if not a.startswith("--")}
def hrules(pg):
    h=[]
    for q in pg.get_drawings():
        for it in q["items"]:
            if it[0]=="l" and abs(it[1].y-it[2].y)<.6: h.append((it[1].y,min(it[1].x,it[2].x),max(it[1].x,it[2].x)))
            elif it[0]=="re":
                r=it[1]
                if r.height<3.2: h.append(((r.y0+r.y1)/2,r.x0,r.x1))
                elif q.get("fill") and r.width>15: h+= [(r.y0,r.x0,r.x1),(r.y1,r.x0,r.x1)]   # shaded band edges
    return h
out=[]
for f in sorted(glob.glob(R+"/tables/*/*.md")):
    s=open(f,encoding="utf8").read(); m=re.search(r"TABLE (\S+?), printed.*?PDF p\. (\d+)",s); lab,p=m[1],int(m[2])
    if only and lab not in only or lab in('352-6','222-5','361-4'): continue
    pg=d[p-1]
    if p not in cache: cache.clear(); cache[p]=(segs(pg),hrules(pg))
    S,H=cache[p]; tl=[q for q in S if re.match(r"\s*TABLE\s+"+re.escape(lab)+r"(?!\d)",q["t"])]
    if tl:
        b=bar(pg,tl[0]["x0"]+3,tl[0]["y"]-3)
        if b: S=[q for q in S if q["x0"]>=b.x0-3 and q["x0"]<=b.x1 and q["y"]>b.y1-1]
    L=s.split("\n"); used=set(); rows=[]; hdr=None
    for li,l in enumerate(L):
        if re.match(r"^\|[-| ]+\|$",l) and "---" in l: hdr=li-1; continue
        if not l.startswith("|"): continue
        r=[]
        for c in l.strip()[1:-1].split("|"):
            pa=match(c,S,used) if c.strip() else None
            if pa: used|={id(q) for q in pa}
            r.append([c,pa])
        rows.append([li,r])
    ch=[]
    for a in range(len(rows)-1):
        pass
    n=max(len(r) for _,r in rows) if rows else 0
    if n<2: continue
    for c in range(n):
        top=None
        for k,(li,r) in enumerate(rows):
            if c>=len(r): top=None; continue
            t,pa=r[c]
            if not t.strip(): continue          # blank: the cell above may go on
            if pa is None: top=None; continue
            if li<=hdr: top=None; continue
            if top is not None:
                tk,tp=top; y0,y1=tp[-1]["y"],pa[0]["y"]; x=(max(min(q["x0"] for q in tp),min(q["x0"] for q in pa))+min(max(q["x1"] for q in tp),max(q["x1"] for q in pa)))/2
                rule=any(y0<h<y1+1 and xa<=x<=xb for h,xa,xb in H)
                if not rule and 8<y1-y0<=9.45 and not (tp[-1]["b"]!=pa[0]["b"]):
                    ch.append((c,tk,k,round(y1-y0,1))); top=(tk,pa); continue
            top=(k,pa)
    if not ch: continue
    new={}
    R2=[[x[0] for x in r] for _,r in rows]
    for c,tk,k,g in ch:
        a,b=R2[tk][c].rstrip(),R2[k][c].strip(); R2[tk][c]=a+("" if re.search(r"[-/–—](?:\*\*)?$",a) else " ")+b+" "; R2[k][c]="  "
    N=list(L)
    for (li,r),r2 in zip(rows,R2):
        r2=[re.sub(r"\*\* \*\*"," ",re.sub(r"(?<=[-/–—])\*\*\*\*","",x)) for x in r2]
        N[li]=None if not any(x.strip() for x in r2) and any(x[0].strip() for x in r) else "|"+"|".join(r2)+"|"
    out.append(dict(f=f,lab=lab,p=p,old=s,new="\n".join(x for x in N if x is not None),ch=ch))
    print("##",lab,p,len(ch)); 
    for c,tk,k,g in ch[:8]: print("   col",c,g,repr(rows[tk][1][c][0][-60:]),"+",repr(rows[k][1][c][0][:60]))
json.dump(out,open(T+"/vmerge.json","w",encoding="utf8"),ensure_ascii=False); print(len(out),"parts")

if only:
    import difflib
    for o in out: print("\n".join(x[:700] for x in difflib.unified_diff(o["old"].split("\n"),o["new"].split("\n"),lineterm="",n=0) if not x.startswith(("---","+++","@@"))))
if WR:
    from rec import record
    record([(o["f"],o["lab"],o["old"],o["new"]) for o in out],"text of one tall cell that was cut over several rows put back together (no printed line between the pieces)")
