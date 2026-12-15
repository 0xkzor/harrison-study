import sys,re
sys.path.insert(0,"C:/Users/ppriy/Downloads/harrison-study/tools")
import pymupdf, auto_table as A
from layout import analyse
o,_=analyse(325)
for it in o:
    if it.kind=="table":
        for sp in A.page_lines(325,pymupdf.Rect(-1e4,-1e4,1e4,1e4),it.blocks[1:])[:9]:
            print([(s["text"][:25],round(s["bbox"][0],1),s["size"]) for s in sp[:3]])
