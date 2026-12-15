# indent.py [w] [labels]: levels (&emsp;) of list entries from their printed left edge, column by column
import sys; sys.path.insert(0,"C:/Users/ppriy/AppData/Local/Temp"); WR="w" in sys.argv; only=[a for a in sys.argv[1:] if a!="w"]; sys.argv=["x"]
from prove import *; import rec
SK={"or","and","plus","and/or","or:","then"}
def levels(f):
    s=open(f,encoding="utf8").read(); m=re.search(r"TABLE (\S+?), printed.*?PDF p\. (\d+)",s); lab,p=m[1],int(m[2]); pg=d[p-1]
    if p not in brk.cache: brk.cache.clear(); brk.cache[p]=segs(pg)
    S0=brk.cache[p]; b=area(pg,S0,lab); S=S0
    if b: S=[q for q in S0 if b.x0-3<=q["x0"]<=b.x1 and q["y"]>b.y1-1]
    L=s.split("\n"); idx=[i for i,l in enumerate(L) if l.startswith("|") and not re.match(r"^\|[-|: ]*---[-|: ]*\|$",l)]
    rows=[cells(L[i]) for i in idx]; n=max(map(len,rows)); note=[]; new=[list(r) for r in rows]
    clean=lambda x: re.sub(r"\*\(added: [^)]*\)\*|</?u>|&emsp;","",x)
    MO=[]
    for c in range(n):
        u=set(); X=[]
        for r in range(1,len(rows)):
            if c<len(rows[r]):
                for x in rows[r][c].split("<br>"):
                    if clean(x).strip() and not x.startswith("**"):
                        pa=match(clean(x),S,u)
                        if pa: X.append(min(q["x0"] for q in pa))
        mo=max(X,key=lambda x:sum(abs(x-y)<1 for y in X)) if X else None
        MO.append(mo)
    for c in range(n):
        ent=[(r,k,x) for r in range(1,len(rows)) if c<len(rows[r]) for k,x in enumerate(rows[r][c].split("<br>")) if clean(x).strip()]
        ent=[e for e in ent if not (e[2].startswith("**") and c==0)]   # bands
        if len(ent)<3: continue
        # first guess of the column's left edge
        used=set(); xs=[]
        for r,k,x in ent:
            pa=match(clean(x),S,used)
            if pa: used|={id(q) for q in pa}; xs.append(min(pa,key=lambda q:(round(q["y"]),q["x0"]))["x0"])
        if not xs: continue
        mo=max(xs,key=lambda x:sum(abs(x-y)<1 for y in xs)); near=[x for x in xs if mo-40<=x<=mo+40]
        big=[x for x in near if sum(abs(x-y)<1 for y in near)>=max(2,.12*len(near))]
        if not big: continue
        left=min(big)
        for _ in range(3):   # a few group names may stand one step further left
            lo=[x for x in near if left-10.5<=x<=left-6.5]
            if not lo: break
            left=min(lo)
        left=round(left)
        rb=min([m-20 for m in MO[c+1:] if m and m>left+45] or [9999]); SC=[q for q in S if left-2<=q["x0"]<rb]; used=set(); got=[]; py=-1
        for r,k,x in ent:
            pa=match(clean(x),[q for q in SC if q["x0"]<=left+48 or True],used)
            if not pa: got.append((r,k,x,None)); continue
            # same words printed twice: take the copy standing in this column
            q0=min(pa,key=lambda q:(round(q["y"]),q["x0"]))
            if q0["x0"]>left+48:
                pa=match(clean(x),[q for q in SC if q["x0"]<=left+170 and id(q) not in used],set())
                q1=min(pa,key=lambda q:(round(q["y"]),q["x0"])) if pa else None
                if not q1 or q1["x0"]>left+48: got.append((r,k,x,None)); continue
                q0=q1
            used|={id(q) for q in pa}; got.append((r,k,x,q0["x0"]-left))
        val=[g for g in got if g[3] is not None and clean(g[2]).strip().lower() not in SK]
        if only: print('  col',c,round(left),[(clean(g[2])[:14],g[3] and round(g[3],1)) for g in got][:60])
        if len(val)<3 or len(val)<.9*len([g for g in got if clean(g[2]).strip().lower() not in SK]): continue
        cl=[]
        for v in sorted(g[3] for g in val):
            if cl and v-cl[-1][-1]<1.3: cl[-1].append(v)
            else: cl.append([v])
        if len(cl)<2 or len(cl)>4: continue
        st=[q[0] for q in cl]; step=[b_-a_ for a_,b_ in zip(st,st[1:])]
        if any(x<6 or x>16 for x in step) or sum(len(q) for q in cl[1:])<2 or any(q[-1]-q[0]>2 for q in cl): continue
        lv=lambda v: next(i for i,q in enumerate(cl) if q[0]-.01<=v<=q[-1]+.01)
        # a list must start at level 0 somewhere before its sub-entries
        ch=0; sh=min([x.count("&emsp;") for r,k,x,v in val if lv(v)==0] or [0])
        cellnew={r:rows[r][c].split("<br>") for r in {g[0] for g in got}}
        for r,k,x,v in val:
            t=re.sub(r"^(\s*)(&emsp;)+",r"\1",x); nx="&emsp;"*(lv(v)+sh)+t.lstrip() if lv(v)+sh else t
            if nx!=x: ch+=1
            cellnew[r][k]=nx
        if ch:
            for r,I in cellnew.items(): new[r][c]="<br>".join(I)
            note.append((c,ch,[(round(q[0],1),len(q)) for q in cl]))
    if note:
        for j,i in enumerate(idx):
            if new[j]!=rows[j]: L[i]="| "+" | ".join(new[j])+" |"
    return lab,p,s,"\n".join(L),note
if __name__=="__main__":
    W_=[]; tot=0
    for f in sorted(glob.glob(R+"/tables/*/*.md")):
        s=open(f,encoding="utf8").read(); m=re.search(r"TABLE (\S+?), printed",s)
        if not m or (only and m[1] not in only): continue
        try: lab,p,s,n,note=levels(f)
        except Exception as e: print("ERR",f[-30:],repr(e)[:80]); continue
        if note:
            W_.append((f,lab,s,n)); tot+=sum(x[1] for x in note); print("##",lab,p,note)
            if only: print("\n".join(l for l in n.split("\n") if l.startswith("|")))
    print(len(W_),"parts",tot,"entries")
    if WR: rec.record(W_,"levels of the list entries as printed (measured left edges)")
