import sys, pymupdf, json
sys.stdout.reconfigure(encoding="utf-8")
d=pymupdf.open(json.load(open("tools/config.json",encoding="utf-8"))["pdf"])
pg=d[int(sys.argv[1])-1]; y0,y1=float(sys.argv[2]),float(sys.argv[3]); xmin=float(sys.argv[4]) if len(sys.argv)>4 else 0
for b in pg.get_text("dict")["blocks"]:
    for l in b.get("lines",[]):
        x,y=l["bbox"][0],l["bbox"][1]
        if y0<=y<=y1 and x>=xmin:
            print(round(x,1),round(y,1),"|"," + ".join(f'[{s["font"].split("-")[-1]} {round(s["size"],1)} f{s["flags"]} o{round(s["origin"][1],1)}]{s["text"]!r}' for s in l["spans"]))
