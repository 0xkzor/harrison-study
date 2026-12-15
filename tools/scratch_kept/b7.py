import sys; sys.path.insert(0,"C:/Users/ppriy/AppData/Local/Temp")
from b6 import *
def block(lab,n,first,last,new,why,verdict=V,check=True):
    f=F(lab,n); o=open(f,encoding="utf8").read(); L=o.split("\n")
    a=[i for i,l in enumerate(L) if l.startswith(first)]; b=[i for i,l in enumerate(L) if l.startswith(last)]
    if len(a)!=1 or len(b)!=1: print("BLOCK",lab,len(a),len(b)); return
    t="\n".join(L[:a[0]]+new.strip("\n").split("\n")+L[b[0]+1:]); print("##block",lab)
    if W: rec.record([(f,lab,o,t)],why,verdict,check)
    else:
        x,y=Counter("".join(rec.W(o))),Counter("".join(rec.W(t))); print("  letters -",dict(x-y),"+",dict(y-x))
from collections import Counter
if __name__=="__main__":
    block("398-1",0,"| ACTH-Dependent","| Adrenocortical carcinoma","""| **ACTH-Dependent Cushing’s Syndrome** |  | **90** |
| Cushing’s disease (= ACTH-producing pituitary adenoma) | 4:1 | 75 |
| Ectopic ACTH syndrome (due to ACTH secretion by bronchial or pancreatic carcinoid tumors, small-cell lung cancer, medullary thyroid carcinoma, pheochromocytoma, and others) | 1:1 | 15 |
| **ACTH-Independent Cushing’s Syndrome** | **4:1** | **10** |
| Adrenocortical adenoma |  | 5–10 |
| Adrenocortical carcinoma |  | 1 |""","three rows had been glued into one; one row per cause (compared with the picture)")
    f=F("409-1"); edit("409-1",0,[("Calcium channel blockers Methyldopa","Calcium channel blockers<br>Methyldopa"),("Beta blockers Guanethidine","Beta blockers<br>Guanethidine"),("<br>Omeprazole<br>Esomeprazole<br>Pantoprazole<br>Rabeprazole","<br>&emsp;Omeprazole<br>&emsp;Esomeprazole<br>&emsp;Pantoprazole<br>&emsp;Rabeprazole")],"missing line breaks; the four PPIs indented (picture)",V)
    U="No treatment; monitor, %s in patients >40, with family history of cirrhosis or hepatocellular carcinoma, with extrahepatic manifestations, with a history of previous treatment, and/or with liver biopsy (or noninvasive fibrosis determination) evidence for moderate to severe inflammation or fibrosis"
    E_=" *(added: no recommendation is printed beside this line)*"
    block("352-4",0,"| HBeAg-reactive","| HBeAg-negative",f"""| HBeAg-reactive | <sup>b</sup> | >2 × 10<sup>4</sup> | ≤2 × ULN<sup>c</sup> | {U%"except"} |
|  | Chronic hepatitis | >2 × 10<sup>4d</sup> | >2 × ULN<sup>d</sup> | Treat<sup>d</sup> |
|  | *Cirrhosis:* |  |  |  |
|  | Cirrhosis compensated | >2 × 10<sup>3</sup> | < or > ULN | Treat<sup>d</sup> with oral agents, not PEG IFN |
|  |  | <2 × 10<sup>3</sup> | >ULN | Treat<sup>d</sup> with oral agents, not PEG IFN; refer for liver transplantation |
|  | Cirrhosis decompensated | Detectable | < or > ULN | Observe; refer for liver transplantation |
|  |  | Undetectable | < or > ULN |{E_} |
| HBeAg-negative | <sup>b</sup> | ≤2 × 10<sup>3</sup> | ≤ULN | Inactive carrier; treatment not necessary |
|  | Chronic hepatitis | >2 × 10<sup>3</sup> | 1 to >2 × ULN<sup>d</sup> | {U%"except"} |
|  | Chronic hepatitis | >2 × 10<sup>3</sup> | >2 × ULN<sup>d</sup> | Treat<sup>e,f</sup> |
|  | *Cirrhosis:* |  |  |  |
|  | Cirrhosis compensated | >2 × 10<sup>3</sup> | < or > ULN | Treat<sup>d</sup> with oral agents, not PEG IFN |
|  |  | <2 × 10<sup>3</sup> | >ULN | Treatment suggested<sup>f</sup> |
|  | Cirrhosis decompensated | Detectable | < or > ULN | Treat<sup>d</sup> with oral agents<sup>g</sup>, not PEG IFN; refer for liver transplantation |
|  |  | Undetectable | < or > ULN | Observe; refer for liver transplantation |""","each clinical group had all its lines in one row; one row per printed line, recommendation beside its own HBV DNA and ALT values (compared with the picture)",check=True)
    block("111-2",0,"| Early Pro/Pre","| Early Pro/Pre","""| Early Pro/Pre T-ALL | No additional differentiation markers, mostly CD2–/(+), SCD3–, CD1a– | 6% |  |  |  |  |
| Cortical T-ALL | CD1a+, sCD3± | 12% |  |  |  |  |
| Mature T-ALL | sCD3+, CD1a– | 6% |  |  |  |  |""","three subtypes on their own rows (picture)",V)
