# older tables -> geometry version; folds earlier fixes of the same table into ONE fix (so visual stays repeatable)
import json,re,csv,os,sys,shutil,time,glob
R="C:/Users/ppriy/Downloads/harrison-study"; sys.path.insert(0,R+"/tools"); import visual
REAL=open("real.txt").read().split(); DRY="--dry" in sys.argv
fx=R+"/tools/table_fixes.json"; vf=R+"/_build/table_visual.csv"
D=json.load(open(fx,encoding="utf-8")); rows=[]; n=0
W=lambda t: sorted(re.sub(r"<br>|&emsp;|<sup>|</sup>|<sub>|</sub>|\*|\||---|\s","",t))
def lv(l): return re.match(r"\| ((?:&emsp;)*)",l)[1].count("&emsp;")
def norm(t,new):
    L=new.split("\n"); g=[i for i,l in enumerate(L) if l.startswith("| ") and "---" not in l and l.strip("| ")]
    def setl(i,k): L[i]="| "+"&emsp;"*k+L[i][2:].replace("&emsp;","",lv(L[i]))
    if t in("358-2","115-4"):
        for i in g:
            s=re.sub(r"&emsp;|\*","",L[i])[2:]
            if t=="358-2": k=0 if re.match(r"[IVX]+\.\s",s) else 1 if re.match(r"[A-Z]\.\s",s) else 2 if re.match(r"\d+\.\s",s) else 0
            else: k=0 if re.match(r"\d+\.\s",s) else 2 if re.match(r"[ivx]+\.\s",s) else 1 if re.match(r"[a-z]\.\s",s) else 0
            setl(i,k)
    used=sorted({lv(L[i]) for i in g}); m={a:b for b,a in enumerate(used)}
    for i in g: setl(i,m[lv(L[i])])
    return "\n".join(L)
for t in REAL:
    r=json.load(open(f"geo_old/r_{t}.json",encoding="utf-8")); old=r["old"]; new=norm(t,r["new"])
    if "to" in [k for d in D if d["table"]==t or d.get("to")==t for k in d]: print(t,"has a move fix: left"); continue
    mine=[d for d in D if d["table"]==t]; tf,bf=visual.table_files(t); cur=open(tf[0],encoding="utf-8").read()
    if cur.count(old)!=1: print(t,"old not found once",cur.count(old)); continue
    after=cur.replace(old,new); base=cur; bad=False
    for d in reversed(mine):
        if base.count(d["new"])!=1: bad=True; break
        base=base.replace(d["new"],d["old"])
    if bad: print(t,"cannot undo earlier fix, left"); continue
    a,b=base.split("\n"),after.split("\n")
    i0=next(i for i,l in enumerate(a) if l.startswith(f"**TABLE {t} ")); 
    assert a[:i0+1]==b[:i0+1],t
    k=0
    while k<min(len(a),len(b))-i0-1 and a[-1-k]==b[-1-k]: k+=1
    o="\n".join(a[i0:len(a)-k]); nw="\n".join(b[i0:len(b)-k])
    eq=[d for d in mine if d.get("equation")]
    if W(o)!=W(re.sub(r"\s*\*\(added: [^)]*\)\*","",nw)) and not eq: print(t,"letters differ, left"); continue
    e={"table":t,"old":o,"new":nw,"why":"; ".join([d["why"] for d in mine]+["every printed item on its own row at its printed level (from the PDF's letter positions)"])}
    if eq: e["equation"]=eq[0]["equation"]
    # the chapter file must hold the base text once placed afresh -> check with the current one
    c=open(bf[0],encoding="utf-8").read()
    cn=nw  # after
    if c.count(old)!=1: print(t,"chapter text differs, left"); continue
    if not DRY:
        for f in tf+bf:
            s=open(f,encoding="utf-8").read()
            if s.count(old)==1: open(f,"w",encoding="utf-8",newline="\n").write(s.replace(old,new))
        j=D.index(mine[0]) if mine else len(D)
        D=[d for d in D if d not in mine]; D.insert(min(j,len(D)),e)
        rows.append([t.split("-")[0],t,"FIXED","levels / rows now as printed (read from the PDF's letter positions; all letters kept)"+("" if not mine else "; earlier corrections kept"),time.strftime("%Y-%m-%d")])
    n+=1
print("ok",n,"of",len(REAL))
if not DRY:
    shutil.copy(fx,R+"/_backup/table_fixes.before-older.json"); shutil.copy(vf,R+"/_backup/table_visual.before-older.csv")
    json.dump(D,open(fx,"w",encoding="utf-8",newline="\n"),ensure_ascii=False,indent=1)
    with open(vf,"a",encoding="utf-8",newline="") as f: csv.writer(f,lineterminator="\n").writerows(rows)
