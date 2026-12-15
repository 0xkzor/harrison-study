# brkfix.py [--write] [labels]: repair line breaks and merged sub-rows from measured positions
import sys; sys.path.insert(0,"C:/Users/ppriy/AppData/Local/Temp")
from brk import *
import shutil
WR="--write" in sys.argv; only={a for a in sys.argv[1:] if not a.startswith("--")}
st=collections.Counter(); out=[]; log=[]
BR=re.compile(r"(?:\s|<br>)*<br>(?:\s|<br>)*")
def clean(t): 
    t=re.sub(r"^(?:\s|<br>)+|(?:\s|<br>)+$","",t); return t
for f in sorted(glob.glob(R+"/tables/*/*.md")):
    s=open(f,encoding="utf8").read(); m=re.search(r"TABLE (\S+?), printed.*?PDF p\. (\d+)",s); lab,p=m[1],int(m[2])
    if only and lab not in only: continue
    pg=d[p-1]
    if p not in cache: cache.clear(); cache[p]=segs(pg)
    S=cache[p]; tl=[q for q in S if re.match(r"\s*TABLE\s+"+re.escape(lab)+r"(?!\d)",q["t"])]
    if tl:
        b=bar(pg,tl[0]["x0"]+3,tl[0]["y"]-3)
        if b: S=[q for q in S if q["x0"]>=b.x0-3 and q["x0"]<=b.x1 and q["y"]>b.y1-1]
    L=s.split("\n"); used=set(); rows={}; bad=set(); hdr=None
    for li,l in enumerate(L):
        if re.match(r"^\|[-| ]+\|$",l) and "---" in l: hdr=li-1; continue
        if not l.startswith("|"): continue
        rows[li]=[]
        for ci,c in enumerate(l.strip()[1:-1].split("|")):
            if not c.strip(): rows[li].append((c,[])); continue
            pa=match(c,S,used)
            if pa is None: bad.add(li); rows[li].append((c,None)); continue
            used|={id(q) for q in pa}; rows[li].append((c,pa))
    if hdr is None: continue
    allp=[pa for v in rows.values() for _,pa in v if pa]
    if not allp: continue
    z=collections.Counter(round(q["z"],1) for pa in allp for q in pa).most_common(1)[0][0]; base=round(z*1.125,1)
    ncol=max(len(v) for v in rows.values())
    right={c:max([q["x1"] for v in rows.values() if c<len(v) and v[c][1] for q in v[c][1]],default=0) for c in range(ncol)}
    N=[]; ch=False
    for li,l in enumerate(L):
        if li not in rows: N.append(l); continue
        pl=re.sub(r"<su[pb]>.*?</su[pb]>|<br>|&emsp;|\([^)]*\)","",l); 
        if sum(c.isupper() for c in pl)>3*sum(c.islower() for c in pl) and len(re.findall("[A-Z]{4}",pl))>2 and li<hdr+4: N.append(l); continue   # printed header rows
        cells=rows[li]; items=[]; new=[]
        sy=[q["y"] for c,pa in cells[:1] if pa for k,q in enumerate(pa) if k==0 or q["y"]-pa[k-1]["y"]>base*1.12]
        ps={ci:[q["y"] for k,q in enumerate(pa) if k==0 or q["y"]-pa[k-1]["y"]>base*1.12] for ci,(c,pa) in enumerate(cells) if pa}
        rowpad=any(b["y"]-a["y"]>13.6 for c,pa in cells if pa for a,b in zip(pa,pa[1:])) or len({round(v[0]) for v in ps.values()})>1
        for ci,(c,pa) in enumerate(cells):
            if not pa: items.append([]); new.append(c); continue
            pos=joints(c,pa); parts=[]; a0=0; cur=dict(y=pa[0]["y"],x=pa[0]["x0"],t="",end=pa[0]["y"]); txt=""; n=""
            for k,((i,j),a,b) in enumerate(zip(pos,pa,pa[1:])):
                gap=b["y"]-a["y"]; br="<br>" in c[i:j]; w=len(b["t"].split()[0])/max(1,len(b["t"]))*(b["x1"]-b["x0"]); room=right[ci]-a["x1"]-w-2.5
                last=a["t"].rstrip()[-1:]
                para=gap>base+.4 and not (last in ",;" and b["t"].lstrip()[:1].islower())
                if li!=hdr and not para and not br and base+.4<gap<=base*1.12: print("small gap",lab,p,round(gap,2),round(room),repr(a["t"][-35:]),"|",repr(b["t"][:35]))
                if li==hdr: para=br and para   # header words stay as they are
                tail,head=c[a0:i],c[i:j]
                keep="".join(x for x in re.findall(r"</?(?:sup|sub)>|\*|\\",head)); sig=re.sub(r"</?(?:sup|sub)>|\*|\\|<br>|&emsp;|\s","",head)
                if para or (br and room>=0 and li!=hdr): sep="<br>"
                elif br and li!=hdr and any(abs(b["y"]-y)<1.6 for y in sy): sep="<br>"
                elif br: sep="" if re.search(r"[-/–—]$",c[:i]+sig) else " "
                else: sep=None
                if para and not br: st["break added"]+=1
                if br and sep!="<br>": st["break removed"]+=1
                if sep is None: n+=c[a0:j]; cur["t"]+=c[a0:j]
                else:
                    # markup in the joint: closing tags before the break, the rest after
                    mm=re.match(r"^((?:</(?:sup|sub)>|\*|[^\w\s<&•])*)",head); cl=mm[1]; rest=re.sub(r"<br>","",head[len(cl):]).strip(); rest=re.sub(r"•$","• ",rest)
                    if "*" in cl and (c[:i]).count("*")%2==0: cl,rest=cl.replace("*",""),"*"+rest
                    n+=tail+cl+sep+rest; cur["t"]+=tail+cl
                    if sep=="<br>": parts.append(cur); cur=dict(y=b["y"],x=b["x0"],t=rest)
                    else: cur["t"]+=sep+rest
                cur["end"]=b["y"]; a0=j
            n+=c[a0:]; cur["t"]+=c[a0:]; parts.append(cur); items.append(parts); new.append(n)
        nl="|"+"|".join(new)+"|"
        split=False
        if li!=hdr and li not in bad and len(cells)>1 and len(items[0])>1:
            ly=[i["y"] for i in items[0]]; oth=[x for x in items[1:] if x]
            ly0=[q["y"] for q in cells[0][1]]; co=lambda y: any(abs(y-v)<2.5 for v in ly0)
            pad=False
            for x in items:
                for a,b in zip(x,x[1:]):
                    if b["y"]-a["end"]>13.6: pad=True
            if any(x[0]["y"]>ly[0]+3 for x in oth): pad=True
            oy=[i["y"] for x in oth for i in x]
            lab_ok=all(any(abs(y-v)<2.5 for y in oy) or k==0 for k,v in enumerate(ly))
            # a start that is no label: allowed only as a normal next paragraph of the same cell
            free=0
            for x in oth:
                for k,i in enumerate(x):
                    if not co(i["y"]):
                        if k==0 or i["y"]-x[k-1]["end"]>13.6: free=99
                        else: free+=1
            same=len({len(x) for x in items if x})==1 and free==0
            if oth and ((lab_ok and free<99) or free==0) and (pad or (same and (len(ly)>2 or len(oth)>1))): split=True
            elif oth and (pad or same): st["not split"]+=1; log.append((lab,p,li,"pad" if pad else "same",lab_ok,free,l[:160]))
        anchor=None
        if li!=hdr and li not in bad and not split and len(cells)>2:
            mu=[ci for ci,x in enumerate(items) if len(x)>1]
            if mu and (len(items[0])<2):
                an=max(mu,key=lambda c:(len(items[c]),-c)); ay=[i["y"] for i in items[an]]
                fit=all(any(abs(i["y"]-v)<.6 for v in ay) for ci,x in enumerate(items) if ci!=an for i in x)
                pad=any(b["y"]-a["end"]>13.6 for x in items for a,b in zip(x,x[1:])) or any(x and x[0]["y"]>ay[0]+3 for x in items)
                same=sum(len(x)==len(ay) for x in items)>1
                if fit and pad and same: anchor=an
        if anchor is not None:
            st["rows split (inner)"]+=1; ay=[i["y"] for i in items[anchor]]; nr=[[""]*len(cells) for _ in ay]
            for ci,x in enumerate(items):
                for i in x:
                    k=max([k for k,v in enumerate(ay) if v<=i["y"]+1] or [0]); nr[k][ci]+=("<br>" if nr[k][ci] else "")+clean(i["t"])
            nl="\n".join("| "+" | ".join(r)+" |" for r in nr)
        if not split and anchor is None and li!=hdr:
            nl="|"+"|".join(re.sub(r"(?:\s|<br>)*<br>(?:\s|<br>)*$"," ",c) if key(c) else c for c in nl.strip()[1:-1].split("|"))+"|"
        if split:
            st["rows split"]+=1; x0=items[0][0]["x"]; nr=[[""]*len(cells) for _ in ly]
            for k,i in enumerate(items[0]): nr[k][0]=("" if i["x"]-x0<4 or "&emsp;" in i["t"] else "&emsp;")+clean(i["t"])
            for ci,x in enumerate(items[1:],1):
                for i in x:
                    k=max(k for k,v in enumerate(ly) if v<=i["y"]+2.5) if i["y"]+2.5>=ly[0] else 0
                    nr[k][ci]+=("<br>" if nr[k][ci] else "")+clean(i["t"])
            base_em="&emsp;" if cells[0][0].strip().startswith("&emsp;") else ""
            for k in range(1,len(nr)):
                if base_em and not nr[k][0].startswith("&emsp;"): nr[k][0]=base_em+nr[k][0]
            nl="\n".join("| "+" | ".join(r)+" |" for r in nr)
        if nl!=l: ch=True
        N.append(nl)
    if ch:
        nn="\n".join(N); W=lambda t: sorted(re.sub(r"<br>|&emsp;|<sup>|</sup>|<sub>|</sub>|\*|\||---|\s","",t))
        if W(nn)!=W(s): st["LETTERS"]+=1; print("letters",lab,p); continue
        for t in ("sup","sub"):
            if nn.count("<"+t+">")!=s.count("<"+t+">"): print("tags",lab)
        st["files"]+=1; out.append(dict(f=f,lab=lab,p=p,old=s,new=nn,pairs=[(a,b) for a,b in zip(L,N) if a!=b]))
