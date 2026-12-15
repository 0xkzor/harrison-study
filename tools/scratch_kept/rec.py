# rec.record([(file, lab, oldtext, newtext)], why): write table files + chapter files and keep ONE repeatable fix per part
import sys,json,re,shutil,csv,time
from collections import Counter
R="C:/Users/ppriy/Downloads/harrison-study"; sys.path.insert(0,R+"/tools"); import visual
P=R+"/tools/table_fixes.json"
W=lambda t: sorted(re.sub(r"<br>|&emsp;|<u>|</u>|<sup>|</sup>|<sub>|</sub>|\*|\||---|\s","",re.sub(r"\s*\*\(added: [^)]*\)\*","",t)))
def span(a,b,book=None,tag=""):
    A,B=a.rstrip("\n").split("\n"),b.rstrip("\n").split("\n"); i=0
    while i<min(len(A),len(B)) and A[i]==B[i]: i+=1
    k=0
    while k<min(len(A),len(B))-i and A[-1-k]==B[-1-k]: k+=1
    if i+k>=min(len(A),len(B)):   # pure insert/delete: keep one line of context
        if i>2: i-=1
        else: k-=1
    while True:
        o,n="\n".join(A[i:len(A)-k]),"\n".join(B[i:len(B)-k])
        ok=o and n and a.count(o)==1 and b.count(n)==1 and (book is None or book.count(tag and n or n)<=1)
        if ok: return o,n
        if i>2: i-=1
        elif k>0: k-=1
        else: raise SystemExit("no unique span")
def record(items,why,verdict=None,check=True):
    shutil.copy(P,R+"/_backup/table_fixes.before-rec.json"); D=json.load(open(P,encoding="utf8")); st=Counter()
    for f,lab,old,new in items:
        if old==new: continue
        if check and W(old)!=W(new):
            a,b=Counter("".join(W(old))),Counter("".join(W(new))); print("LETTERS",lab,dict(a-b),dict(b-a)); st["refused"]+=1; continue
        tf,bf=visual.table_files(lab); books={g:open(g,encoding="utf8").read() for g in bf}; allb="\n".join(books.values())
        o,n=span(old,new)
        # chapter text: widen until unique
        A=old.split("\n")
        if allb.count(o)!=1:
            g=[i for i,l in enumerate(A) if l.startswith("|")]; B=new.split("\n"); h=[i for i,l in enumerate(B) if l.startswith("|")]
            o="\n".join(A[g[0]:]).rstrip("\n"); n="\n".join(B[h[0]:]).rstrip("\n")
            if allb.count(o)!=1: t=next(i for i,l in enumerate(A) if l.startswith("**TABLE")); o="\n".join(A[t:]).rstrip("\n"); n="\n".join(B[t:]).rstrip("\n")
            if allb.count(o)!=1: print("chapter text not unique",lab,f[-30:],allb.count(o)); st["refused"]+=1; continue
        mv=[d for d in D if d.get("to") and lab in (d["table"],d["to"])]; ok=False
        if mv:
            d=mv[-1]; k="new" if d["table"]==lab else "to_new"
            if d[k].count(o)==1: d[k]=d[k].replace(o,n); ok=True; st["in a move"]+=1
            else: print("move fix does not hold the text",lab); st["refused"]+=1; continue
        if not ok:
            mine=[d for d in D if d["table"]==lab and not d.get("to")]; base=old; used=[]
            for d in reversed(mine):
                if base.count(d["new"])==1: base=base.replace(d["new"],d["old"]); used.append(d)
            eq=any(d.get("equation") for d in used)
            D=[d for d in D if d not in used]; x,y=span(base,new); e=dict(table=lab,old=x,new=y,why="; ".join(dict.fromkeys([d["why"] for d in reversed(used)]+[why]))[:600])
            if eq or not check: e["equation"]=True
            D.append(e); st["fixes folded"]+=len(used); st["fixes"]+=1
        open(f,"w",encoding="utf8",newline="\n").write(new)
        for g,t in books.items():
            if t.count(o)==1: open(g,"w",encoding="utf8",newline="\n").write(t.replace(o,n))
        st["parts"]+=1
        if verdict:
            with open(R+"/_build/table_visual.csv","a",encoding="utf8",newline="") as c: csv.writer(c,lineterminator="\n").writerow([lab.split("-")[0],lab,"FIXED",verdict,time.strftime("%Y-%m-%d")])
    json.dump(D,open(P,"w",encoding="utf8",newline="\n"),ensure_ascii=False,indent=1); print(dict(st)); return D
