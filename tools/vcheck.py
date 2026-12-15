"""Visual check helper: crop a page area and print the extracted lines in it,
exactly as they sit on the page (one printed line per output line).
python tools/vcheck.py PDFPAGE x0 y0 x1 y1 OUT.png"""
import sys, os, json, pymupdf
sys.stdout.reconfigure(encoding="utf-8")
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
pdf=json.load(open(os.path.join(ROOT,"tools","config.json"),encoding="utf-8"))["pdf"]
p=int(sys.argv[1]); r=pymupdf.Rect(*map(float,sys.argv[2:6])); out=sys.argv[6]
d=pymupdf.open(pdf); pg=d[p-1]
pg.get_pixmap(matrix=pymupdf.Matrix(2.7,2.7),clip=r).save(out)
dd=json.load(open(os.path.join(ROOT,"raw/pymupdf",f"p{p:04d}.json"),encoding="utf-8"))
rows={}
for b in dd["blocks"]:
    for l in b.get("lines",[]):
        x0,y0,x1,y1=l["bbox"]
        if x0>=r.x0-1 and x1<=r.x1+1 and y0>=r.y0-1 and y1<=r.y1+1:
            base=round(max(l["spans"],key=lambda s:s["size"])["origin"][1])
            key=min(rows, key=lambda k:abs(k-base)) if rows and min(abs(k-base) for k in rows)<2 else base
            rows.setdefault(key,[]).extend(l["spans"])
for k in sorted(rows):
    sp=sorted(rows[k],key=lambda s:s["origin"][0])
    print("".join(s["text"] for s in sp if not s["font"].startswith("ZapfDingbats")).replace("\u00ad","-").rstrip())
