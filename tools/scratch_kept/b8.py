import sys,json; sys.path.insert(0,"C:/Users/ppriy/AppData/Local/Temp")
from b7 import *
WHY="line breaks and sub-rows set from the measured line positions in the PDF"
S="*(added: same cell as the row above)*"
done={"249-3","352-4","398-1","409-1","61-3","419-4","229-1","401-1"}
J=json.load(open("C:/Users/ppriy/AppData/Local/Temp/brkfix.json",encoding="utf8"))
for o in J:
    if o["lab"] in done: continue
    t=open(o["f"],encoding="utf8").read(); n=t; ok=True
    for a,b in o["pairs"]:
        if o["lab"]=="58-1" and "<br></sup>" in b or re.search(r"<br><sup>–",b): b=a.replace("8 ± 2 or<br>","8 ± 2<br>or<br>")
        if o["lab"] in("196-3","284-6") and "\n" in b:
            x,y=b.split("\n"); cx=cells(x); cy=cells(y); cy=[(S if not q.strip() and p.strip() and k else q) for k,(p,q) in enumerate(zip(cx,cy))]; b=x+"\n| "+" | ".join(q.strip() for q in cy)+" |"
        if n.count(a)!=1: print("??",o["lab"],n.count(a),a[:60]); ok=False; break
        n=n.replace(a,b)
    if ok and W: print(o["lab"],end=" "); rec.record([(o["f"],o["lab"],t,n)],WHY)
C="Patient has history of allergic contact dermatitis to topical agent and then receives systemic medication that is structurally related, e.g., formaldehyde (skin), aspartame (oral)"
block("61-3",0,"| Contact |","| Contact |",f"""| Contact | Local:<br>Erythema, crusting, vesicles, and bullae | Depends on offending agent | Irritant—onset often within hours<br>Allergic—delayed-type hypersensitivity; lag time of 48 h with rechallenge | Patch testing; repeat open application test | Remove irritant or allergen; topical glucocorticoids; oral antihistamines; oral/IM glucocorticoids (short-term) |
|  | Systemic: Erythema, fine scale, crust | Generalized vs major intertriginous zones (especially groin) | {C} | Patch testing | Same as local |""","contact dermatitis: local and systemic on their own rows (compared with the picture)",None)
N_="*(added: the book prints these dose lines one line higher than the two drug names; they are matched here in printed order)*"
block("419-4",0,"| PCSK9","| PCSK9",f"""| PCSK9 inhibitors | Elevated LDL-C |  |  |  |  |
| &emsp;Evolocumab (Ab) |  | 140 mg SC every 2 weeks {N_} | 420 mg SC every 1 month (HoFH) | ↓ PCSK9 activity due to Ab inhibition → ↑ LDL receptors | Injection site reactions |
| &emsp;Alirocumab (Ab) |  | 75 mg SC every 2 weeks | 150 mg SC every 2 weeks | {S} | {S} |
| &emsp;Inclisiran (siRNA) |  | 300 mg SC every 6 months | 300 mg SC every 6 months | ↓ PCSK9 synthesis due to siRNA silencing → ↑ LDL receptors | Injection site reactions |""","PCSK9 inhibitors: one row per drug (compared with the picture)",None)
E=lambda s:"<br>".join("&emsp;"+x for x in s.split("/"))
a1=E("Addison’s disease/Hypoparathyroidism/Hypogonadism/*Graves’ disease or autoimmune thyroiditis*/*Type 1 diabetes*")
a2=E("Addison’s disease/Type 1 diabetes/*Graves’ disease or autoimmune thyroiditis*/*Hypogonadism*")
b1=E("Mucocutaneous candidiasis/Chronic active hepatitis/Pernicious anemia/Vitiligo/Asplenism/Ectodermal dysplasia/*Alopecia*/*Malabsorption syndromes*/*IgA deficiency*")
b2=E("Celiac disease, dermatitis herpetiformis/Pernicious anemia/Vitiligo/*Alopecia*/*Myasthenia gravis*/*IgA deficiency*/*Parkinson’s disease*/*Idiopathic thrombocytopenia*")
f=F("401-1"); L=[l for l in open(f,encoding="utf8").read().split("\n") if l.startswith("|")]
block("401-1",0,L[2][:60],L[3][:60],f"""| **Endocrine**<br>{a1} | **Endocrine**<br>{a2} | IPEX (immune dysfunction polyendocrinopathy X-linked)<br>Thymic tumors<br>Anti-insulin receptor antibodies<br>POEMS syndrome<br>Insulin autoimmune syndrome (Hirata’s syndrome)<br>Adult combined pituitary hormone deficiency (CPHD) with anti-Pit1 autoantibodies<br>Kearns-Sayre syndrome<br>DIDMOAD syndrome |
| **Nonendocrine**<br>{b1} | **Nonendocrine**<br>{b2} | Congenital rubella associated with thyroiditis and/or diabetes |""","three separate lists side by side: one line per disease, indented under its heading; italics put back (the note gives them a meaning)",None)
