import json
t=open('tables/18-aging/ch489_table489-7.md',encoding='utf8').read()
a=t.index('|  |  |  |'); b=t.index('\n\nSource:')
items=["1. Evaluate geriatric patients thoroughly to identify all conditions that could (a) benefit from drug treatment; (b) be adversely affected by drug treatment; and (c) influence the efficacy of drug treatment.",
"2. Manage medical conditions without drugs as often as possible.","3. Know the pharmacology of the drug(s) being prescribed.",
"4. Consider how the clinical status (e.g., renal function, hydration) of each patient could influence the pharmacology of the drug(s).",
"5. Avoid potentially serious adverse drug-drug interactions.",
"6. For drugs or their active metabolites eliminated predominantly by the kidney, use a formula to approximate age-related changes in renal function and adjust dosages accordingly; the Cockcroft-Gault formula (below) is probably safer as it tends to underestimate creatinine clearance.",
"Creatinine clearance = [(140 − age) × body weight (kg)] / (72 × serum creatinine level) (× 0.85 for women)",
"7. If there is a question about drug dosage, start with smaller doses and increase gradually until the drug is effective or intolerable side effects are observed.",
"8. Drug blood concentrations can be helpful in monitoring several potentially toxic drugs used in the geriatric population.",
"9. Help to ensure adherence by:<br>a. Making drug regimens and instructions as simple as possible<br>b. Using the same dosage schedule for all drugs whenever feasible (e.g., once or twice per day)<br>c. Timing the doses in conjunction with a daily routine<br>d. Paying attention to impaired cognitive function, diminished hearing, and poor vision when instructing patients and labeling prescriptions<br>e. Instructing relatives and caregivers on the drug regimen<br>f. Enlisting other health professionals (e.g., home health aides, pharmacists) to help ensure compliance<br>g. Making sure the older patient can get to a pharmacist (or vice versa), can afford the prescriptions, and can open the container<br>h. Using aids (e.g., special pillboxes and drug calendars) whenever appropriate<br>i. Performing careful medication adjudication and patient/family education at the time of every hospital discharge<br>j. Keeping updated medication records and review them at each visit<br>k. Reviewing knowledge of and adherence with drug regimens regularly",
"10. Monitor older patients frequently for adherence, drug effectiveness, and adverse effects, and adjust drug therapy accordingly."]
new="| GENERAL RECOMMENDATIONS |\n|---|\n"+"\n".join(f"| {x} |" for x in items)
# sanity: every word of the old grid appears in new (formula letters aside)
import re
ow=re.findall(r"[A-Za-z]{3,}",t[a:b]); nw=set(re.findall(r"[A-Za-z]{3,}",new))
print([w for w in ow if w not in nw])
fx=json.load(open('tools/table_fixes.json',encoding='utf8'))
fx.append({"table":"489-7","old":t[a:b],"new":new,"equation":True,"why":"items 1-10 and the Cockcroft-Gault formula were split over 3 columns; written out item by item from the picture p. 3930 (header row GENERAL RECOMMENDATIONS added: the printed table has no column head)"})
json.dump(fx,open('tools/table_fixes.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
