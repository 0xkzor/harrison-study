# rows of a file that hold several printed sub-rows: some cell has an extra gap (>13.6) because a neighbour needed the room
import sys; sys.path.insert(0,"C:/Users/ppriy/AppData/Local/Temp")
import prove as P; from prove import *
only=set(sys.argv[1:]); out=[]
for f in sorted(glob.glob(R+"/tables/*/*.md")):
    s=open(f,encoding="utf8").read(); m=re.search(r"TABLE (\S+?), printed.*?PDF p\. (\d+)",s)
    if not m: continue
    lab,p=m[1],int(m[2]); pg=d[p-1]
    if p not in brk.cache: brk.cache.clear(); brk.cache[p]=segs(pg)
    S=brk.cache[p]; b=area(pg,S,lab)
    if b: S=[q for q in S if b.x0-3<=q["x0"]<=b.x1 and q["y"]>b.y1-1]
    L=[l for l in s.split("\n") if l.startswith("|") and not re.match(r"^\|[-|: ]+\|$",l)]; used=set()
    for r,l in enumerate(L):
        st=[]
        for c,t in enumerate(cells(l)):
            t=re.sub(r"\*\(added: [^)]*\)\*","",t); pa=match(t,S,used) if t.strip() else None
            if not pa: continue
            used|={id(q) for q in pa}; ys=sorted({round(q["y"],1) for q in pa}); it=[ys[0]]; pad=[]
            for a,z in zip(ys,ys[1:]):
                if z-a>10.6: it.append(z)
                if z-a>13.6: pad.append(z)
            st.append((c,it,pad))
        if r==0: continue
        # sub-row = a padded start that stands level with a start in another column
        hit={y for c,i,pd in st for y in pd if any(c2!=c and any(abs(y-v)<2.6 for v in i2[1:]) for c2,i2,_ in st)}
        late=[(c,i[0]) for c,i,_ in st if i[0]>min(x[1][0] for x in st)+10]
        if hit or late: out.append((lab,p,r,len(hit),len(late),l)); 
for o in out: print(o[0],o[1],"r%d hits %d late %d"%o[2:5],o[5][:700])
print(len(out),"rows",len({o[0] for o in out}),"tables")
