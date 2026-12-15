import sys, pymupdf, json, collections
sys.stdout.reconfigure(encoding="utf-8")
d=pymupdf.open(json.load(open("tools/config.json",encoding="utf-8"))["pdf"])
c=collections.Counter(); ex={}
for pno in range(805,813):
    pg=d[pno-1]
    for b in pg.get_text("dict")["blocks"]:
        for l in b.get("lines",[]):
            for s in l["spans"]:
                k=(s["font"],round(s["size"],1),s["flags"]); c[k]+=len(s["text"])
                ex.setdefault(k,(pno,s["text"][:50]))
for k,v in c.most_common(): print(v,k,ex[k])
