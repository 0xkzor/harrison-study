# brk.py [labels...]: measure every line joint inside table cells in the PDF and compare with the md (<br> or space)
import sys,re,os,glob,json,collections,pymupdf,unicodedata
R="C:/Users/ppriy/Downloads/harrison-study"; T=os.path.dirname(os.path.abspath(__file__))
d=pymupdf.open(json.load(open(R+"/tools/config.json",encoding="utf-8"))["pdf"])
sys.path.insert(0,R+"/tools"); import layout as _lay
TAG=re.compile(r"</?(?:sup|sub)>|<br>|&emsp;|\*|\\")
LONE=re.compile(r"(?:(?<=\s)|(?<=^)|(?<=>))[–—−‑?-](?=\s|<|$)")
def lone(t):
    """a sign that stands alone counts as a letter (same length); tags do not count as a border"""
    idx=[]; pl=""; i=0
    while i<len(t):
        m=re.match(r"</?(?:sup|sub)>|\*|\\\\",t[i:])
        if m: i+=m.end(); continue
        m=re.match(r"<br>|&emsp;",t[i:])
        if m: pl+=" "; idx.append(None); i+=m.end(); continue
        pl+=t[i]; idx.append(i); i+=1
    o=list(t)
    for m in LONE.finditer(pl):
        if idx[m.start()] is not None: o[idx[m.start()]]="\u0e01"
    return "".join(o)
def key(t): return "".join(c for c in unicodedata.normalize("NFKD",t).lower() if c.isalnum() and c not in "ˇ˘ʼˆ˜" or c in "<>≥≤=+%±×→↑↓")
def vrules(pg):
    v=[]
    for q in pg.get_drawings():
        for it in q["items"]:
            if it[0]=="l" and abs(it[1].x-it[2].x)<.6 and abs(it[1].y-it[2].y)>5: v.append((it[1].x,min(it[1].y,it[2].y),max(it[1].y,it[2].y)))
            elif it[0]=="re" and it[1].width<1.6 and it[1].height>5: v.append(((it[1].x0+it[1].x1)/2,it[1].y0,it[1].y1))
    return v
def segs(pg):
    out=[]; V=vrules(pg)
    cut=lambda xa,xb,y: any(xa-2.5<=x<=xb+2.5 and y0-1<=y-3<=y1+1 for x,y0,y1 in V)
    for b in _lay.fix_symbol(pg.get_text("dict",flags=pymupdf.TEXT_PRESERVE_WHITESPACE|pymupdf.TEXT_PRESERVE_LIGATURES))["blocks"]:
        for l in b.get("lines",[]):
            if abs(l["dir"][0]-1)>.01: continue
            cur=None
            for s in l["spans"]:
                if not s["text"].strip():
                    if cur: cur["t"]+=" "
                    continue
                x0,y0,x1,y1=s["bbox"]
                if cur and x0-cur["x1"]<7 and not (x0-cur["x1"]>.8 and cut(cur["x1"],x0,s["origin"][1])): 
                    cur["t"]+=s["text"]; cur["x1"]=x1
                    if s["size"]>cur["z"]+.3: cur["z"]=s["size"]; cur["y"]=s["origin"][1]
                else:
                    cur=dict(t=s["text"],x0=x0,x1=x1,y=s["origin"][1],z=s["size"],b="Bold" in s["font"] or "Bd" in s["font"]); out.append(cur)
    # merge neighbours on one visual line
    out.sort(key=lambda s:(round(s["y"]/4),s["x0"])); ch=True
    while ch:
        ch=False
        for a in out:
            for b in out:
                if a is not b and -1.5<b["x0"]-a["x1"]<4.5 and not cut(a["x1"],b["x0"],a["y"]) and abs(a["y"]-b["y"])<4.6 and b["x0"]>a["x0"] and (abs(a["y"]-b["y"])<.8 or min(a["z"],b["z"])<max(a["z"],b["z"])*.8):
                    if b["z"]>a["z"]+.3: a["z"],a["y"]=b["z"],b["y"]
                    a["t"]+=(" " if b["x0"]-a["x1"]>1.2 else "")+b["t"]; a["x1"]=b["x1"]; out.remove(b); ch=True; break
            if ch: break
    for s in out: s["k"]=key(lone(s["t"])); s["raw"]=re.sub(r"\s","",s["t"])
    return out
cache={}
def bar(pg,x,y):
    r=[q["rect"] for q in pg.get_drawings() if q.get("fill") and q["rect"].y0<=y<=q["rect"].y1 and q["rect"].x0<=x<=q["rect"].x1 and q["rect"].width>100 and q["rect"].height<120]
    return max(r,key=lambda r:r.width) if r else None
def match(cell,S,used):
    return match_(cell,S,used,30) or match_(cell,S,used,90)
def match_(cell,S,used,GAP):
    """list of segs whose keys concatenate to the cell key"""
    K=key(TAG.sub(" ",lone(cell)))
    S=[q for q in S if id(q) not in used]
    if not K:
        raw=re.sub(r"\s","",TAG.sub("",cell)); c=[q for q in S if q["raw"]==raw]
        return [min(c,key=lambda q:(q["y"],q["x0"]))] if c else None
    S=[q for q in S if q["k"]]; best=None
    for s in S:
        if id(s) in used or not K.startswith(s["k"]): continue
        path=[s]; rest=K[len(s["k"]):]
        while rest:
            q=path[-1]; c=[n for n in S if id(n) not in used and n not in path and n["y"]>q["y"]+3 and n["y"]-q["y"]<GAP and rest.startswith(n["k"]) and min(n["x1"],max(p["x1"] for p in path))-max(n["x0"],min(p["x0"] for p in path))>-2]
            if not c: break
            n=min(c,key=lambda n:(n["y"],abs(n["x0"]-q["x0"]))); path.append(n); rest=rest[len(n["k"]):]
        if not rest: return path
        if best is None or len(rest)<len(best[1]): best=(path,rest)
    return None
