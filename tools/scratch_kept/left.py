import json
P=json.load(open("C:/Users/ppriy/AppData/Local/Temp/prove.json",encoding="utf8"))
print("; ".join("%s p%d %s%s"%(lab,p," ".join(v for v in w if not v.startswith("rows"))[:40],(" ov%d"%sum(v.startswith("rows") for v in w))) for f,lab,p,s,w in P if s!="ok"))
