import glob,re
R="C:/Users/ppriy/Downloads/harrison-study"; n=0
OK=re.compile(r"^(or|and|plus|vs|pH|p\d|t\(|del|inv|cyt|mAb|mg|rs|c-|e\.g|i\.|ii|iii|iv|v\.|x|a\.|b\.|c\.|d\.|α|β|γ|m[A-Z]|s[A-Z]|h[A-Z]|b[A-Z]|e[A-Z]|i[A-Z]|r[A-Z]|n[A-Z]|d[A-Z]|g[A-Z]|[a-z]{1,3}[A-Z0-9(]|[a-z]\))")
for f in sorted(glob.glob(R+"/tables/*/*.md")):
    s=open(f,encoding="utf8").read(); m=re.search(r"TABLE (\S+?), printed p. (\d+)",s)
    if not m: continue
    G=[[c.strip() for c in l.strip().strip("|").split(" | ")] if 0 else [c.strip() for c in l.split("|")[1:-1]] for l in s.split("\n") if l.startswith("|") and not re.match(r"^\|[-|: ]+\|$",l)]
    for i in range(1,len(G)):
        for c in range(min(len(G[i]),len(G[i-1]))):
            a=re.sub(r"<[^>]+>|&emsp;|\*","",G[i-1][c]).strip(); b=re.sub(r"<[^>]+>|&emsp;|\*","",G[i][c]).strip()
            if not a or not b: continue
            open_=a.count("(")>a.count(")") and b.count(")")>b.count("(")
            if (re.match(r"[a-z]",b) and not OK.match(b) and not re.search(r"[.:;?!]$",a) and len(a)>12 and re.match(r"[A-Z(]",a)) or open_ or re.search(r"\b(of|the|and|or|with|to|in|for|by|from|a|an|is|are|as|on|at|than|that|which)$|[,–-]$",a):
                print(m[1],"p"+m[2],"r%d c%d"%(i,c),"…"+a[-60:],"‖",b[:60]); n+=1
print(n)
