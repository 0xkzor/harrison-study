import pymupdf,json,re
R="C:/Users/ppriy/Downloads/harrison-study"; d=pymupdf.open(json.load(open(R+"/tools/config.json",encoding="utf-8"))["pdf"])
for p in (1251,1371,1509,1807,2773,3123):
    print(p,[t for t in re.findall(r"TABLE \d+-\d+[^\n]*",d[p-1].get_text())])
