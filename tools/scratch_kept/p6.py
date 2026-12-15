import sys
p=sys.argv[1]; s=open(p,encoding='utf8').read()
old='''                    full = lx1 + 0.25 * ss[0]["size"] + _first_word_w(ss) > right_edge - 2
                    if not (t[:1] in ("•", "–", "—") or enum.match(t)) and (soft or full or ltxt.endswith(",")):'''
new='''                    textr = max(colmax.values()) if colmax else right_edge
                    full = lx1 + 0.25 * ss[0]["size"] + _first_word_w(ss) > textr + 1
                    low = t[:1].islower() and lx1 > textr - 0.15 * (textr - x0) and not ltxt.endswith((".", ":", ";"))
                    if not (t[:1] in ("•", "–", "—") or enum.match(t)) and (soft or full or low or ltxt.endswith(",")):'''
assert s.count(old)==1; s=s.replace(old,new)
open(p,'w',encoding='utf8',newline='').write(s)
