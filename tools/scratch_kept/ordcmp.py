import sys,importlib.util,re; sys.path.insert(0,"tools"); import layout
sp=importlib.util.spec_from_file_location("old","_backup/layout.before-sidetext.py"); old=importlib.util.module_from_spec(sp); sp.loader.exec_module(old)
P=[95,136,318,335,347,530,563,980,989,1011,1300,1484,1597,1632,1678,1913,2293,2955,3027,3067,3095,3229,3460,3489,3852]
def bad(o):
    t=[layout.block_text(x.blocks[0]).strip() for x in o if x.kind=="body"]; r=[]
    for a,b in zip(t,t[1:]):
        e=re.search(r"[.?!:;)”]\W*$",a) is not None or len(a)<60 ; l=re.match(r"[a-z]",b) is not None
        if (not e and not l and not re.match(r"[A-Z0-9(]",b)) or (e and l) : r.append((a[-25:],b[:25]))
    return r
for p in P:
    print(p,"old",len(bad(old.analyse(p)[0])),"new",len(bad(layout.analyse(p)[0])),bad(layout.analyse(p)[0])[:2], bad(old.analyse(p)[0])[:1])
