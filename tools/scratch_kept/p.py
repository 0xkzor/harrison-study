import sys
p=sys.argv[1]; s=open(p,encoding='utf8').read()
old='''                number = o["number"]; nb = s0["bbox"]; title_keys.add(lkey(it.blocks[0], g))
'''
new='''                number = o["number"]; nb = s0["bbox"]; title_keys.add(lkey(it.blocks[0], g))
                # the title may share the number's line (same baseline): keep the rest of that line
                rest = [x for x in g["spans"][g["spans"].index(s0) + 1:] if 13 <= x["size"] <= 20]
                if "".join(x["text"] for x in rest).strip():
                    title_lines.append((rest[0]["bbox"][1], rest[0]["bbox"][0],
                                        " ".join("".join(x["text"] for x in rest).split())))
'''
assert s.count(old)==1; s=s.replace(old,new)
open(p,'w',encoding='utf8',newline='').write(s)
