import sys,importlib.util,json; sys.path.insert(0,"tools"); import layout
sp=importlib.util.spec_from_file_location("old","_backup/layout.before-sidetext.py"); old=importlib.util.module_from_spec(sp); sp.loader.exec_module(old)
P=range(44,4010); n=0
for p in P:
    try: a,i=layout.analyse(p)
    except Exception as e: print(p,"ERR",e); continue
    if i["side"]:
        b,_=old.analyse(p); n+=1
        k=lambda o:[(x.kind,round(x.rect.x0),round(x.rect.y0)) for x in o if x.kind=="body"]
        print(p,i["side"],"TEXT ORDER CHANGES" if k(a)!=k(b) else "same text order",flush=True)
print(n)
