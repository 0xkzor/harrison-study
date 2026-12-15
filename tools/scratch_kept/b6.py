import sys; sys.path.insert(0,"C:/Users/ppriy/AppData/Local/Temp")
from b2 import *
V="compared with the picture by eye: every cell right"
def row(lab,n,starts,news,why,verdict,check=True):
    f=F(lab,n); o=open(f,encoding="utf8").read(); L=o.split("\n")
    for st,nw in zip(starts,news):
        i=[k for k,l in enumerate(L) if l.startswith(st)]
        if len(i)!=1: print("ROW",lab,st[:50],len(i)); return
        L[i[0]:i[0]+1]=nw.split("\n")
    t="\n".join(x for x in L if x!="@@"); print("##row",lab)
    if W: rec.record([(f,lab,o,t)],why,verdict,check)
if __name__=="__main__":
    row("141-4",0,["| Confirm objective"],["| Confirm objective evidence of urethritis. If patient was reexposed to untreated or new partner, repeat treatment of patient and partner.<br>If patient was not reexposed, consider infection with T. vaginalis<sup>b</sup> or antibiotic-resistant M. genitalium<sup>c</sup>, and treat accordingly (metronidazole for trichomoniasis; azithromycin for M. genitalium followed by moxifloxacin if needed). |  |"],"last sentence had been cut over two columns with its words out of order; put back in printed order (picture p. 1142)",V)
    f=F("222-5"); o=open(f,encoding="utf8").read(); a=o.index("|  |  |  |  |  |\n"); b=o.index("| Amphotericin B")
    t=o[:a]+"| DRUG | TENTATIVE RESISTANCE BREAKPOINTS<sup>a</sup> | MIC RANGE, μg/mL *(added: over the last 3 columns)*<br>MIC | MIC<sub>50</sub> | MIC<sub>90</sub> |\n|---|---|---|---|---|\n"+o[b:]
    if W: rec.record([(f,"222-5",o,t)],"three-line heading put back together (picture p. 1754)",V)
    edit("250-2",0,[("CLASS ACTIONS I |","CLASS ACTIONS *(added: over the next 4 columns, I to IV)*<br>I |")],"CLASS ACTIONS stands over the four columns I to IV (picture p. 1959)",V)
    row("402-5",0,["| Other causes of"],["| Other causes of testicular/ovotesticular DSD include: COUP-TF2/NR2F2 (congenital heart disease), RSPO1 (palmar plantar hyperkeratosis, squamous cell skin carcinoma), WNT4 (SERKAL syndrome), WT1 (in zinc finger 4), dysregulation/duplication of SOX3 (Xq27) and SOX9 (dup17q24) |  |  |  |  |  |"],"a full-width line had been cut over 6 columns with its words out of order; put back (picture p. 3144)",V)
    row("349-2",0,["| Serum GGT","| Serum bile"],["| Serum GGT | Normal | Normal | Normal | Normal | Normal | Normal | ↑↑ |","| Serum bile acids | Normal | Normal | ↑↑ | ↑↑ during episodes | ↑↑ | ↑↑ during episodes | ↑↑ |"],"the two arrow cells of PFIC3 were missing (picture p. 2684)",V,False)
    row("316-3",0,["| Pulmonary edema","| Cardiogenic shock<br>","| Acute mitral","| Hypovolemic","| Septic"],[
     "| Pulmonary edema | ↔↑ | ↔↑ | ↔↑ | ↑ | ↑ | ↑ | ↔↓ | ↑ |",
     "| Cardiogenic shock |  |  |  |  |  |  |  |  |\n| &emsp;LV failure | ↔↑ | ↔↑ | ↔↑ | ↔↑ | ↑ | ↑ | ↓ | ↔↑ |\n| &emsp;RV failure<sup>c</sup> | ↑ | ↓↔↑<sup>d</sup> | ↑ | ↓↔↑<sup>d</sup> | ↔↓↑<sup>d</sup> | ↓↔↑<sup>d</sup> | ↓ | ↑ |",
     "| Acute mitral regurgitation | ↔↑ | ↑ | ↔↑ | ↑ | ↑ | ↑ | ↔↓ | ↔↑ |",
     "| Hypovolemic shock | ↓ | ↔↓ | ↔↓ | ↓ | ↓ | ↓ | ↓ | ↑ |",
     "| Septic shock | ↓ | ↔↓ | ↔↓ | ↓ | ↓ | ↓ | ↑ | ↓ |"],"arrow cells of the last four columns were missing in 4 rows; LV and RV failure on their own rows (picture p. 2372)",V,False)
    row("253-2",0,["| Holding breath","|---","| Submerge"],["| Holding breath while bearing down to increase intrathoracic pressure | Breathing hard into a syringe against pressure to increase intrathoracic pressure | Raise legs abruptly to increase venous return |","|---|---|---|","| Submerge face into cold water (diver’s reflex) | Carotid sinus massage | Adenosine |"],"six drawings with their captions, 3 columns by 2 rows; empty columns removed (picture p. 1977)",V)
    f=F("479-3"); o=open(f,encoding="utf8").read(); L=o.split("\n"); out=[]
    for l in L:
        if l.startswith("| KRAS | Noonan") : 
            c=cells(l); out+=["| KRAS | Noonan’s syndrome | AD | 163950 |","|  | Cardio-facio-cutaneous syndrome 1 | AD | 115150 |"]
        elif l.startswith(("| Familial hyper","| Polycystic","| Noonan’s")):
            c=cells(l); q=[x.strip().split("<br>") for x in c[1:]]; assert len({len(x) for x in q})==1,[len(x) for x in q]
            lab=c[0].strip().split("<br>"); z=[""]*len(q[0]); z[0]=lab[0]
            if len(lab)>1: z[1]="&emsp;"+lab[1]; z[12]="&emsp;"+lab[2]; assert q[0][12]=="MT-T1"
            out+=["| "+" | ".join([z[i]]+[x[i] for x in q])+" |" for i in range(len(z))]
        else: out.append(l)
    t="\n".join(out).replace("|  |  ","|  | ") if False else "\n".join(out)
    if W: rec.record([(f,"479-3",o,t)],"one row per gene; the two sub-headings stand at their printed heights (picture p. 3831)",V)
    row("249-3",0,["| Right atrium pressure |","| Right ventricle end-diastolic","|  | Equals left"],["| Right atrium pressure | ↑ | ↑ | ↑ (Fails to decrease by 50% or to <10 mmHg after pericardiocentesis) | ↑ |",
     "| Right ventricle end-diastolic pressure | Equals left ventricular end-diastolic pressure within 5 mmHg | >1/3 right ventricular systolic pressure<br>Equals left ventricular end-diastolic pressure within 5 mmHg | >1/3 right ventricular systolic pressure<br>Equals left ventricular end-diastolic pressure within 5 mmHg | <1/3 right ventricular systolic pressure<br>Less than left ventricular end-diastolic pressure by ≥5 mmHg |","@@"],"arrow cell of restrictive cardiomyopathy was missing; the end-diastolic row is one printed row (picture p. 1949)",V,False)
    row("422-6",0,["| PHP2","| Acrodys"],["| PHP2 | Yes | Normal (but ↓ phosphaturic response) | ↑ | No | No | No |","| Acrodysostosis due to PRKAR1A mutations with hormonal resistance | Yes | Normal<br>(but ↓ phosphaturic response) | ↑ | No | Yes | Yes |"],"two arrow cells of SERUM PTH were missing (picture p. 3331)",V,False)
