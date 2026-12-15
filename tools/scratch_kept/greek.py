# every ASCII letter drawn with a Symbol/Greek font: page, font, char, context
import json,re,collections
import pymupdf
cfg=json.load(open("C:/Users/ppriy/Downloads/harrison-study/tools/config.json",encoding="utf-8")); d=pymupdf.open(cfg["pdf"])
fonts=collections.Counter(); out=open("greek.tsv","w",encoding="utf-8")
for i in range(len(d)):
    for b in d[i].get_text("dict")["blocks"]:
        for l in b.get("lines",[]):
            sp=l["spans"]
            for k,s in enumerate(sp):
                if re.search(r"symbol|greek|math|univ.*pi|pi\b",s["font"],re.I):
                    fonts[s["font"]]+=1
                    if re.search(r"[A-Za-z]",s["text"]): out.write(f'{i+1}\t{s["font"]}\t{s["text"]}\t{"".join(x["text"] for x in sp[max(0,k-2):k+3])[:90]}\n')
    if i%200==0: pymupdf.TOOLS.store_shrink(100)
out.close(); print(fonts.most_common(30))
