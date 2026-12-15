# foldlab.py LAB...: make ONE fix per part for a table = placed text (git-like base from _backup fix file) -> text now in tables/
import sys,json,glob,re,shutil
R="C:/Users/ppriy/Downloads/harrison-study"; sys.path.insert(0,R+"/tools"); import visual
p=R+"/tools/table_fixes.json"; D=json.load(open(p,encoding="utf8")); shutil.copy(p,R+"/_backup/table_fixes.before-foldlab.json")
def run(lab,before,WHY="several fixes for this table folded into one"):
    """before: {file: text before the newest fixes}, undone with the fixes in the list OLD"""
    global D
    OLD=[d for d in json.load(open(R+"/_backup/table_fixes.before-breaks.json",encoding="utf8")) if d["table"]==lab and not d.get("to")]
    tf,bf=visual.table_files(lab); book="\n".join(open(g,encoding="utf8").read() for g in bf); new=[]
    for f in tf:
        now=open(f,encoding="utf8").read(); base=before.get(f,now)
        for d in reversed(OLD):
            if base.count(d["new"])==1: base=base.replace(d["new"],d["old"])
        if base==now: continue
        A,B=base.rstrip("\n").split("\n"),now.rstrip("\n").split("\n"); i=0
        while A[i]==B[i]: i+=1
        k=0
        while k<min(len(A),len(B))-i-1 and A[-1-k]==B[-1-k]: k+=1
        while True:
            o,n="\n".join(A[i:len(A)-k]),"\n".join(B[i:len(B)-k])
            if o and n and book.count(n)==1 and base.count(o)==1 : break
            if i>3: i-=1
            else: raise SystemExit("not unique "+lab)
        new.append(dict(table=lab,old=o,new=n,why=WHY))
    n0=sum(d["table"]==lab for d in D)
    assert not any(d.get("to") and lab in(d["table"],d["to"]) for d in D),lab
    D=[d for d in D if d["table"]!=lab]+new; print(lab,n0,"->",len(new))
if __name__=="__main__":
    bk={}
    for o in json.load(open("C:/Users/ppriy/AppData/Local/Temp/"+sys.argv[1],encoding="utf8")): bk.setdefault(o["lab"],{})[o["f"]]=o["old"]
    for lab in sys.argv[2:]: run(lab,bk[lab])
    json.dump(D,open(p,"w",encoding="utf8",newline="\n"),ensure_ascii=False,indent=1)
