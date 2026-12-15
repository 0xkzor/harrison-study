# python foldfix.py TABLE PARTFILE_SUFFIX("" or "_2") newfile "note" [--dry]: replace one part's block (first grid line..last grid line, or from marker) folding earlier fixes
import sys,os,glob,re,json,shutil,csv,time
from collections import Counter
R="C:/Users/ppriy/Downloads/harrison-study"; sys.path.insert(0,R+"/tools"); import visual
lab,suf,nf,note=sys.argv[1:5]; DRY="--dry" in sys.argv; TAIL="--tail" in sys.argv  # --tail: block runs to the end of the part
W=lambda t: Counter(re.sub(r"<br>|&emsp;|<sup>|</sup>|<sub>|</sub>|\*|\||---|\s","",re.sub(r"\s*\*\(added: [^)]*\)\*","",t)))
tf,bf=visual.table_files(lab); f=[x for x in tf if x.endswith(f"table{lab}{suf}.md")][0]
s=open(f,encoding="utf-8").read(); L=s.rstrip("\n").split("\n"); g=[i for i,l in enumerate(L) if l.startswith("|")]
old="\n".join(L[g[0]:len(L) if TAIL else g[-1]+1]); new=open(nf,encoding="utf-8").read().rstrip("\n")
a,b=W(old),W(new)
if a!=b: print(lab+suf,"LETTERS DIFFER only old",dict(a-b),"only new",dict(b-a)); sys.exit(1)
p=R+"/tools/table_fixes.json"; D=json.load(open(p,encoding="utf-8"))
base=s; mine=[]
for d in reversed([d for d in D if d["table"]==lab and not d.get("to")]):
    if base.count(d["new"])==1: base=base.replace(d["new"],d["old"]); mine.append(d)
after=s.replace(old,new)
A,B=base.split("\n"),after.split("\n"); i=0
while A[i]==B[i]: i+=1
k=0
while k<min(len(A),len(B))-i-1 and A[-1-k]==B[-1-k]: k+=1
g0=min(i,next(n for n,l in enumerate(A) if l.startswith("|")))
o="\n".join(A[g0:len(A)-k]); n="\n".join(B[g0:len(B)-k])
nb=sum(open(x,encoding="utf-8").read().count(old) for x in bf); assert nb==1,nb
print(lab+suf,"ok folded",len(mine))
if DRY: sys.exit()
shutil.copy(p,R+"/_backup/table_fixes.before-hand.json")
D=[d for d in D if d not in mine]; D.append({"table":lab,"old":o,"new":n,"why":note}); json.dump(D,open(p,"w",encoding="utf-8",newline="\n"),ensure_ascii=False,indent=1)
for x in [f]+bf:
    t=open(x,encoding="utf-8").read()
    if t.count(old)==1: open(x,"w",encoding="utf-8",newline="\n").write(t.replace(old,new))
csv.writer(open(R+"/_build/table_visual.csv","a",encoding="utf-8",newline=""),lineterminator="\n").writerow([lab.split("-")[0],lab,"FIXED",note,time.strftime("%Y-%m-%d")])
