import re,glob,sys,collections; sys.path.insert(0,"tools"); import layout
d=layout._pdf(); N=lambda x: re.sub(r"[^a-z0-9]","",re.sub(r"<[^>]+>|\u00ad","",x).lower())
C={}
def lines(p):
    if p not in C: C[p]=[N("".join(s["text"] for s in l["spans"])) for b in d[p-1].get_text("dict")["blocks"] for l in b.get("lines",[])]
    return C[p]
def on(h,p):
    h=N(h)
    if not h: return True
    if ("j",p) not in C: C[("j",p)]="|"+"|".join(x for x in lines(p) if x)+"|"
    return re.search(r"\|"+r"\|?".join(h),C[("j",p)]) is not None
cnt=collections.Counter()
for f in sorted(glob.glob("book/*/ch*.md")):
    s=open(f,encoding="utf8").read()
    for m in re.finditer(r"\[p\. (\d+)\]",s): pass
    run=None; infl=False; L=s.split("\n")
    heads=[]   # headings since last text, with run page
    for i,l in enumerate(L):
        if l.startswith("<!-- float"): infl=True
        if not infl:
            mk=re.findall(r"\[p\. (\d+)\]",l)
            if re.match(r"#{2,6} ",l) and run: 
                h=re.sub(r"^#+ ","",l)
                if not on(h,int(run)+43):
                    q=next((k for k in range(1,5) if int(run)+43+k<=d.page_count and on(h,int(run)+43+k)),None)
                    cnt[(("cont" if "ontinued)" in h else "head"),q)]+=1
                    if "ontinued)" not in h: print(f[-40:],run,q,l[:70])
            if mk: run=mk[-1]
        if l.startswith("<!-- /float"): infl=False
print(cnt)
