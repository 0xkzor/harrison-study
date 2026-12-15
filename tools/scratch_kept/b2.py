import sys; _W="--write" in sys.argv; sys.argv=["x"]; sys.path.insert(0,"C:/Users/ppriy/AppData/Local/Temp")
from autosplit import *
W=_W
def F(lab,n=0): return [f for f in sorted(glob.glob(R+"/tables/*/*.md")) if re.search(r"TABLE "+re.escape(lab)+", printed",open(f,encoding="utf8").read())][n]
def go(lab,n=0,e=None,w=True,**k):
    f=F(lab,n); l,p,ee=edges_of(f); print("##",lab,p); return run(f,l,p,e or ee,write=W and w,**k)
def edit(lab,n,pairs,why,verdict=None,check=True):
    f=F(lab,n); o=open(f,encoding="utf8").read(); t=o
    for a,b in pairs:
        if t.count(a)!=1: print("  EDIT",lab,"count",t.count(a),a[:60]); return
        t=t.replace(a,b)
    print("##edit",lab); 
    if W: rec.record([(f,lab,o,t)],why,verdict,check)
