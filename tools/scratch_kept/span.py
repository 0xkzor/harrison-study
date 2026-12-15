# group headings without a span note: measure from the rule under the heading which columns it covers
import sys; sys.path.insert(0,"C:/Users/ppriy/AppData/Local/Temp")
from b12 import *
import glob,re,json,layout
D=layout._pdf(); R_="C:/Users/ppriy/Downloads/harrison-study/tables/*/*.md"
pl=lambda s: re.sub(r"\s+"," ",re.sub(r"<br>|&emsp;"," ",re.sub(r"\s*\*\(added: [^)]*\)\*|</?su[bp]>|\*\*|\*","",s))).strip()
up=lambda s:(lambda t: len(t)>2 and sum(x.isupper() for x in t)/len(t)>.7)(re.sub(r"<[^>]+>|\W|\d|µ","",s))
def cells_(l): return [c.strip() for c in l.strip().strip("|").split("|")]
out=[]
for f in sorted(glob.glob(R_)):
    T=open(f,encoding="utf8").read(); L=T.split("\n"); g=[i for i,l in enumerate(L) if l.startswith("|")]
    if len(g)<4 or not L[g[1]].startswith("|---"): continue
    h,b=cells_(L[g[0]]),cells_(L[g[2]])
    if not(any(not c for c in h) and any(h) and sum(up(c) for c in b if c)>=max(1,sum(1 for c in b if c)*.6) and sum(1 for c in b if c)>1): continue
    if any("(added: over" in c for c in h): continue
    lab=re.search(r"TABLE (\d+-\d+)",T).group(1); p=int(re.search(r"PDF p\. (\d+)",T).group(1)); pg=D[p-1]
    # table area: below the title
    tt=[r for r in pg.search_for("TABLE "+lab)]; W_=pg.get_text("words")
    lines=[]
    for d in pg.get_drawings():
        r=d["rect"]
        for it in d["items"]:
            q=(it[1] if it[0]=="re" else None)
            if it[0]=="l": x0,x1=sorted((it[1].x,it[2].x)); y=it[1].y
            elif q is not None and q.height<3: x0,x1,y=q.x0,q.x1,q.y0
            else: continue
            if x1-x0>25 and (it[0]!="l" or abs(it[1].y-it[2].y)<1): lines.append((round(y,1),round(x0),round(x1)))
    res={}; WD=[w for w in W_]
    if not tt: out.append((lab,f,None,"no title")); continue
    y0=tt[0].y0+5; nz=lambda s: re.sub(r"\W","",s).lower()
    def phrase(s,ya,yb,xa=0,xb=999):
        w=[nz(x) for x in pl(s).split()]; w=[x for x in w if x]
        for i0,q in enumerate(WD):
            if ya<=q[1]<=yb and xa-3<=q[0]<=xb and nz(q[4])==w[0] and (len(w)<2 or (i0+1<len(WD) and nz(WD[i0+1][4])==w[1])):
                z=WD[i0:i0+len(w)]; z=[v for v in z if abs(v[1]-q[1])<12 and v[0]<xb+40]; return min(v[0] for v in z),q[1],max(v[2] for v in z),q[3]
    for i,c in enumerate(h):
        if not c: continue
        r=phrase(c,y0-3,y0+90)
        if not r: res[i]=("not found",); continue
        cx=(r[0]+r[2])/2; ys=sorted({y for y,a,z in lines if r[3]-4<y<r[3]+24})
        ok=None
        for y in ys:
            sg=sorted({(a,z) for yy,a,z in lines if abs(yy-y)<1.2})
            # join touching pieces around cx
            cur=[s for s in sg if s[0]-3<=cx<=s[1]+3]
            if not cur: continue
            a,z=min(s[0] for s in cur),max(s[1] for s in cur); ch=True
            while ch:
                ch=False
                for s in sg:
                    if s[1]>=a-2 and s[0]<a: a=s[0]; ch=True
                    if s[0]<=z+2 and s[1]>z: z=s[1]; ch=True
            ok=(y,a,z); break
        if not ok: res[i]=("no rule",round(r[0]),round(r[2])); continue
        y,a,z=ok; cov=[]
        for k,s in enumerate(b):
            if s and phrase(s,y-2,y+48,a-2,z): cov.append(k)
        res[i]=(a,z,cov)
    out.append((lab,f,h,res))
json.dump(out,open("span.json","w",encoding="utf8"),ensure_ascii=False)
for lab,f,h,res in out:
    b=None
    if h is None: print(lab,res); continue
    L=[l for l in open(f,encoding="utf8").read().split("\n") if l.startswith("|")]; b=cells_(L[2])
    for i,v in res.items(): print(lab,f[-6:-3],"|",i,pl(h[i])[:38],"|",v[:2],v[2] if len(v)>2 and isinstance(v[2],list) else v, "|",len(b),[pl(x)[:12] for x in b])
