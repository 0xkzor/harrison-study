import re,sys
p="tools/auto_table.py"; s=open(p,encoding="utf-8").read()
old="""                    if not (t[:1] in ("•", "–", "—") or enum.match(t)) and (soft or full or low or ltxt.endswith(",")):
                        cells[(prev, lastc)] = cells[(prev, lastc)] + ps
                        del cells[(r, c)]
                        continue
"""
new=old+"""                elif 0 <= lastc < c:
                    # nested list: the wrapped rest of the line above was put one column further
                    # right (deeper indent); join it when the line above is clearly unfinished
                    above = sorted(cells[(prev, lastc)], key=lambda t: (round(t[0], 0), t[1]))
                    base, x, ss = ps[0]
                    t = span_md(ss).lstrip()
                    _, _, lss = above[-1]
                    ltxt = span_md(lss).rstrip(" ")
                    allabove = " ".join(span_md(q[2]) for q in above)
                    unclosed = allabove.count("(") > allabove.count(")") or allabove.count("[") > allabove.count("]")
                    if not (t[:1] in ("•", "–", "—") or enum.match(t)) and len(ss) and \\
                            (unclosed or ltxt.endswith((",", "-", "\\u00ad", "/"))) and \\
                            (t[:1].islower() or ltxt.endswith(",") or unclosed):
                        cells[(prev, lastc)] = cells[(prev, lastc)] + ps
                        del cells[(r, c)]
                        continue
"""
assert s.count(old)==1; s=s.replace(old,new)
old2="""        if any(row):
            out.append(row)"""
new2="""        if wrap_rows:
            # a footnote letter or a sub/superscript cut off into the next column goes back
            # onto the text on its left (same row)
            for c in range(1, nc):
                pieces = cells.get((r, c), [])
                if not pieces or not row[c]:
                    continue
                lc = max((k for k in range(c) if row[k]), default=None)
                if lc is None:
                    continue
                small = all(s_["size"] < cell_size * 0.8 for _, _, ss in pieces for s_ in ss if s_["text"].strip())
                if small and len(re.sub(r"<[^>]+>", "", row[c]).strip()) <= 3 and not row[c].startswith("<"):
                    row[lc] = row[lc] + "<sup>" + row[c].strip() + "</sup>"; row[c] = ""
                elif row[c].startswith(("<sub>", "<sup>")) and lc == c - 1:
                    row[lc] = row[lc] + row[c]; row[c] = ""
        if any(row):
            out.append(row)"""
assert s.count(old2)==1; s=s.replace(old2,new2)
open(p,"w",encoding="utf-8",newline="").write(s)
print("ok")
