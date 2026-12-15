import glob,re,csv,os,json
from collections import Counter
R="C:/Users/ppriy/Downloads/harrison-study"
V={r["table"]:r["verdict"] for r in csv.DictReader(open(R+"/_build/table_visual.csv",encoding="utf-8"))}
for d in json.load(open(R+"/tools/table_fixes.json",encoding="utf8")):
    V.setdefault(d["table"],"FIXED")
out={}; tot=0
for f in sorted(glob.glob(R+"/tables/*/*.md")):
    m=re.search(r"_table(\d+-\d+)(_\d+)?\.md",f)
    if not m or m[1] in V: continue
    tot+=1
    s=open(f,encoding="utf8").read(); rs=[[c.strip() for c in l.strip()[1:-1].split("|")] for l in s.split("\n") if l.startswith("|") and not re.match(r"\|-+\|",l)]
    if not rs: out[m[1]+(m[2] or "")]={"N":1}; continue
    k=Counter(); n=max(map(len,rs))
    for j in range(n):
        if not any(j<len(r) and r[j] for r in rs): k["E"]+=1
    for a,b in zip(rs,rs[1:]):
        ne=[c for c in b if c]
        for j,c in enumerate(b):
            if c and re.match(r"(&emsp;)*[a-z]{2,}",c) and j<len(a) and a[j] and not re.search(r"[.;:]$",a[j]) and len(ne)<n: k["X"]+=1
    for r in rs:
        for c in r:
            if re.search(r"(Source|Abbreviations?|Note):? ",c) and len(rs)>2: k["F"]+=1
        ne=[c.split("<br>") for c in r if c]
        if len(ne)>1 and len(ne[0])>1 and all(len(x)==len(ne[0]) for x in ne): k["P"]+=1
        elif len(ne)>1 and len(r[0].split("<br>"))>1: k["Q"]+=1
        if any(re.search(r"^<br>|<br>$|<br><br>",c) for c in r): k["B"]+=1
    if k: out[m[1]+(m[2] or "")]=dict(k)
json.dump(out,open(os.path.dirname(os.path.abspath(__file__))+"/scan.json","w"))
print("files",tot,"flagged",len(out),{x:sum(1 for v in out.values() if x in v) for x in "NEXFPQB"})
print("F/N",[(k,v) for k,v in out.items() if 'F' in v or 'N' in v][:50])
print("X",[(k,v['X']) for k,v in out.items() if 'X' in v])
