"""python tools/addfix.py TABLE VERDICT "note" [old new]  -> records the visual verdict (+ a fix) and applies the visual stage."""
import json, sys, os, datetime, csv
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
lab, verdict, note = sys.argv[1], sys.argv[2], sys.argv[3]
if len(sys.argv) > 4:
    p = os.path.join(ROOT, "tools", "table_fixes.json")
    fx = json.load(open(p, encoding="utf-8")) if os.path.exists(p) else []
    fx.append({"table": lab, "old": sys.argv[4], "new": sys.argv[5], "why": note})
    json.dump(fx, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
with open(os.path.join(ROOT, "_build", "table_visual.csv"), "a", encoding="utf-8", newline="") as f:
    csv.writer(f).writerow([lab.split("-")[0], lab, verdict, note, datetime.date.today().isoformat()])
