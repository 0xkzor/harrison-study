import glob,re
f=glob.glob("C:/Users/ppriy/Downloads/harrison-study/tables/*/ch397_table397-1.md")[0]
L=open(f,encoding="utf-8").read().split("\n")
i0=next(i for i,l in enumerate(L) if l.startswith("|"));i1=i0
while i1<len(L) and L[i1].startswith("|"):i1+=1
out=["|  |","|---|"];foot=[]
for l in L[i0:i1]:
    t=l.strip().strip("|").strip()
    if not t or set(t)<=set("-|"): continue
    if re.match(r"(Abbreviation|Source):",t): foot.append(t); continue
    d=3 if re.match(r"[ivx]+\. ",t) else 2 if re.match(r"[a-h]\. ",t) else 1 if re.match(r"\d+\. ",t) else 0
    out.append("| "+"&emsp;"*d+t+" |")
open("n397.md","w",encoding="utf-8",newline="\n").write("\n".join(out)+"\n\n"+"\n".join(foot)+"\n")
