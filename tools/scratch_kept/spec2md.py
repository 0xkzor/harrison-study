import sys
print("|  |\n|---|")
for l in open(sys.argv[1],encoding='utf8').read().strip().split("\n"):
    d,t=l.split(" ",1); print("| "+"&emsp;"*int(d)+t+" |")
