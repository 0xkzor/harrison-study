# row borders that cut a wrapped paragraph: same column, next row's first line only ~9 pt under this row's last line
import sys; sys.path.insert(0,"C:/Users/ppriy/AppData/Local/Temp")
import prove as P; from prove import *
only=set(sys.argv[1:]); tot=collections.OrderedDict(); J=[]
for f in sorted(glob.glob(R+"/tables/*/*.md")):
    s=open(f,encoding="utf8").read(); m=re.search(r"TABLE (\S+?), printed.*?PDF p\. (\d+)",s)
    if not m or only and m[1] not in only: continue
    lab,p=m[1],int(m[2]); pg=d[p-1]
    if p not in brk.cache: brk.cache.clear(); brk.cache[p]=segs(pg)
    S=brk.cache[p]; b=area(pg,S,lab)
    if b: S=[q for q in S if b.x0-3<=q["x0"]<=b.x1 and q["y"]>b.y1-1]
    L=[l for l in s.split("\n") if l.startswith("|") and not re.match(r"^\|[-|: ]+\|$",l)]; used=set(); prev={}
    for r,l in enumerate(L):
        cur={}
        for c,t in enumerate(cells(l)):
            t=re.sub(r"\*\(added: [^)]*\)\*","",t); pa=match(t,S,used) if t.strip() else None
            if not pa: continue
            used|={id(q) for q in pa}; ys=[q["y"] for q in pa]; lo=min(pa,key=lambda q:q["y"]); cur[c]=(min(ys),max(ys),lo["x0"],t)
            if c in prev and 4<min(ys)-prev[c][1]<=10.2: tot.setdefault((lab,p),[]).append((r,c,round(min(ys)-prev[c][1],1),re.sub(r"<[^>]+>|&emsp;","",prev[c][3])[-45:],re.sub(r"<[^>]+>|&emsp;","",t)[:45])); J.append((f,lab,p,r,c))
        prev=cur
for k,v in tot.items():
    print(k[0],k[1],len(v)); [print("    r%d c%d gap %s  …%s ‖ %s"%x) for x in v[:6]]
json.dump(J,open(T+"/wrapcut.json","w"))
print(sum(map(len,tot.values())),"cuts",len(tot),"tables")
