import sys; sys.path.insert(0,"C:/Users/ppriy/AppData/Local/Temp")
from b12 import *
import glob
V3="the heading rows were checked against the printed rules in the PDF; the other rows were checked by their measured positions"
# table -> {column of the heading text now : (first,last) column covered}, 0-based
M={"4-1":{1:(1,2)},"8-2":{2:(2,3)},"8-3":{1:(1,2)},"13-1":{1:(1,2),3:(3,4)},"19-1":{2:(1,3)},"58-1":{2:(2,4)},"60-3":{2:(2,3)},"67-3":{2:(0,3)},"73-1":{1:(0,2),4:(3,5)},
"83-7":{2:(1,3)},"85-1":{2:(0,4)},"85-2":{3:(3,4)},"87-2":{1:(0,4)},"92-2":{2:(1,6)},"105-6":{1:(1,2)},"105-8":{1:(1,2)},"108-5":{1:(1,3)},"118-2":{4:(4,6)},"118-3":{4:(4,5)},
"123-8":{1:(1,3)},"128-1":{2:(0,4)},"131-1":{1:(1,2)},"133-4":{1:(0,2)},"133-7":{1:(1,2)},"148-1":{2:(1,3)},"164-3":{1:(1,2)},"165-1":{1:(1,2)},"165-2":{2:(1,3),4:(4,4)},
"172-1":{1:(1,2)},"175-2":{1:(1,3)},"183-2":{1:(1,2)},"183-4":{1:(1,2),3:(3,4)},"199-2":{2:(1,4)},"206-3":{3:(2,5)},"208-9":{1:(1,2),3:(3,4)},"210-1":{1:(1,2)},"223-1":{1:(1,3)},
"223-2":{2:(1,4)},"231-1":{2:(1,5)},"234-4":{2:(1,2)},"239-1":{2:(1,5)},"241-3":{1:(1,2)},"261-2":{2:(2,3)},"325-2":{1:(1,2),3:(3,4),5:(5,6)},"335-9":{1:(1,2)},"345-1":{2:(1,3)},
"349-1":{1:(1,2)},"350-6":{1:(0,3)},"400-4":{3:(2,6)},"402-3":{3:(3,4)},"407-1":{2:(2,3),4:(4,5)},"416-5":{1:(1,3)},"419-3":{1:(1,2),4:(3,4),5:(5,5)},"434-3":{4:(3,6)},
"436-9":{6:(6,7)},"441-3":{0:(0,1)},"450-1":{0:(0,2),3:(3,5)},"483-1":{1:(1,2),3:(3,4)},"489-3":{3:(3,5)},"498-3":{1:(1,2)},"416-3":{1:(1,2)}}
def note(a,z,n): return "" if a==z else (" *(added: over all columns)*" if (a,z)==(0,n-1) else f" *(added: over columns {a+1} to {z+1})*")
cc=lambda l:[c.strip() for c in l.strip()[1:-1].split("|")]
items=[]
for lab,m in M.items():
    c=int(lab.split("-")[0])
    for f in glob.glob(f"{rec.R}/tables/*/ch{c:03d}_table{lab}.md")+glob.glob(f"{rec.R}/tables/*/ch{c:03d}_table{lab}_*.md"):
        o=open(f,encoding="utf8").read(); L=o.split("\n"); g=[i for i,l in enumerate(L) if l.startswith("|")]
        if not g: continue
        h,b=cc(L[g[0]]),cc(L[g[2]])
        if any(not h[k] for k in m if k<len(h)) or {k for k,x in enumerate(h) if x}!=set(m) or len(h)!=len(b): print("SKIP",lab,f[-8:],h[:6],b[:4]); continue
        new=list(b)
        for k,(a,z) in m.items(): new[a]=h[k]+note(a,z,len(h))+("<br>"+b[a] if b[a] else "")
        L[g[0]]="| "+" | ".join(new)+" |"; del L[g[2]]
        t="\n".join(L); ok=rec.W(o)==rec.W(t); items.append((f,lab,o,t))
        if not ok: print("LETTERS",lab)
        print(lab,"|",L[g[0]][:230])
def hand(lab,first,last,new): whole(lab,0,first,last,new,"stacked headings joined into one heading row, with the columns each one covers (compared with the picture)")
if W:
    rec.record(items,"shared headings and column headings joined into one heading row, with the columns each one covers (measured from the printed rules)")
hand("133-1","|  |  |  | PROPORTION","| ORGANISM(S)","| ORGANISM(S) | PROPORTION OF CASES *(added: over columns 2 to 8)*<br>NATIVE-VALVE IE *(added: over columns 2 to 3)*<br>COMMUNITY-ACQUIRED (N = 1718) | HEALTH CARE–ASSOCIATED (N = 1110) | PROSTHETIC-VALVE IE AT INDICATED TIME OF ONSET (MONTHS) AFTER VALVE SURGERY *(added: over columns 4 to 6)*<br><2 (N = 144) | >2-12 (N = 31) | >12 (N = 194) | TAVR PVE<br>(N = 295) | CIED-IE<br>(N = 337) |\n|---|---|---|---|---|---|---|---|")
hand("208-2","|  |  | AGE ON","| STAGE","| STAGE<sup>a</sup> | AGE ON DATE OF CD4 T+ LYMPHOCYTE TEST *(added: over columns 2 to 7)*<br><1 YEAR *(added: over columns 2 to 3)*<br>CELLS/μL | % | 1–5 YEARS *(added: over columns 4 to 5)*<br>CELLS/μL | % | 6 YEARS THROUGH ADULT *(added: over columns 6 to 7)*<br>CELLS/μL | % |\n|---|---|---|---|---|---|---|")
hand("374-1","|  |  | SPONDYLO","| CONDITION","| SPONDYLOARTHRITIS (SPA) *(added: over all columns)*<br>AXIAL SPONDYLOARTHRITIS (axSpA) *(added: over columns 1 to 2)*<br>CONDITION | CLINICAL FEATURES | PERIPHERAL SPONDYLOARTHRITIS (pSpA) *(added: over columns 3 to 4)*<br>CONDITION | CLINICAL FEATURES |\n|---|---|---|---|")
f=F("290-2"); o=open(f,encoding="utf8").read()
t=o.replace("| **Low Clinical Likelihood of DVT if Point Score Is Zero or Less; Moderate** |  |\n|---|---|\n\n**Likelihood if Score","**Low Clinical Likelihood of DVT if Point Score Is Zero or Less; Moderate Likelihood if Score")
print("290-2",rec.W(o)==rec.W(t),o!=t)
if W: rec.record([(f,"290-2",o,t)],"the line above the table had been cut in two")
