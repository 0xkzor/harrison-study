# display formulas in the running text (fraction bars with text above and below, outside tables/figures), and captions of the missing refs
import sys,re,json,csv; sys.path.insert(0,"tools"); import layout
d=layout._pdf(); rows=list(csv.DictReader(open("chapters.csv",encoding="utf8")))
miss=["18-3","44-9","118-2","118-4","288-3","342-1","343-1","343-2","360-10","378-5","425-2","425-3","429-1","450-2","493-1"]
out=[]
for r in rows:
    for p in range(int(r["start_pdf_page"]),int(r["end_pdf_page"])+1):
        pg=d[p-1]; 
        if r["chapter"] in {m.split("-")[0] for m in miss}:
            t=pg.get_text()
            for m in miss:
                if m.split("-")[0]==r["chapter"] and re.search(r"(TABLE|FIGURE)\s+"+m+r"\b",t): print("CAPTION",m,p)
        try: order,_=layout.analyse(p)
        except Exception as e: print("ERR",p,e); continue
        body=[it.rect for it in order if it.kind=="body"]; oth=[it.rect for it in order if it.kind in("table","figure")]
        ws=None
        for g in pg.get_drawings():
            R=g["rect"]
            if not(R.height<1.5 and 8<R.width<220): continue
            if any(o[0]-3<=R.x0 and R.x1<=o[2]+3 and o[1]-3<=R.y0<=o[3]+3 for o in oth): continue
            ws=ws or pg.get_text("words")
            a=[w for w in ws if w[0]<R.x1 and w[2]>R.x0 and 0<=R.y0-w[3]+3<9]; b=[w for w in ws if w[0]<R.x1 and w[2]>R.x0 and 0<=w[1]-R.y0+3<9]
            if a and b and R.y0>50: out.append((r["chapter"],p,[round(x) for x in R]," ".join(w[4] for w in a)[:50]," ".join(w[4] for w in b)[:50]))
for o in out: print("BAR",*o)
print(len(out))
