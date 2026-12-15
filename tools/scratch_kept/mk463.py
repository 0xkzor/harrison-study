import re
P=r"C:\Users\ppriy\Downloads\harrison-study\tables\13-neurologic-disorders\ch463_table463-6%s.md"
def cells(f):
    for l in open(f,encoding="utf8").read().split("\n"):
        if l.startswith("|") and "---" not in l:
            yield " ".join(c.strip() for c in l.strip("|").split("|") if c.strip())
def build(t,first):
    t=re.sub(r"1\. 1\. Depers","@1. 1. Depers",t) 
    t=re.sub(r"(?<=[.)\]”:]) (?=(\d)\. [A-Z])","\n",t)
    for k in ("Note: ","Specify whether:","Specify if:","With dissociative symptoms:","With delayed expression:","Posttraumatic Stress Disorder in Children","Persistent Avoidance of Stimuli","For children 6 years and younger, see","The duration of"): 
        if k!="The duration of": t=re.sub(r"(?<!2\.) (?="+re.escape(k)+")","\n",t)
    out=[]
    for x in t.split("\n"):
        x=x.strip().replace("@","")
        if not x: continue
        e="&emsp;"
        if re.match(r"1\. 1\. Dep",x): x=x.replace("1. 1. Depersonalization:","1. 1. **Depersonalization:**"); lv=1
        elif x.startswith("2. Derealization") and first: x=x.replace("2. Derealization:","2. **Derealization:**"); lv=2
        elif x.startswith("2. Note:"): x=x.replace("Note:","**Note:**"); lv=1
        elif re.match(r"\d\. ",x): lv=1
        elif x.startswith("Note: The following criteria"): x="**Note:**"+x[5:]; lv=0
        elif x.startswith("Note:"): x="**Note:**"+x[5:]; lv=1
        elif x.startswith("Specify whether:"): x="*Specify* whether:"; lv=0
        elif x.startswith("Specify if:"): x="*Specify* if:"; lv=0
        elif x.startswith("With dissociative symptoms:"): x="**With dissociative symptoms:**"+x[27:]; lv=1 if first else 0
        elif x.startswith("With delayed"): x=("**With delayed expression:**"+x[24:]) if first else x; lv=1
        elif x.startswith(("Posttraumatic Stress Disorder in","Persistent Avoidance","Negative Alterations in","For children 6 years and younger, see")): x="**"+x+"**"; lv=0
        else: lv=0
        out.append("| "+e*lv+x+" |")
    return "|  |\n|---|\n"+"\n".join(out)
a="\n".join(cells(P%"")); open("n463.md","w",encoding="utf8").write(build(a,True))
b=list(cells(P%"_2")); src=b.pop(); t="\n".join(b).replace("persistent or recurrent experiences\nof unreality","X").replace("experiences\nof unreality","experiences of unreality")
open("n463_2.md","w",encoding="utf8").write(build(t,False)+"\n\n"+src)
