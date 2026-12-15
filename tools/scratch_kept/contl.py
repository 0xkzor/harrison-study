import re,glob
def chunks(t):
    out=[];cur=[];fl=False
    for l in t.split("\n"):
        if l.startswith("<!-- float"): 
            if cur: out.append("\n".join(cur)); cur=[]
            fl=True
        if not fl and not l.strip():
            if cur: out.append("\n".join(cur)); cur=[]
            continue
        cur.append(l)
        if l.startswith("<!-- /float"): fl=False; out.append("\n".join(cur)); cur=[]
    if cur: out.append("\n".join(cur))
    return out
if __name__=="__main__":
    n=0
    for f in sorted(glob.glob("book/*/ch*.md")):
        C=chunks(open(f,encoding="utf8").read())
        for i,c in enumerate(C):
            if not re.fullmatch(r"#+ \(Continued\)",c): continue
            tx=lambda x: not x.startswith(("<!--","#","Check (added)","|","![")) and not re.fullmatch(r"\[p\. \w+\]",x)
            a=next((k for k in range(i-1,-1,-1) if tx(C[k]) or C[k].startswith("#")),None); b=next((k for k in range(i+1,len(C)) if tx(C[k]) or C[k].startswith("#")),None)
            mid=[("F:"+re.search(r"(TABLE|FIGURE) [\w-]+",x)[0] if x.startswith("<!-- float") and re.search(r"(TABLE|FIGURE) [\w-]+",x) else x[:12]) for x in C[(a or 0)+1:b]]
            n+=1; print(n,f.split("\\")[-1][:8],"…"+(C[a][-45:] if a is not None else "NONE"),"=>",C[b][:40] if b else None,mid)
