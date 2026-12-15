"""brfix.py TABLE "note" "a|b" ...  -> for each pair, adds a fix replacing 'a b' with 'a<br>b'
(only a line break inside a cell; letters unchanged). Records one FIXED verdict."""
import json,sys,subprocess
tab,note,*pairs=sys.argv[1:]
fx=json.load(open('tools/table_fixes.json',encoding='utf8'))
for p in pairs:
    a,b=p.split('|'); fx.append({"table":tab,"old":a+" "+b,"new":a+"<br>"+b,"why":"line break as printed: "+note})
json.dump(fx,open('tools/table_fixes.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
subprocess.run([sys.executable,'-I','-X','utf8','tools/addfix.py',tab,'FIXED',note],check=True)
