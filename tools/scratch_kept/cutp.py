import sys,glob,re,os; sys.path.insert(0,"tools")
src=sys.argv[1]; show=len(sys.argv)>2; pat=sys.argv[3] if len(sys.argv)>3 else "ch"; sys.argv=["x"]; import tidy
n=0; tot=0
for f in sorted(glob.glob(src+"/"+pat+"*.md")):
    prev=None;via=0
    for c in tidy.chunks(open(f,encoding="utf8").read()):
        if c.startswith("<!-- float") or re.fullmatch(r"\[p\. \w+\]",c): continue
        if re.fullmatch(r"#+ \(Continued\)",c): via=1; continue
        x=re.sub(r"^\[p\. \w+\] ?","",c); tot+=1
        if not via and prev and not prev.startswith(("<!--","Check","|","![")) and re.match(r"[a-z]",x) and (prev.startswith("#") or not re.search(r"[.?!:;”]\W*(</sup>)?$",prev)):
            n+=1
            if show: print(os.path.basename(f)[:8],"…"+prev[-50:].replace("\n","/"),"=>",x[:60].replace("\n","/"))
        prev=c; via=0
print(n,"cut of",tot,"paragraphs")
