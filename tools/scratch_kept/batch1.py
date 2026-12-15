import sys; _W="--write" in sys.argv; sys.argv=["x"]; sys.path.insert(0,"C:/Users/ppriy/AppData/Local/Temp")
from autosplit import *
W=_W
J={k:None for k in "78-7 6-5 83-5 105-4 131-7 136-1 136-2 141-2 161-1 177-2 186-4 222-4 318-1 333-3 368-1 385-3 438-3 441-6 446-5 463-10 463-9 476-2 489-10 113-4 439-2 463-8".split()}
J.update({"138-3":["Others"],"317-3":["NSVT or abnormal","Congenital Long QT","Catecholaminergic","Brugada","Familial Cardiomyopathy","Left Ventricular Noncomp"],"457-4":["CMT1A","CMT4A"],"369-1":["Arthralgias","Preeclampsia","Autoimmune hemolytic"],"248-2":["Cine myocardial tagging","Myocardial perfusion imaging"]})
fs=collections.defaultdict(list)
for f in sorted(glob.glob(R+"/tables/*/*.md")):
    m=re.search(r"TABLE (\S+?), printed",open(f,encoding="utf8").read())
    if m: fs[m[1]].append(f)
for lab,only in J.items():
    for f in fs[lab]:
        l,p,e=edges_of(f)
        if not e: print(lab,p,"NO EDGES"); continue
        try:
            nt,bad=run(f,l,p,e,write=W and lab!="113-4",only=only,starts={"NSVT or abnormal":["NSVT","Estimated"],"A full hypomanic":["Note: A full","Note: Criteria","Major Depressive Episode"]},show=lab in("113-4","439-2","463-8","457-4","369-1","248-2"))
            if lab=="113-4":
                o=open(f,encoding="utf8").read(); pre=None; out=[]
                for x in nt.split("\n"):
                    if x.startswith("|") and x not in o.split("\n") and x.endswith("|  |"): x=x[:-3]+" *(added: same disease as the row above)* |"; x=x.replace("|  *(","| *(")
                    out.append(x)
                print("\n".join(x for x in out if "added" in x)[:400])
                if W: rec.record([(f,l,o,"\n".join(out))],"translocations and genes paired row by row (measured in the PDF)")
        except (SystemExit,Exception) as x: print(lab,p,"ERR",repr(x)[:150])
