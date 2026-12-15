import glob,re,collections
bad=[];res=0;n=0
by=collections.defaultdict(list)
for f in sorted(glob.glob("book/*/ch*.md")): by[re.search(r"ch(\d+)_",f)[1]].append(f)
for c,F in by.items():
    run=None
    for k,f in enumerate(F):
        n+=1; t=open(f,encoding="utf8").read(); infl=False; first=True; last=None
        for i,l in enumerate(t.split("\n")):
            if l.startswith("<!-- float"): infl=True
            elif l.startswith("<!-- /float"): infl=False; pend=True
            for m in re.findall(r"\[p\. (\d+)\]",l):
                p=int(m)
                if infl: last=p; continue
                if first:
                    first=False
                    if run is not None and p<run: bad.append((f.split("\\")[-1][:45],p,"should be >=",run))
                run=p
            if not infl and l and not l.startswith("<!--") and not l.startswith("[p") and last is not None:
                if last!=run: res+=1
                last=None
print(n,"files; wrong first marker:",len(bad)); [print(*b) for b in bad]; print("text after a float of another page:",res)
