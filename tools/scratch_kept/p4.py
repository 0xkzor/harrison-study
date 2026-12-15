import sys
p=sys.argv[1]; s=open(p,encoding='utf8').read()
old='''                    if t[:1] in ("•", "–", "—") or enum.match(t) or not (soft or _first_word_w(ss) >= room):'''
new='''                    cleft = cols[c - 1] if c else x0
                    lx1 = max(s_["bbox"][2] for s_ in lss)
                    long_ = lx1 >= cleft + 0.75 * (colmax.get(c, right_edge) - cleft)
                    wrap = soft or _first_word_w(ss) >= room or ltxt.endswith(",") \\
                        or (t[:1].islower() and long_ and not ltxt.endswith((".", ":", ";")))
                    if t[:1] in ("•", "–", "—") or enum.match(t) or not wrap:'''
assert s.count(old)==1; s=s.replace(old,new)
open(p,'w',encoding='utf8',newline='').write(s)
