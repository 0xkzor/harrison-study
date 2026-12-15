import json,re,collections,pymupdf,unicodedata as u
cfg=json.load(open("C:/Users/ppriy/Downloads/harrison-study/tools/config.json",encoding="utf-8")); d=pymupdf.open(cfg["pdf"])
C=collections.defaultdict(list); hits=[]
for i in range(len(d)):
    for b in d[i].get_text("rawdict")["blocks"]:
        for l in b.get("lines",[]):
            txt="".join(c["c"] for s in l["spans"] for c in s["chars"])
            k=0
            for s in l["spans"]:
                for c in s["chars"]:
                    if "Symbol" in s["font"] and c["c"].strip():
                        C[(s["font"],c["c"])].append(i+1)
                        hits.append((i+1,s["font"],c["c"],[round(v,2) for v in c["bbox"]],txt[max(0,k-35):k],txt[k+1:k+36]))
                    k+=1
    if i%200==0: pymupdf.TOOLS.store_shrink(100)
json.dump(hits,open("greek_hits.json","w",encoding="utf-8"),ensure_ascii=False)
for (f,c),p in sorted(C.items()): print(f,repr(c),hex(ord(c[0])),len(p),sorted(set(p))[:6])
