import subprocess,re,json,sys
from collections import Counter
sys.path.insert(0,"tools")
from build_index import norm_text
from layout import analyse, block_text
def W(s):
    s=re.sub(r"<[^>]+>"," ",norm_text(s))
    return Counter(w for w in re.findall(r"[0-9A-Za-z\u00c0-\u024f\u0370-\u03ff]+",s.lower()))
def check(p,show=False):
    out=subprocess.run([sys.executable,"-X","utf8","tools/page.py","--pdf",str(p)],capture_output=True,text=True,encoding="utf-8").stdout
    body="\n".join(l for l in out.split("\n") if not l.startswith("[") and not l.startswith("==="))
    body=body.replace("## "," ")
    order,info=analyse(p)
    pdf="\n".join(block_text(b) for it in order for b in it.blocks)
    a=W(pdf); b=W(body)
    m=a-b; e=b-a
    if show: print(p,"missing",dict(m.most_common(12)),"extra",dict(e.most_common(12)))
    return sum(a.values()),sum(m.values()),sum(e.values())
if __name__=="__main__":
    for p in map(int,sys.argv[1:]): print(p,check(p,True))
