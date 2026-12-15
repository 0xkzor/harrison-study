# prove.py [labels]: every column = exactly the printed lines in order, rows lie in separate strips of the page -> prove.json
import sys; _a=sys.argv[1:]; sys.path.insert(0,"C:/Users/ppriy/AppData/Local/Temp")
import resplit as Z; from resplit import *
def area(pg,S,lab):
    tl=[q for q in S if re.match(r"\s*TABLE\s+"+re.escape(lab)+r"(?!\d)",q["t"])]
    b=bar(pg,tl[0]["x0"]+3,tl[0]["y"]-3) if tl else None
    return b
def prove(f):
    s=open(f,encoding="utf8").read(); m=re.search(r"TABLE (\S+?), printed.*?PDF p\. (\d+)",s); lab,p=m[1],int(m[2]); pg=d[p-1]
    if p not in brk.cache: brk.cache.clear(); brk.cache[p]=segs(pg)
    S=brk.cache[p]; b=area(pg,S,lab)
    if b: S=[q for q in S if b.x0-3<=q["x0"]<=b.x1 and q["y"]>b.y1-1]
    L=[l for l in s.split("\n") if l.startswith("|") and not re.match(r"^\|[-|: ]+\|$",l)]
    if not L: return lab,p,"nogrid",[]
    rows=[cells(l) for l in L]; n=max(map(len,rows)); used=set(); xs=[[] for _ in range(n)]; nm=0
    for r,row in enumerate(rows):
        for c,t in enumerate(row):
            shared_head="(added: over" in t
            t=re.sub(r"\*\(added: [^)]*\)\*|</?u>","",t)
            if not t.strip(): continue
            pa=match(t,S,used)
            if pa is None and r==0 and shared_head:   # heading printed over several columns: match its lines one by one
                ps=[match(x,S,used) for x in t.split("<br>") if x.strip()]
                if all(ps):
                    for q in ps[-1]: xs[c].append((q["x0"],q["x1"],r,q["y"],q["y"]))
                    used|={id(z) for q in ps for z in q}; continue
            if pa is None: nm+=1; continue
            used|={id(q) for q in pa}; xs[c].append((min(q["x0"] for q in pa),max(q["x1"] for q in pa),r,min(q["y"] for q in pa),max(q["y"] for q in pa)))
    # strips: rows must not overlap vertically (matched cells)
    by=collections.defaultdict(list)
    for c in range(n):
        for x0,x1,r,a,z in xs[c]: by[r].append((a,z,c))
    why=[]
    if nm: why.append("nomatch %d"%nm)
    rr=sorted(by); bx={r:(min(v[0] for c in range(n) for v in xs[c] if v[2]==r),max(v[1] for c in range(n) for v in xs[c] if v[2]==r)) for r in by}
    prev=[]; px=-1; lx=-1; shared=0
    for r in rr:
        a=min(v[0] for v in by[r]); have={c for _,_,c in by[r]}
        if prev and a<=max(max(v[0] for v in by[q]) for q in prev)-1 and (bx[r][0]>px-1 or n==1 and bx[r][0]>lx+60): prev=[]; px=-1   # the list goes on in the next printed column
        px=max(px,bx[r][1]); lx=bx[r][0]
        for q in prev:
            t=[v for v in by[q] if v[1]>=a+1]
            if not t: continue
            # a tall cell may stand beside later rows only if those rows have nothing in its column
            if a>=max(min(v[0] for v in by[q]),0)+1 and all(v[2] not in have for v in t): shared+=1
            else: why.append("rows overlap r%d"%r); break
        prev.append(r)
    # columns: the x ranges of one column must stay left of the next column's
    for c in range(n-1):
        for nx in range(c+1,n):
            if xs[c] and xs[nx]:
                lo=sorted(v[0] for v in xs[nx])[len(xs[nx])//2]; o=[v for v in xs[c] if v[0]>=lo-2]
                if o: why.append("col %d/%d order"%(c,nx))
    # nothing printed inside the grid may be missing
    allk=key(TAG.sub(' ',lone(s)))
    if by:
        y0=min(v[0] for r in by.values() for v in r); y1=max(v[1] for r in by.values() for v in r)
        lost=[q["t"][:40] for q in S if id(q) not in used and y0-1<=q["y"]<=y1+1 and q["k"] and q["k"] not in allk]
        if lost and not nm: why.append("not in md: "+" / ".join(lost[:4]))
    return lab,p,"ok" if not why else "open",why
if __name__=="__main__":
    out=[]
    for f in sorted(glob.glob(R+"/tables/*/*.md")):
        s=open(f,encoding="utf8").read(); lab=re.search(r"TABLE (\S+?), printed",s)
        if not lab or (_a and lab[1] not in _a): continue
        try: r=prove(f)
        except Exception as e: r=(lab[1],0,"error",[repr(e)[:100]])
        out.append((f,)+r)
        if _a: print(r)
    if not _a: json.dump(out,open(T+"/prove.json","w",encoding="utf8"),ensure_ascii=False)
    print(collections.Counter(o[3] for o in out)); print(collections.Counter(re.sub(r"\d+.*|:.*","",w) for o in out for w in o[4]))
