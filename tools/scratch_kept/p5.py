import sys
p=sys.argv[1]; s=open(p,encoding='utf8').read()
old='''            if ok:
                for c, ps in here.items():
                    cells[(prev, c)] = cells.get((prev, c), []) + ps
                    del cells[(r, c)]
            else:
                prev = r
'''
new='''            if ok:
                for c, ps in here.items():
                    cells[(prev, c)] = cells.get((prev, c), []) + ps
                    del cells[(r, c)]
                continue
            # hanging layout: the only cell of this line is the wrapped rest of the LAST cell of the
            # line above, which sits in a column further right (the text wraps back to the left)
            if prev is not None and r not in sub_r and prev not in sub_r and len(here) == 1:
                (c, ps), = here.items()
                pc = [c_ for (r_, c_) in cells if r_ == prev]
                lastc = max(pc) if pc else -1
                if lastc > c:
                    above = sorted(cells[(prev, lastc)], key=lambda t: (round(t[0], 0), t[1]))
                    base, x, ss = ps[0]
                    t = span_md(ss).lstrip()
                    _, _, lss = above[-1]
                    ltxt = span_md(lss).rstrip(" ")
                    lx1 = max(s_["bbox"][2] for s_ in lss)
                    soft = ltxt.endswith(("\\u00ad", "-", "\\u2010", "\\u2011", "/"))
                    full = lx1 + 0.25 * ss[0]["size"] + _first_word_w(ss) > right_edge - 2
                    if not (t[:1] in ("•", "–", "—") or enum.match(t)) and (soft or full or ltxt.endswith(",")):
                        cells[(prev, lastc)] = cells[(prev, lastc)] + ps
                        del cells[(r, c)]
                        continue
            prev = r
'''
assert s.count(old)==1; s=s.replace(old,new)
open(p,'w',encoding='utf8',newline='').write(s)
