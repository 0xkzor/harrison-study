# python handfix.py TABLE newfile "note"  -> old = the table's grid block; checks letters; records the fix
import sys, glob, os, re, subprocess
R = r"C:/Users/ppriy/Downloads/harrison-study"
lab, nf, note = sys.argv[1], sys.argv[2], sys.argv[3]
ch = int(lab.split("-")[0])
f = glob.glob(f"{R}/tables/*/ch{ch:03d}_table{lab}.md")[0]
L = open(f, encoding="utf-8").read().split("\n")
i0 = next(i for i, l in enumerate(L) if l.startswith("|")); i1 = i0
while i1 < len(L) and L[i1].startswith("|"): i1 += 1
old = "\n".join(L[i0:i1]); new = open(nf, encoding="utf-8").read().rstrip("\n")
W = lambda t: sorted(re.sub(r"<br>|&emsp;|<sup>|</sup>|<sub>|</sub>|\*|\||---|\s", "", re.sub(r"\s*\*\(added: [^)]*\)\*", "", t)))
from collections import Counter
a, b = Counter(W(old)), Counter(W(new))
if a != b:
    print("LETTERS DIFFER: only old", dict(a - b), "only new", dict(b - a)); sys.exit(1)
if "--dry" not in sys.argv:
    subprocess.run([sys.executable, "-I", "-X", "utf8", f"{R}/tools/addfix.py", lab, "FIXED", note, old, new], check=True)
print("ok")
