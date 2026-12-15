import glob,re,sys
f=glob.glob("C:/Users/ppriy/Downloads/harrison-study/tables/*/ch416_table416-9.md")[0]
L=open(f,encoding="utf-8").read().split("\n")
i0=next(i for i,l in enumerate(L) if l.startswith("|"));i1=i0
while i1<len(L) and L[i1].startswith("|"):i1+=1
out=[]
for l in L[i0:i1]:
    c=[x.strip() for x in l.strip().strip("|").split("|")]
    if len(c)==2 and c[0]=="" and re.match(r"[\d(]",c[1]) and out:
        p=out[-1].rstrip(" |"); out[-1]=p+" "+c[1]+" |"
    else: out.append(l)
open("n416.md","w",encoding="utf-8",newline="\n").write("\n".join(out)+"\n")
