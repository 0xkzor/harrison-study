# printed pieces inside a table's grid that no cell uses (arrows, plus signs, repeated words)
import sys; sys.path.insert(0,"C:/Users/ppriy/AppData/Local/Temp")
import prove as P; from prove import *
src=open("C:/Users/ppriy/AppData/Local/Temp/prove.py",encoding="utf8").read()
src=src.replace('    return lab,p,"ok" if not why else "open",why\nif','    G.append((f,lab,p,nm,[q["t"].strip() for q in S if by and id(q) not in used and y0-1<=q["y"]<=y1+30 and q["t"].strip()],sum((collections.Counter(c for c in q["t"] if not c.isalnum() and not c.isspace()) for q in S if by and y0-1<=q["y"]<=y1+1),collections.Counter()),collections.Counter(c for c in TAG.sub(" ",re.sub(r"\\*\\(added: [^)]*\\)\\*","","\\n".join("\\n".join(x) for x in rows))) if not c.isalnum() and not c.isspace())))\n    return lab,p,"ok" if not why else "open",why\nif')
G=[]; exec(src.split("if __name__")[0])
for f in sorted(glob.glob(R+"/tables/*/*.md")):
    try: prove(f)
    except Exception as e: print("ERR",f[-40:],repr(e)[:80])
out=[]
for f,lab,p,nm,un,a,b in G:
    miss={c:n for c,n in (a-b).items() if c not in "*|&;-­"}; ext={c:n for c,n in (b-a).items() if c not in "*|&;-"}
    out.append((f,lab,p,nm,un,miss,ext))
json.dump(out,open(T+"/sym.json","w",encoding="utf8"),ensure_ascii=False)
k=[o for o in out if any(c in "↑↓↔→←±+−≥≤><%°×" for c in o[5])]
print(len(out),"parts; with missing signs:",len(k))
for o in k: print(o[1],"p",o[2],"nm",o[3],"MISS",o[5],"EXTRA",o[6],"|",[u[:20] for u in o[4][:4]])
