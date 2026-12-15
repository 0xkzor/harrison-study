import json,glob
p=glob.glob('tables/*/ch298_table298-5.md')[0]; t=open(p,encoding='utf8').read()
a=t.index('|  |  |  |  |  |  |'); b=t.index('| Preferred regular')
old=t[a:b]
new=("Address exposures and comorbidities (see Tables 298-2 and 298-3)<br>Confirm inhaler technique and optimize adherence<br>Move up or down steps based on control (see Table 298-3)\n\n"
"|  | STEP 1 | STEP 2 | STEP 3 | STEP 4 | STEP 5 |\n|---|---|---|---|---|---|\n")
assert "<br><br>" in old
r=t[t.index('| As-needed'):]; r=r[:r.index('\n')]
r2=("| As-needed (PRN) reliever therapy | ICS/formoterol (low dose) or SABA<sup>b</sup> or ICS/SABA<sup>f</sup> | ICS/formoterol<br>(low dose)<sup>a</sup>, or PRN concomitant ICS and SABA<sup>a,b</sup> or SABA<sup>e,b</sup> or ICS/SABA<sup>f</sup> | "
"ICS/formoterol (low or medium dose)<sup>d</sup> or ICS/SABA<sup>f</sup> *(added: one cell across steps 3, 4 and 5)* |  |  |")
fx=json.load(open('tools/table_fixes.json',encoding='utf8'))
fx.append({"table":"298-5","old":old,"new":new,"why":"the three lines over the steps were an empty header row; step names are the real column heads (picture p. 2268)"})
fx.append({"table":"298-5","old":r,"new":r2,"why":"reliever cell for steps 3-5 is one merged cell; its footnote letters d and f had slid into the next columns"})
json.dump(fx,open('tools/table_fixes.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
