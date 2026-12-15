# resplit.py: cut merged table rows at the printed height of each first-column label; letters never change
import sys; _a=sys.argv; sys.argv=["x","none"]
sys.path.insert(0,"C:/Users/ppriy/AppData/Local/Temp")
import brk; from brk import *
import rec; sys.argv=_a
CELL=lambda l: [c.strip() for c in l.strip().strip("|").split(" | ")] if " | " in l else [l.strip("| ")]
def cells(l):
    return [c.strip() for c in re.split(r"(?<!\\)\|",l.strip()[1:-1])]
def lines_of(pg,edges,y0,y1):
    """lines per column; a line that crosses a column edge goes to the column where it starts, marked wide"""
    S=segs(pg); cols=[[] for _ in edges[:-1]]
    for s in S:
        if not (y0<=s["y"]<=y1) or s["x0"]<edges[0]-3 or s["x0"]>edges[-1]: continue
        if not s["k"] and not s["raw"]: continue
        c=max(i for i in range(len(edges)-1) if s["x0"]>=edges[i]-2); s["c"]=c; cols[c].append(s)
    for c in cols: c.sort(key=lambda s:(s["y"],s["x0"]))
    return cols
def assign(rows,cols):
    """give every md cell its printed lines; returns {(r,c):[lines]} and problems"""
    out={}; bad=[]
    for c in range(len(cols)):
        L=[s for s in cols[c] if s["k"]]; i=0
        for r,row in enumerate(rows):
            K=key(TAG.sub(" ",lone(re.sub(r"\*\(added: [^)]*\)\*","",row[c])))) if c<len(row) else ""
            got=[]; k=K
            while k and i<len(L) and k.startswith(L[i]["k"]): got.append(L[i]); k=k[len(L[i]["k"]):]; i+=1
            if k:
                bad.append((r,c,k[:60],L[i]["t"][:50] if i<len(L) else None)); break
            out[r,c]=got
        else:
            if i<len(L): bad.append(("left",c,"",L[i]["t"][:50]))
    return out,bad
def cutcell(cell,path,groups,wk=1.27):
    """cut the md cell in pieces, one per group of lines; wrap = space, new item = <br>"""
    if not path: return ["" for _ in groups]
    cl=re.sub(r"^(?:<br>)+","",cell); pos=[0]+[(lambda m:(i+m.start() if m else j))(re.search(r"<br>|\s",cl[i:j])) for i,j in joints(cl,path)]+[len(cl)]
    if len(pos)!=len(path)+1: raise SystemExit("joint count %d %d %r"%(len(pos),len(path),cl[:80]))
    piece=[cl[pos[i]:pos[i+1]] for i in range(len(path))]; res=[]
    for g in groups:
        t=""; prev=None
        for i,s in enumerate(path):
            if id(s) not in g: continue
            p=re.sub(r"^(?:<br>|\s)+|(?:<br>|\s)+$","",piece[i]); glued=prev is not None and prev==i-1 and not re.search(r"(<br>|\s)$",piece[i-1]) and not re.match(r"<br>|\s",piece[i])
            if prev is None: t=p
            elif s["y"]-path[prev]["y"]<3: t+=" "+p
            elif s["y"]-path[prev]["y"]<(path[prev]["z"]*wk): t+=("" if glued else " ")+p
            else: t+="<br>"+p
            prev=i
        res.append(t)
    return res
