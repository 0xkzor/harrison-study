import sys
p=sys.argv[1]; s=open(p,encoding='utf8').read()
a='def grid_md(lines, cols, rows, x0, brcols=(), x1=None):'
s=s.replace(a,'def grid_md(lines, cols, rows, x0, brcols=(), x1=None, wrap_rows=False):',1)
old='''    nr, nc = len(rows) + 1, len(cols) + 1
    out, bold_rows, sub_rows = [], [], []
    sub_r = {sum(1 for y in rows if b > y) for b in sub_bases}
'''
new='''    nr, nc = len(rows) + 1, len(cols) + 1
    out, bold_rows, sub_rows = [], [], []
    sub_r = {sum(1 for y in rows if b > y) for b in sub_bases}
    if wrap_rows:
        # tables without row rules get one row per printed line: a line that is only the
        # wrapped rest of the line above (same column; the line above ended with a break
        # hyphen or had no room for this line's first word) goes back into that cell
        prev = None
        for r in range(nr):
            here = {c: sorted(v, key=lambda t: (round(t[0], 0), t[1])) for (r_, c), v in cells.items() if r_ == r}
            if not here:
                continue
            ok = prev is not None and r not in sub_r and prev not in sub_r
            if ok:
                for c, ps in here.items():
                    above = sorted(cells.get((prev, c), []), key=lambda t: (round(t[0], 0), t[1]))
                    if not above:
                        ok = False; break
                    base, x, ss = ps[0]
                    t = span_md(ss).lstrip()
                    _, _, lss = above[-1]
                    ltxt = span_md(lss).rstrip(" ")
                    cright = cols[c] if c < len(cols) else right_edge
                    room = cright - 3 - (max(s_["bbox"][2] for s_ in lss) + 0.25 * ss[0]["size"])
                    soft = ltxt.endswith(("\\u00ad", "-", "\\u2010", "\\u2011", "/"))
                    if t[:1] in ("•", "–", "—") or not (soft or _first_word_w(ss) >= room):
                        ok = False; break
            if ok:
                for c, ps in here.items():
                    cells[(prev, c)] = cells.get((prev, c), []) + ps
                    del cells[(r, c)]
            else:
                prev = r
'''
assert s.count(old)==1; s=s.replace(old,new)
o2='    grid = grid_md(lines, cols, rows, x0, x1=x1)'
assert s.count(o2)==1; s=s.replace(o2,'    grid = grid_md(lines, cols, rows, x0, x1=x1, wrap_rows=status.endswith("no-hrules"))')
open(p,'w',encoding='utf8',newline='').write(s)
