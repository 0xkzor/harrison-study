# light rebuild of the book text only: images are not rendered. reb.py OUT CH...
import sys,os,json,time; sys.path.insert(0,"tools"); out=sys.argv[1]; chs=sys.argv[2:]; sys.argv=["x"]
import convert_all; convert_all.low_priority()
import build_chapter as B
B.render=lambda *a,**k: None
if chs==["all"]: chs=[o["number"] for o in B.CHMAP]
done=set()
S=os.path.join(out,"sum.jsonl"); os.makedirs(out,exist_ok=True)
if os.path.exists(S): done={json.loads(l)["chapter"] for l in open(S,encoding="utf8") if '"ERROR"' not in l}
t0=time.time()
for c in chs:
    if c in done: continue
    r=convert_all._one((c,out)); open(S,"a",encoding="utf8").write(json.dumps(r,ensure_ascii=False)+"\n")
    print(c,r["text_check"],r.get("order_diffs"),r.get("only_pdf"),r.get("only_book"),r.get("secs"),r.get("error",""),flush=True)
print("total",round(time.time()-t0))
