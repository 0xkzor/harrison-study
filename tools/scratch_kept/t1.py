import sys; LC=int(sys.argv[1]); LABS=sys.argv[2:]; sys.path.insert(0,"C:/Users/ppriy/AppData/Local/Temp"); from b2 import *
import io,contextlib

for lab in LABS:
    for n in range(9):
        try: F(lab,n)
        except IndexError: break
        o=io.StringIO()
        with contextlib.redirect_stdout(o):
            try: go(lab,n,w=False,lc=LC,para=True,starts={"":"ALL"})
            except (SystemExit,Exception) as x: print("ERR",repr(x)[:100])
        for l in o.getvalue().split("\n"):
            if l.startswith("    |"): print("   ","|".join(c.strip()[:70] for c in re.split(r"(?<!\\\\)\|",l.strip()[1:-1])))
            elif l.strip() and "'left'" not in l: print(l[:160])