def run(f,lab,p,edges=None,y0=None,y1=None,starts={},skip=(),auto=True,share=(),write=False,show=True,why="rows cut at the printed height of each label (measured in the PDF)",indent=True,only=None,para=False,wk=1.27,lc=0,top=False):
    """starts: {first-column row key fragment: [labels that begin a sub-row]}"""
    md=open(f,encoding="utf8").read(); ml=md.split("\n"); gi=[i for i,l in enumerate(ml) if l.startswith("|")]
    rows=[cells(ml[i]) for i in gi if not re.match(r"^\|[-|: ]+\|$",ml[i])]; idx=[i for i in gi if not re.match(r"^\|[-|: ]+\|$",ml[i])]
    pg=d[p-1]
    if edges is None: raise SystemExit("edges")
    if y0 is None:
        tl=[q for q in segs(pg) if re.match(r"\s*TABLE\s+"+re.escape(lab)+r"(?!\d)",q["t"])]; b=bar(pg,tl[0]["x0"]+3,tl[0]["y"]-3) if tl else None
        y0=b.y1-1 if b else (tl[0]["y"]+3 if tl else 0)
    cols=lines_of(pg,edges,y0 or 0,y1 or 9999); A,bad=assign(rows,cols)
    for b in bad: print("  MISMATCH",lab,p,b)
    new={}
    for r in range(1,len(rows)):
        if any((r,c) not in A for c in range(len(rows[r]))): continue
        if only and not any(o in ml[idx[r]] for o in only): continue
        if any(o in rows[r][0] for o in skip): continue
        L0=A[r,lc]; Y=[]
        want=next((v for k,v in starts.items() if k in rows[r][lc]),None)
        for i,s in enumerate(L0):
            if want is not None:
                if want=="ALL" and not (i and s["y"]-L0[i-1]["y"]<s["z"]*wk) or want!="ALL" and any(s["k"].startswith(key(lone(w))) for w in want): Y.append(s["y"])
            elif auto:
                if i and s["y"]-L0[i-1]["y"]<s["z"]*wk: continue
                n=sum(any(abs(q["y"]-s["y"])<1.6 for q in A[r,c]) for c in range(len(rows[r])) if c not in share and c!=lc)
                wrap=any(c not in share and (a["y"]<s["y"]-1.6 and b["y"]>s["y"]+1.6 and b["y"]-a["y"]<a["z"]*wk or abs(b["y"]-s["y"])<1.6 and b["y"]-a["y"]<a["z"]*wk) for c in range(len(rows[r])) if c!=lc for a,b in zip(A[r,c],A[r,c][1:]))
                out_=i and s["x0"]<L0[i-1]["x0"]-4   # back to the outer level = a new heading
                if (n>=1 or out_) and not wrap: Y.append(s["y"])
        if top and Y: Y[0]=min(s["y"] for c in range(len(rows[r])) for s in A.get((r,c),[]))
        if L0 and (not Y or Y[0]>min(s["y"] for c in range(len(rows[r])) for s in A[r,c])+1.6): Y.insert(0,min(s["y"] for c in range(len(rows[r])) for s in A[r,c]))
        if len(Y)<2 : continue
        B=[]; x0=min(s["x0"] for s in L0)
        groups=[[ (lo-2,(Y[j+1] if j+1<len(Y) else 9999)-2) ] for j,lo in enumerate(Y)]
        C=[]
        for c in range(len(rows[r])):
            P=A[r,c]
            ps={}; q0=None
            for q in P: ps[id(q)]=ps[id(q0)] if para and c!=lc and q0 and q["y"]-q0["y"]<q0["z"]*wk else q["y"]; q0=q
            if c in share: C.append(cutcell(rows[r][c],P,[{id(s) for s in P}]+[set()]*(len(groups)-1),wk)); continue
            C.append(cutcell(rows[r][c],P,[{id(s) for s in P if g[0][0]<=ps[id(s)]<g[0][1]} for g in groups],wk))
        for j in range(len(groups)):
            t=[C[c][j] for c in range(len(C))]; fl=[s for s in L0 if groups[j][0][0]<=s["y"]<groups[j][0][1]]
            if indent and fl and fl[0]["x0"]>x0+3 and not t[lc].startswith("&emsp;"):
                lv=[]
                for q in sorted(s["x0"] for s in L0):
                    if not lv or q-lv[-1]>4: lv.append(q)
                t[lc]="&emsp;"*max(i for i,q in enumerate(lv) if fl[0]["x0"]>=q-1)+t[lc]
            B.append("| "+" | ".join(t)+" |")
        new[idx[r]]=B
    out=[]
    for i,l in enumerate(ml): out+=new.get(i,[l])
    nt="\n".join(out)
    if show:
        for i,b in new.items(): print("row",i,"->",len(b)); [print("   ",x[:230]) for x in b]
    if write and nt!=md: rec.record([(f,lab,md,nt)],why)
    return nt,bad
def vx(p,y0=0,y1=9999):
    c=collections.Counter(round(x) for x,a,b in vrules(d[p-1]) if b>y0 and a<y1); return sorted(c.items())
