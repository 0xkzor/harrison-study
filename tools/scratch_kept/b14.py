import sys,glob,csv,time; sys.path.insert(0,"C:/Users/ppriy/AppData/Local/Temp"); import rec
R=rec.R; f=glob.glob(R+"/tables/*/ch118_table118-1.md")[0]; old=open(f,encoding="utf8").read(); L=old.split("\n")
i=next(k for k,l in enumerate(L) if l.startswith("| Whole blood")); j=i+1
C=lambda l:[x.strip() for x in l.strip().strip("|").split(" | ")] if not l.startswith("|  |") else [""]+[x.strip() for x in l[4:].rstrip().rstrip("|").split(" | ")]
def sp(row,cuts):   # cuts: per column the item counts of each printed row
    cells=[x.split("<br>") for x in row]; out=[]
    n=len(cuts[0]); 
    for r in range(n):
        o=[]
        for c,x in enumerate(cells):
            a=sum(cuts[c][:r]); o.append("<br>".join(x[a:a+cuts[c][r]]))
        out.append("| "+" | ".join(o)+" |")
    for c,x in enumerate(cells): assert sum(cuts[c])==len([y for y in x if y]) or x==[""],(c,len(x),cuts[c])
    return out
A,B=C(L[i]),C(L[j]); assert len(A)==len(B)==6,(len(A),len(B))
a=sp(A,[[len(A[0].split("<br>")),0,0,0,0],[1,0,0,0,0],[1,1,1,1,1],[3,1,1,1,1],[4,0,1,1,3],[4,0,0,0,3]])
b=sp(B,[[0]*7,[1]+[0]*6,[2,1,1,1,1,1,1],[2,3,2,1,1,1,2],[3]+[0]*6,[4]+[0]*5+[1]])
new="\n".join(L[:i]+a+b+L[j+1:]); print("\n".join(x[-420:] for x in a+b))
if "w" in sys.argv: rec.record([(f,"118-1",old,new)],"the printed rows (one per processing step) were joined into one cell; split as printed","compared with the picture by eye, row by row")
