import sys,glob,re; R="C:/Users/ppriy/Downloads/harrison-study"; sys.path.insert(0,R+"/tools")
import layout,pymupdf; D=layout._pdf()
for f in sorted(glob.glob(R+"/images/*/*_table*.png")):
    m=re.search(r"_p(\d+)_table([\w-]+?)\.png",f)
    if not m: continue
    p=int(m[1]); pg=D[p-1]; im=[pymupdf.Rect(q["bbox"]) for q in pg.get_image_info()]
    if not im: continue
    r=pg.search_for("TABLE "+m[2]+" ") or pg.search_for("TABLE "+m[2])
    if not r: print("nocap",m[2],p); continue
    a=layout.table_area(p,r[0])
    k=[x for x in im if x.intersects(a) and x.width>8]
    if k: print(m[2],p,"area",[round(v) for v in a],"imgs",len(k),"max x1",round(max(x.x1 for x in k)))
