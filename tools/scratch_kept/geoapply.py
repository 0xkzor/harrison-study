# record geo results: SAME -> OK verdict, CHANGE -> fix + FIXED verdict (one backup, one write)
import json,csv,os,sys,shutil,time
R="C:/Users/ppriy/Downloads/harrison-study"; T=os.path.dirname(os.path.abspath(__file__))
fx=R+"/tools/table_fixes.json"; vf=R+"/_build/table_visual.csv"
shutil.copy(fx,R+"/_backup/table_fixes.before-geo.json"); shutil.copy(vf,R+"/_backup/table_visual.before-geo.csv")
D=json.load(open(fx,encoding="utf-8")); have={d["table"] for d in D}; rows=[]; ok=fixd=0
EYE=set(sys.argv[1].split(",")) if len(sys.argv)>1 else set()
for t in open(T+"/single_todo.txt").read().split():
    if t in have: print("already has a fix, skipped",t); continue
    r=json.load(open(f"{T}/geo/r_{t}.json",encoding="utf-8"))
    if r["flags"]: print("flagged, skipped",t); continue
    how="compared with the picture too" if t in EYE else "not compared with the picture by eye"
    if r["same"]: v="OK"; n=f"every row = one printed item, one left edge (read from the PDF's letter positions; {how})"; ok+=1
    else:
        v="FIXED"; w=[]
        if r["nl"]: w.append(f"{r['nl']} items indented to their printed level")
        if r["nsplit"]: w.append(f"{r['nsplit']} glued items split")
        if r["joins"]: w.append(f"{r['joins']} broken lines joined")
        if r["nb"]: w.append(f"{r['nb']} headings bold")
        if r["notes"]: w.append(f"{r['notes']} note lines moved under the grid")
        n=("; ".join(w) or "headings and rows put in one grid")+f" (read from the PDF's letter positions, spacing and bold type; all letters kept in order; {how})"
        D.append({"table":t,"old":r["old"],"new":r["new"],"why":n}); fixd+=1
    rows.append([t.split("-")[0],t,v,n,time.strftime("%Y-%m-%d")])
json.dump(D,open(fx,"w",encoding="utf-8",newline="\n"),ensure_ascii=False,indent=1)
with open(vf,"a",encoding="utf-8",newline="") as f: csv.writer(f,lineterminator="\n").writerows(rows)
print("OK",ok,"FIXED",fixd)
