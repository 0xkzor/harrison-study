# b15.py [w]: lists whose lines stand side by side -> one row per printed line
import sys,json,collections; sys.path.insert(0,"C:/Users/ppriy/AppData/Local/Temp"); WR="w" in sys.argv; only=[a for a in sys.argv[1:] if a!="w"]; sys.argv=["x"]
from pairsup import *; import rec,glob
ALL=None
PICK={ "6-4":ALL,"73-2":ALL,"73-3":ALL,"75-3":ALL,"76-3":ALL,"83-11":ALL,"83-12":ALL,"83-13":ALL,"83-9":ALL,"87-1":ALL,"90-1":ALL,"90-3":ALL,"95-2":ALL,"96-2":ALL,"98-1":ALL,"105-3":ALL,
"111-1":ALL,"116-4":ALL,"121-3":ALL,"147-3":ALL,"148-3":ALL,"167-1":ALL,"171-1":ALL,"265-2":ALL,"288-4":ALL,"335-5":ALL,"335-7":ALL,"337-5":ALL,"347-6":ALL,"350-1":ALL,
"360-10":ALL,"360-5":ALL,"362-2":ALL,"370-1":ALL,"372-1":ALL,"372-6":[3],"382-4":ALL,"389-2":ALL,"398-7":ALL,"402-2":ALL,"451-1":ALL,"457-4":ALL,"479-6":ALL,"489-2":ALL,"59-4":ALL}
def aligned(row):
    g={c:tuple(x[2] for x in I) for c,I in enumerate(row) if len(I)>1 and all(x[2] for x in I)}
    if len(g)<2: return None
    M=max(map(len,g.values())); ok=[c for c in g if len(g[c])==M]; b=g[ok[0]]
    al=[c for c in ok if all(abs(u-v)<1.6 for u,v in zip(g[c],b))]
    return list(b) if len(al)>=2 else None
def split(row,ys):
    M=len(ys); out=[[[] for _ in row] for _ in ys]
    for c,I in enumerate(row):
        if len(I)==M: 
            pos=[x[2] for x in I]
            # as many entries as lines: entry by entry when they stand on the lines, or when the same word is printed twice (position unsure)
            if all(y is not None and abs(y-u)<1.8 for y,u in zip(pos,ys)) or len({x[0] for x in I})<M or DUP(row,I): 
                for k,x in enumerate(I): out[k][c].append(x[0])
                continue
        ks=[next((k for k,y in enumerate(ys) if x[2] is not None and abs(x[2]-y)<1.8),None) for x in I]
        if len(I)>1 and None not in ks and len(I)<M and len(set(ks))==len(ks):
            for k,x in zip(ks,I): out[k][c].append(x[0])
        elif len(I)==1 and ks[0] is not None and I[0][3]-I[0][2]<2: out[ks[0]][c].append(I[0][0])
        else: out[0][c]+= [x[0] for x in I]   # a list of its own stays whole, beside the first line
    return ["| "+" | ".join("<br>".join(q) for q in o)+" |" for o in out]
FORCE=False
def DUP(row,I):
    if FORCE: return True
    w=[x[0] for J in row for x in J]; return any(w.count(x[0])>1 for x in I)
if __name__=="__main__":
    work=[]
    for lab,rs in PICK.items():
        if only and lab not in only: continue
        FORCE=(lab=="59-4")
        for f in sorted(glob.glob(R+"/tables/*/ch*_table"+lab+".md")+glob.glob(R+"/tables/*/ch*_table"+lab+"_*.md")):
            _,p,s,Q=items(f); L=s.split("\n"); rep={}
            for r,(i,row) in enumerate(Q[1:],1):
                if rs and r not in rs: continue
                ys=aligned(row) if lab!='288-4' else [x[2] for x in row[1]] if len(row)>1 and len(row[1])>1 else None
                if not ys: continue
                n=split(row,ys)
                if n is None: print("  refused",lab,p,r); continue
                rep[i]=n
            if not rep: continue
            new="\n".join("\n".join(rep[i]) if i in rep else l for i,l in enumerate(L)); work.append((f,lab,s,new))
            print("##",lab,p,len(rep)); [print("   ",re.sub(r"(\S.{60}).*?(?= \||$)",r"\1…",x)[:260]) for i in list(rep)[:2] for x in rep[i]]
    if WR: rec.record(work,"lists whose lines stand side by side split into one row per printed line (measured in the PDF)")
    print(len(work),"parts")
