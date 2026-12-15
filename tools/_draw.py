import sys, pymupdf, json
sys.stdout.reconfigure(encoding="utf-8")
d=pymupdf.open(json.load(open("tools/config.json",encoding="utf-8"))["pdf"])
for pno in range(805,813):
    pg=d[pno-1]; dr=pg.get_drawings()
    rs=[x["rect"] for x in dr]
    print(pno,"drawings",len(dr),"images",[(x[0],x[2],x[3],[tuple(round(v) for v in r) for r in pg.get_image_rects(x[0])]) for x in pg.get_images(full=True)][:12])
    if rs:
        u=pymupdf.Rect(rs[0])
        for r in rs: u|=r
        print("   drawings union",[round(v) for v in u], "fills", sorted(set(str(x.get("fill")) for x in dr))[:6])
        big=[ [round(v) for v in r] for r in rs if r.width>150 and r.height<3]
        print("   long thin lines",big[:12])
