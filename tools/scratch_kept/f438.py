import json
old=[l for l in open('tables/13-neurologic-disorders/ch438_table438-1.md',encoding='utf8').read().split('\n') if l.startswith('| IV access')][0]
new=("| IV access with two peripheral IV lines (avoid arterial or central line placement)<br>Review eligibility for stroke thrombolysis<br>"
"Administer 0.9 mg/kg IV (maximum 90 mg) rtPA IV as 10% of total dose by bolus, followed by remainder of total dose over 1 h<sup>c</sup><br>"
"Or Administer 0.25 mg/kg IV (maximum 25 mg) tenecteplase IV push over 5 s<sup>d</sup><br>Frequent cuff BP monitoring<br>"
"No other antithrombotic treatment for 24 h<br>For decline in neurologic status or uncontrolled BP, stop infusion, give cryoprecipitate, and reimage brain emergently<br>"
"Avoid urethral catheterization for ≥2 h |  |")
fx=json.load(open('tools/table_fixes.json',encoding='utf8'))
fx.append({"table":"438-1","old":old,"new":new,"why":"one line per step; footnote marks c and d back on the rtPA and tenecteplase doses (picture p. 3484)"})
json.dump(fx,open('tools/table_fixes.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
