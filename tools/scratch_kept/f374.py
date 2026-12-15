import json,glob,re
p=glob.glob('tables/*/ch374_table374-7.md')[0]; t=open(p,encoding='utf8').read()
row=[l for l in t.split('\n') if l.startswith('| 1. The primary')][0]
A,B=[c.strip() for c in row.strip().strip('|').split('|')]
items=[];rest=A
for n in range(2,21):
    m=re.search(r'(?: |-)(?=%d\. )'%n,rest)
    cut=m.start()+(1 if rest[m.start()]=='-' else 0)
    items.append(rest[:cut]); rest=rest[cut:].lstrip()
items.append(rest)
starts=["prevention of","and physical","adjusted appropriately","very rarely","bearing entheses","the shortest","should be considered at","skin disease.","NSAIDs."]
B=B.replace('<br>',' ')
pos=[B.index(s) for s in starts]; assert pos==sorted(pos)
tails=[B[pos[i]:(pos[i+1] if i+1<len(pos) else len(B))].strip() for i in range(9)]
for i in range(9):
    sep="" if items[i].endswith('-') else " "
    items[i]=items[i]+sep+tails[i]
new="| PRINCIPLES AND RECOMMENDATIONS |\n|---|\n"+"\n".join(f"| {x} |" for x in items)
old=t[t.index('| PRINCIPLES AND'):t.index(row)+len(row)]
fx=json.load(open('tools/table_fixes.json',encoding='utf8'))
fx.append({"table":"374-7","old":old,"new":new,"why":"items 1-9 were cut at the line end with their endings in a second column; one row per item (picture p. 2934)"})
json.dump(fx,open('tools/table_fixes.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
for x in items[:10]: print(x[-90:])
