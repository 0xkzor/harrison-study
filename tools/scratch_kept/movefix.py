# movefix(A, newA_body, B, textB_added): rewrite table A (first grid line..end) and append text to the end of table B; one repeatable fix
import sys,re,json,shutil,csv,time
from collections import Counter
R="C:/Users/ppriy/Downloads/harrison-study"; sys.path.insert(0,R+"/tools"); import visual
W=lambda t: Counter(re.sub(r"<br>|&emsp;|<sup>|</sup>|<sub>|</sub>|\*|\||---|\s","",re.sub(r"\s*\*\(added: [^)]*\)\*","",t)))
def body(lab):
    tf,bf=visual.table_files(lab); s=open(tf[0],encoding="utf8").read().rstrip("\n").split("\n")
    i=next(i for i,l in enumerate(s) if l.startswith("**TABLE")); return tf,bf,"\n".join(s[i:])
def move(A,newA,B,add,why,write=True,newB=None):
    p=R+"/tools/table_fixes.json"; D=json.load(open(p,encoding="utf8"))
    ta,ba,oa=body(A); tb,bb,ob=body(B)
    assert len(ta)==1 and len(tb)==1,(A,B,"multi part")
    na=oa.split("\n")[0]+"\n\n"+newA.strip("\n"); nb=(ob if newB is None else ob.split("\n")[0]+"\n\n"+newB.strip("\n"))+"\n\n"+add.strip("\n")
    x,y=W(oa+ob),W(na+nb)
    if x!=y: print(A,B,"LETTERS",dict(x-y),dict(y-x)); return False
    for lab,bf,o in((A,ba,oa),(B,bb,ob)):
        n=sum(open(f,encoding="utf8").read().count(o) for f in bf)
        if n!=1: print(lab,"chapter text found",n); return False
    print(A,B,"ok")
    if not write: return True
    shutil.copy(p,R+"/_backup/table_fixes.before-move.json")
    D.append(dict(table=A,to=B,old=oa,new=na,to_old=ob,to_new=nb,why=why)); json.dump(D,open(p,"w",encoding="utf8",newline="\n"),ensure_ascii=False,indent=1)
    with open(R+"/_build/table_visual.csv","a",encoding="utf-8",newline="") as f:
        w=csv.writer(f,lineterminator="\n")
        w.writerow([A.split("-")[0],A,"FIXED",why,time.strftime("%Y-%m-%d")])
    return True
