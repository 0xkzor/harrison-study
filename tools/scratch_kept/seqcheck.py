# check outline marks: per indent level, marks must run in sequence (I II III / A B C / 1 2 3 / a b c), restarting under a new parent
import sys,re
ROM=["I","II","III","IV","V","VI","VII","VIII","IX","X","XI","XII","XIII","XIV","XV"]
def val(m):
    if m in ROM: return ("R",ROM.index(m)+1)
    if m.isdigit(): return ("N",int(m))
    if len(m)==1 and m.isupper(): return ("U",ord(m)-64)
    if len(m)==1 and m.islower(): return ("L",ord(m)-96)
    rl=m.upper()
    if rl in ROM: return ("r",ROM.index(rl)+1)
    return None
RANK={"R":0,"U":1,"N":2,"L":3,"r":4}
src=sys.stdin.read().split("\n")
lines=[]
for l in src:
    if not l.startswith("|") or re.match(r"^\|[-| ]+\|$",l): continue
    cells=[c.strip() for c in l.strip()[1:-1].split(" | ")]
    if not any(cells): continue
    d0=next(i for i,c in enumerate(cells) if c)
    lines.append("| "+"&emsp;"*d0+" ".join(c for c in cells if c)+" |")
last={}; bad=[]
for l in lines:
    t=l[2:-2].strip() if False else l[2:-2]; d=0
    while t.startswith("&emsp;"): t=t[6:]; d+=1
    m=re.match(r"\**\(?([0-9]+|[A-Za-z]|[ivxIVX]+)[.)]\s",t)
    if not m: continue
    v=val(m.group(1))
    if not v: continue
    if m.group(1) in ("I","V","X","i","v","x"):
        alt=("U",ord(m.group(1))-64) if m.group(1).isupper() else ("L",ord(m.group(1))-96)
        if last.get((d,alt[0]))==alt[1]-1: v=alt
    key=(d,v[0])
    for k in list(last):
        if k[0]>d or (k[0]==d and RANK[k[1]]>RANK[v[0]]): del last[k]
    # 'I' can be roman or letter: accept either continuation
    prev=last.get(key)
    ok = (prev is None and v[1]==1) or (prev is not None and v[1]==prev+1)
    if not ok and m.group(1) in ("I","V","X","i","v","x"):
        alt=("U",ord(m.group(1))-64) if m.group(1).isupper() else ("L",ord(m.group(1))-96)
        p2=last.get((d,alt[0]))
        if p2 is not None and alt[1]==p2+1: key,v,ok=(d,alt[0]),alt,True
    if not ok: bad.append(t[:50])
    last[key]=v[1]
print("SEQ OK" if not bad else "SEQ BAD: "+" || ".join(bad[:5]))
