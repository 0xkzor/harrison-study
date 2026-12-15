import json,glob,re
p=glob.glob('tables/*/ch358_table358-1.md')[0]; t=open(p,encoding='utf8').read()
fx=json.load(open('tools/table_fixes.json',encoding='utf8'))
rows=[l for l in t.split('\n') if l.startswith('| ') and not l.startswith('| **') and not l.startswith('| TEST')]
def cells(l): return [c.strip() for c in l.strip().strip('|').split('|')]
def build(tests,pr,co,heads):
    out=[];k=0
    for x in tests:
        if x in heads: out.append(f"| *{x}* |  |  |".replace('*',''))  # heading line, plain
        else: out.append(f"| {x} | {pr[k]} | {co[k]} |"); k+=1
    assert k==len(pr)==len(co),(k,len(pr),len(co))
    return "\n".join(out)
# block 1
T,P,C=cells(rows[0]); tests=T.split('<br>'); pr=P.split('<br>'); co=C.split('<br>')
pr.pop(1); co.pop(1)
n1=build(tests,pr,co,{"Amylase"})
# block 2
T,P,C=cells(rows[1]); a,b=T.split('<br>',1)
tests=re.split(r' (?=1\. )',a)+b.split('<br>')
n2=build(tests,P.split('<br>'),C.split('<br>'),{"Radiologic and radionuclide tests"})
# block 3
T,P,C=cells(rows[2])
tests=re.split(r' (?=1\. )| (?=Measurement )|<br>',T)
pr=P.replace(' Secretin-stimulated collection','<br>Secretin-stimulated collection').split('<br>')
H={"Direct stimulation of the pancreas with analysis of duodenal contents","Measurement of intraluminal digestion products","Measurement of pancreatic enzymes in feces"}
n3=build(tests,pr,C.split('<br>'),H)
for old,new in zip(rows,[n1,n2,n3]):
    fx.append({"table":"358-1","old":old,"new":new,"why":"one row per test so principle and comment sit beside their test (picture p. 2782)"})
json.dump(fx,open('tools/table_fixes.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print(n3[:700])
