# every running-text paragraph: are its first words on the page the marker says?
import glob,re,collections,sys
sys.path.insert(0,"tools"); import layout; D=layout._pdf()
nz=lambda s: re.sub(r"[\W_]+","",re.sub(r"<[^>]+>","",s)).lower()
txt={}
def PT(p):
    if p not in txt: txt[p]=nz(D[p+42].get_text().replace("-\n","").replace("\xad",""))
    if len(txt)>60: txt.pop(next(iter(txt)))
    return txt[p]
by=collections.defaultdict(list); n=bad=unk=0
for f in sorted(glob.glob("book/*/ch*.md")): by[re.search(r"ch(\d+)_",f)[1]].append(f)
for c,F in by.items():
    run=None
    for f in F:
        infl=False; nofirst=True
        for i,l in enumerate(open(f,encoding="utf8").read().split("\n")):
            if l.startswith("<!-- float"): infl=True
            if l.startswith("<!-- /float"): infl=False; continue
            if infl or not l.strip() or l.startswith(("<!--","|","![","#","Check (")): continue
            m=re.match(r"\[p\. (\d+)\]",l)
            if m: run=int(m[1]); l=l[m.end():]
            parts=re.split(r"\[p\. (\d+)\]",l); k=nz(parts[0])[:28]
            if len(k)>=20 and run and 0<run<4200:
                n+=1
                if k not in PT(run):
                    w=[q for q in (run-1,run+1,run+2) if q>0 and k in PT(q)]
                    if w: bad+=1; print(f.split("\\")[-1][:42],i+1,"marked",run,"is on",w,k)
                    else: unk+=1
            if len(parts)>1: run=int(parts[-2])
print(n,"paragraphs; wrong page",bad,"; not findable",unk)
