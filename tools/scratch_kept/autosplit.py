# autosplit.py [--write] [labels]: find column edges, then resplit.run on each open part
import sys; _a=[x for x in sys.argv[1:] if x!="--write"]; W="--write" in sys.argv; OKS="--ok" in sys.argv; _a=[x for x in _a if x!="--ok"]; sys.argv=["x"]
sys.path.insert(0,"C:/Users/ppriy/AppData/Local/Temp")
from prove import *
def edges_of(f):
    s=open(f,encoding="utf8").read(); m=re.search(r"TABLE (\S+?), printed.*?PDF p\. (\d+)",s); lab,p=m[1],int(m[2]); pg=d[p-1]; S=segs(pg); b=area(pg,S,lab)
    rows=[cells(l) for l in s.split("\n") if l.startswith("|") and not re.match(r"^\|[-|: ]+\|$",l)]; n=len(rows[0])
    if b:
        v=[x for x,c in collections.Counter(round(x) for x,a,z in vrules(pg) if b.x0+5<x<b.x1-5 and z>b.y1).items() if c>=1]
        v=sorted(v); v=[x for i,x in enumerate(v) if i==0 or x-v[i-1]>3]
        if len(v)==n-1: return lab,p,[b.x0]+v+[b.x1]
        S=[q for q in S if b.x0-3<=q["x0"]<=b.x1 and q["y"]>b.y1-1]
    xs=[[] for _ in range(n)]; used=set()
    for row in rows:
        for c,t in enumerate(row[:n]):
            if t.strip():
                pa=match(t,S,used)
                if pa: used|={id(q) for q in pa}; xs[c].append(min(q["x0"] for q in pa))
    if any(not x for x in xs): return lab,p,None
    e=[]
    for c in range(n): q=sorted(xs[c]); e.append(q[len(q)//8]-1.5)
    if any(e[i]>=e[i+1] for i in range(n-1)): return lab,p,None
    return lab,p,[e[0]-2]+e[1:]+[(b.x1 if b else 612)]
if __name__=="__main__":
    P=json.load(open(T+"/prove.json",encoding="utf8")); res={}
    for f,lab,p,s,w in P:
        if _a and lab not in _a or not _a and (s=="ok")!=OKS: continue
        lab,p,e=edges_of(f)
        if not e: print("##",lab,p,"NO EDGES"); continue
        print("##",lab,p,w[0][:30] if w else "",[round(x) for x in e])
        try: nt,bad=run(f,lab,p,e,None,None,write=W)
        except (SystemExit,Exception) as x: print("   ERR",repr(x)[:120])
