import sys, pymupdf
sys.stdout.reconfigure(encoding="utf-8")
import json; d=pymupdf.open(json.load(open("tools/config.json",encoding="utf-8"))["pdf"]); i=int(sys.argv[1])-1; pg=d[i]
print("label",pg.get_label(),"size",pg.rect)
for b in pg.get_text("blocks"):
    print(round(b[0]),round(b[1]),round(b[2]),round(b[3]),"|",b[4][:110].replace("\n"," / "))
