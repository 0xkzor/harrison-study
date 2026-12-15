# syncfix.py BACKUP: when a fix's "new" text was edited, put the edited text into the files too
import sys,json
R="C:/Users/ppriy/Downloads/harrison-study"; sys.path.insert(0,R+"/tools"); import visual
a=json.load(open(sys.argv[1],encoding="utf8")); b=json.load(open(R+"/tools/table_fixes.json",encoding="utf8"))
A={(d["table"],d["old"],d.get("to","")):d for d in a}; n=0
for d in b:
    o=A.get((d["table"],d["old"],d.get("to","")))
    if not o: continue
    for lab,k in ((d["table"],"new"),(d.get("to"),"to_new")):
        if lab and o[k]!=d[k]:
            tf,bf=visual.table_files(lab)
            for f in tf+bf:
                t=open(f,encoding="utf8").read()
                if t.count(o[k])==1: open(f,"w",encoding="utf8",newline="\n").write(t.replace(o[k],d[k])); n+=1
print("files synced",n)
