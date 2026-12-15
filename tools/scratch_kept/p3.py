import sys
p=sys.argv[1]; s=open(p,encoding='utf8').read()
old='''        prev = None
        for r in range(nr):'''
new='''        colmax = {}
        for (r_, c), v in cells.items():
            for _, _, ss in v:
                colmax[c] = max(colmax.get(c, 0), max(s_["bbox"][2] for s_ in ss))
        enum = re.compile(r"^(\\(?([0-9]+|[a-zA-Z]|[ivxIVX]+)[.)])(\\s|$)")
        prev = None
        for r in range(nr):'''
assert s.count(old)==1; s=s.replace(old,new)
old2='''                    cright = cols[c] if c < len(cols) else right_edge
                    room = cright - 3 - (max(s_["bbox"][2] for s_ in lss) + 0.25 * ss[0]["size"])'''
new2='''                    cright = colmax.get(c, right_edge)
                    room = cright + 1 - (max(s_["bbox"][2] for s_ in lss) + 0.25 * ss[0]["size"])'''
assert s.count(old2)==1; s=s.replace(old2,new2)
old3='''                    if t[:1] in ("•", "–", "—") or not'''
new3='''                    if t[:1] in ("•", "–", "—") or enum.match(t) or not'''
assert s.count(old3)==1; s=s.replace(old3,new3)
open(p,'w',encoding='utf8',newline='').write(s)