def joints(cell,path):
    """char positions in the cell text where each seg after the first starts"""
    cell=lone(cell); pos=[]; n=0; tot=0; i=0; ends=[]
    for s in path[:-1]: tot+=len(s["k"]); ends.append(tot)
    res=[]
    for e in ends:
        while n<e:
            m=TAG.match(cell,i)
            if m: i=m.end(); continue
            n+=len(key(cell[i])); i+=1
        # i just after the last letter of the seg: the joint runs to before next letter
        j=i
        while j<len(cell):
            m=TAG.match(cell,j)
            if m: j=m.end(); continue
            if key(cell[j]): break
            j+=1
        res.append((i,j))
    return res
if __name__=="__main__":
    only=set(sys.argv[1:]); rep=[]; st=collections.Counter()
    for f in sorted(glob.glob(R+"/tables/*/*.md")):
        s=open(f,encoding="utf8").read(); m=re.search(r"TABLE (\S+?), printed.*?PDF p\. (\d+)",s); lab,p=m[1],int(m[2])
        if only and lab not in only: continue
        pg=d[p-1]
        if p not in cache: cache.clear(); cache[p]=segs(pg)
        S=cache[p]; tl=[q for q in S if re.match(r"\s*TABLE\s+"+re.escape(lab)+r"(?!\d)",q["t"])]
        if tl:
            b=bar(pg,tl[0]["x0"]+3,tl[0]["y"]-3)
            if b: S=[q for q in S if q["x0"]>=b.x0-3 and q["x0"]<=b.x1 and q["y"]>b.y1-1]
        used=set(); cells=[]
        L=s.split("\n")
        for li,l in enumerate(L):
            if not l.startswith("|") or re.match(r"^\|[-| ]+\|$",l): continue
            for ci,c in enumerate(l.strip()[1:-1].split("|")):
                if not c.strip(): continue
                pa=match(c,S,used)
                if pa is None: st["nomatch"]+=1; rep.append(dict(f=f,lab=lab,p=p,li=li,ci=ci,c=c,bad="nomatch")); continue
                used|={id(q) for q in pa}; cells.append((li,ci,c,pa)); st["match"]+=1
        # normal pitch
        g=[round(b["y"]-a["y"],1) for _,_,_,pa in cells for a,b in zip(pa,pa[1:])]
        if not g: continue
        z=collections.Counter(round(q["z"],1) for _,_,_,pa in cells for q in pa).most_common(1)[0][0]
        base=min((v for v in g if v>z*.9),default=min(g)); base=min(base,round(z*1.125,1))
        byr=collections.defaultdict(list)
        for li,ci,c,pa in cells: byr[li].append((ci,pa[0]["y"],c))
        ys=[min(y for _,y,_ in v) for _,v in sorted(byr.items())]
        for li,v in byr.items():
            t=min(y for _,y,_ in v)
            o=[(ci,round(y-t,1),c[:40]) for ci,y,c in v if y-t>3]
            if o: rep.append(dict(f=f,lab=lab,p=p,li=li,bad="ROW",o=o,c=L[li])); st["ROW"]+=1
        o=[i for i in range(1,len(ys)) if ys[i]<ys[i-1]-3]
        if o: rep.append(dict(f=f,lab=lab,p=p,li=-1,bad="ORDER",n=len(o),c="")); st["ORDER"]+=1
        for li,ci,c,pa in cells:
            right=max([q["x1"] for _,cj,_,pb in cells if cj==ci for q in pb])
            for (i,j),a,b in zip(joints(c,pa),pa,pa[1:]):
                gap=b["y"]-a["y"]; para=gap>base*1.12; br="<br>" in c[i:j]
                w=len(b["t"].split()[0])/max(1,len(b["t"]))*(b["x1"]-b["x0"]); room=right-a["x1"]-w-2.5
                kind=None
                if para and not br and a["t"].rstrip()[-1:] in ",;" and b["t"].lstrip()[:1].islower(): st["comma"]+=1; continue
                if para and not br: kind="MISSING"
                elif not para and br: kind="EXTRA" if room<0 else "short"
                elif not para and not br and room>8: kind="forced?"
                if kind: rep.append(dict(f=f,lab=lab,p=p,li=li,ci=ci,c=c,i=i,j=j,bad=kind,gap=round(gap,1),base=base,room=round(room,1),a=a["t"][-30:],b=b["t"][:30]))
                st[kind or "ok"]+=1
    json.dump(rep,open(T+"/brk.json","w",encoding="utf8"),ensure_ascii=False)
    print(dict(st)); 
    for k in ("MISSING","EXTRA","short","forced?","nomatch","ROW","ORDER"):
        q=[r for r in rep if r["bad"]==k]; print(k,len(q),"in",len({r["lab"] for r in q}),"tables")
        if only: 
            for r in q[:30]: print("  ",r["lab"],r.get("gap"),r.get("base"),r.get("room"),repr(r.get("a")),"|",repr(r.get("b")),r["c"][:80] if k=="nomatch" else "")