json.dump(out,open(T+"/brkfix.json","w",encoding="utf8"),ensure_ascii=False); json.dump(log,open(T+"/brklog.json","w",encoding="utf8"),ensure_ascii=False)
print(dict(st),len({o["lab"] for o in out}),"tables")
if only:
    import difflib
    for o in out: print("\n".join(x for x in difflib.unified_diff(o["old"].split("\n"),o["new"].split("\n"),lineterm="",n=0) if not x.startswith(("---","+++","@@"))))

if WR:
    sys.path.insert(0,R+"/tools"); import visual
    p=R+"/tools/table_fixes.json"; shutil.copy(p,R+"/_backup/table_fixes.before-breaks.json"); D=json.load(open(p,encoding="utf8"))
    WHY="line breaks and sub-rows set from the measured line positions in the PDF (automatic)"; n=collections.Counter()
    for o in out:
        ex=[x for x in D if x["table"]==o["lab"] or x.get("to")==o["lab"]]; rest=[]
        for a,b in o["pairs"]:
            hit=False
            for x in ex:
                k="to_new" if x.get("to")==o["lab"] else "new"
                if ("\n"+x[k]+"\n").count("\n"+a+"\n")==1: x[k]=("\n"+x[k]+"\n").replace("\n"+a+"\n","\n"+b+"\n")[1:-1]; hit=True; n["inside an earlier fix"]+=1; break
                if a in x[k] or x[k] in a and len(x[k])>3: print("PARTLY in a fix",o["lab"],a[:80]); hit=None; break
            if hit is False: rest.append((a,b))
        if not rest: continue
        L=o["old"].split("\n"); bf="\n".join(open(g,encoding="utf8").read() for g in visual.table_files(o["lab"])[1])
        if not ex:
            m=dict(rest); i=min(L.index(a) for a,_ in rest); j=max(len(L)-1-L[::-1].index(a) for a,_ in rest)
            while True:
                old="\n".join(L[i:j+1])
                if bf.count(old)==1 and o["old"].count(old)==1: break
                if i>0 and L[i-1].startswith("|"): i-=1
                elif j+1<len(L) and L[j+1].startswith("|"): j+=1
                else: old=None; break
            if old is None or old not in bf: print("NOT UNIQUE / not in chapter",o["lab"],o["p"]); n["skipped"]+=1; continue
            new="\n".join(m.get(x,x) for x in L[i:j+1]); D.append(dict(table=o["lab"],old=old,new=new,why=WHY)); n["new fixes"]+=1
        else:
            for a,b in rest:
                if bf.count(a)!=1 or o["old"].count(a)!=1: print("row not unique",o["lab"],a[:80]); n["skipped"]+=1; continue
                D.append(dict(table=o["lab"],old=a,new=b,why=WHY)); n["new fixes"]+=1
    json.dump(D,open(p,"w",encoding="utf8",newline="\n"),ensure_ascii=False,indent=1); print(dict(n))
