import re,sys
for b in re.split(r"(?=^## )",open("asok.txt","rb").read().decode("utf8","replace"),flags=re.M):
    if "row " not in b or b.startswith(("## 78-7","## 229")): continue
    if len(sys.argv)>1 and b.split()[1] not in sys.argv[1:]: continue
    L=b.rstrip().split("\n"); print(L[0][:60].strip())
    for l in L[1:]:
        if l.startswith("row"): print(" ",l.strip())
        elif l.startswith("    |"): print("   ","|".join(c.strip()[:34] for c in l.strip()[1:-1].split("|")))
