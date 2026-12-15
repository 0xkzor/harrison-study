import sys; sys.path.insert(0,"C:/Users/ppriy/AppData/Local/Temp"); from b2 import *
def joinrows(lab,n,first,second,seps):
    """put row `second` back into the row above it (seps: one joiner per column)"""
    f=F(lab,n); o=open(f,encoding="utf8").read(); L=o.split("\n")
    i=next(i for i,l in enumerate(L) if l.startswith("|") and first in cells(l)[0]); j=next(j for j in range(i+1,len(L)) if second in L[j]); assert j==i+1,(i,j)
    a,b=cells(L[i]),cells(L[j]); L[i]="| "+" | ".join((x+(s if x and y else "")+y.replace("&emsp;","")) if y else x for x,y,s in zip(a,b,seps))+" |"; del L[j]
    print(L[i][:400]); 
    if W: rec.record([(f,lab,o,"\n".join(L))],"row put back together")
if __name__=="__main__":
    joinrows("124-5",0,"Hospital-acquired","pneumonia<sup>d",[" ","<br>","<br>","<br>","<br>"])
