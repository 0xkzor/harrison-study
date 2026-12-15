# every table file: does it contain a printed line that lies outside the table's own width (other page column)?
import glob,re,os,json,pymupdf
R="C:/Users/ppriy/Downloads/harrison-study"; cfg=json.load(open(R+"/tools/config.json",encoding="utf-8")); d=pymupdf.open(cfg["pdf"])
L=lambda t: re.sub(r"[\W_]","",re.sub(r"</?(?:sup|sub)>|<br>|&emsp;","",t)).lower()
import collections
by=collections.defaultdict(list)
for f in glob.glob(R+"/tables/*/*.md"):
    s=open(f,encoding="utf8").read(); m=re.search(r"TABLE (\S+?), printed.*?PDF p\. (\d+)",s)
    if m: by[int(m[2])].append((m[1],f,s))
    else: print("no page",f)
out=[]
for p in sorted(by):
    pg=d[p-1]; W=pg.rect.width; mid=W/2; lines=[]
    for b in pg.get_text("dict")["blocks"]:
        for l in b.get("lines",[]):
            t="".join(x["text"] for x in l["spans"]); 
            if t.strip(): lines.append((l["bbox"],t))
    draws=[r["rect"] for r in pg.get_drawings() if r.get("fill")]
    for lab,f,s in by[p]:
        tl=[b for b,t in lines if re.match(r"\s*TABLE\s+"+re.escape(lab)+r"(?!\d)",t.replace("\u2002"," "))]
        if not tl: out.append((lab,p,"title not found",[])); continue
        y=(tl[0][1]+tl[0][3])/2; x=tl[0][0]+3
        bars=[r for r in draws if r.y0<=y<=r.y1 and r.x0<=x<=r.x1 and r.width>100 and r.height<120]
        if not bars: out.append((lab,p,"no title bar",[])); continue
        bar=max(bars,key=lambda r:r.width); x0,x1=bar.x0-6,bar.x1+6
        body=L("\n".join(s.split("\n")[2:])); hit=[]
        own=L(" ".join(t for b,t in lines if b[0]>=x0 and b[2]<=x1+8))
        for b,t in lines:
            if b[0]>=x0-2 and b[0]<=x1-10: continue
            q=L(t)
            if len(q)>=18 and q in body and q not in own: hit.append(t.strip()[:60])
        if hit: out.append((lab,p,"FOREIGN",hit))
json.dump(out,open(os.path.dirname(os.path.abspath(__file__))+"/foreign.json","w",encoding="utf8"),ensure_ascii=False)
c=collections.Counter(o[2] for o in out); print(sum(map(len,by.values())),c)
for o in out:
    if o[2]=="FOREIGN": print(o[0],o[1],len(o[3]),o[3][:3])
print([o[:2] for o in out if o[2]!="FOREIGN"][:80])
