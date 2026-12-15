import sys,re; sys.path.insert(0,"tools"); import layout
n=0; prev=None
for p in range(44,4010):
    try: o,_=layout.analyse(p)
    except Exception as e: print(p,"ERR",e); continue
    B=[x for x in o if x.kind=="body"]
    t=[(p,x,layout.block_text(x.blocks[0]).strip()) for x in B]
    for (pa,xa,a),(pb,xb,b) in zip(([prev] if prev else [])+t, t if prev else t[1:]):
        # only where the text jumps: new column or page
        if pa==pb and abs(xa.rect.x0-xb.rect.x0)<40 : continue
        end=re.search(r"[.?!:”]\W{0,3}\d{0,3}$",a) is not None; low=re.match(r"[a-z]",b) is not None; cap=re.match(r"[A-Z■•]",b) is not None
        if (end and low) :
            n+=1; print(pa,pb,repr(a[-45:]),"=>",repr(b[:45]))
    if t: prev=t[-1]
print(n)
