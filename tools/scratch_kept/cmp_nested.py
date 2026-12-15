import json,os,shutil,sys
R=r"C:/Users/ppriy/Downloads/harrison-study/_build"
def last(f):
    d={}
    for l in open(f,encoding="utf-8"):
        x=json.loads(l); d[x["chapter"]]=x
    return d
old=last(R+"/chapters.before-nested/build_summary.jsonl"); new=last(R+"/chapters/build_summary.jsonl")
chs=open(R+"/wraprows_chapters.txt").read().split()
bad=[c for c in chs if old.get(c,{}).get("text_check")=="PASS" and new.get(c,{}).get("text_check")!="PASS"]
good=[c for c in chs if old.get(c,{}).get("text_check")!="PASS" and new.get(c,{}).get("text_check")=="PASS"]
uo=sum(old[c].get("tables_unverified",0) for c in chs if c in old); un=sum(new[c].get("tables_unverified",0) for c in chs if c in new)
print("PASS->FAIL",bad,"FAIL->PASS",good,"unverified",uo,"->",un)
tot=sum(1 for c,x in new.items() if x.get("text_check")=="PASS"); print("PASS total",tot,"of",len(new))
