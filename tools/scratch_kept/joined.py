# joined.py: printed rows that were joined into one cell row: items of 2+ columns start on the same line and a column waited (a gap) for it
import sys,json; sys.path.insert(0,"C:/Users/ppriy/AppData/Local/Temp"); _a=sys.argv[1:]; sys.argv=["x"]
from prove import *
def look(f):
    s=open(f,encoding="utf8").read(); m=re.search(r"TABLE (\S+?), printed.*?PDF p\. (\d+)",s); lab,p=m[1],int(m[2]); pg=d[p-1]
    if p not in brk.cache: brk.cache.clear(); brk.cache[p]=segs(pg)
    S=brk.cache[p]; b=area(pg,S,lab)
    if b: S=[q for q in S if b.x0-3<=q["x0"]<=b.x1 and q["y"]>b.y1-1]
    rows=[cells(l) for l in s.split("\n") if l.startswith("|") and not re.match(r"^\|[-|: ]*---[-|: ]*\|$",l)]; used=set(); out=[]
    for r,row in enumerate(rows):
        it={}
        for c,t in enumerate(row):
            if r==0: continue
            t=re.sub(r"\*\(added: [^)]*\)\*|</?u>","",t); I=[]
            for x in t.split("<br>"):
                if not x.strip(): continue
                pa=match(x,S,used)
                if not pa: I.append((None,None,x)); continue
                used|={id(q) for q in pa}; I.append((min(q["y"] for q in pa),max(q["y"] for q in pa),x))
            it[c]=I
        st={}
        for c,I in it.items():
            for k in range(1,len(I)):
                if I[k][0] and I[k-1][1]: st.setdefault(c,[]).append((I[k][0],I[k][0]-I[k-1][1],I[k][2]))
        for c in st:
            for y,g,x in st[c]:
                al=[(c2,g2) for c2 in st if c2!=c for y2,g2,_ in st[c2] if abs(y2-y)<1.5]
                if al and g>14.5 and not any(w[0]==round(y) for w in out): out.append((round(y),r,c,round(g,1),[(a,round(q,1)) for a,q in al],x[:50]))
    return lab,p,out
tot=0
for f in sorted(glob.glob(R+"/tables/*/*.md")):
    s=open(f,encoding="utf8").read(); m=re.search(r"TABLE (\S+?), printed",s)
    if not m or (_a and m[1] not in _a) or "<br>" not in s: continue
    try: lab,p,o=look(f)
    except Exception as e: print("ERR",f[-30:],e); continue
    if o: tot+=1; print("##",lab,p,len(o)); [print("   ",x) for x in o[:5]]
print("parts",tot)
