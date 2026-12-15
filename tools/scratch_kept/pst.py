p='tools/stages.py'; s=open(p,encoding='utf8').read()
old='''    L += ["\\n## 5. Visual checks (by hand)\\n", "Not done yet: tables cell by cell, every flagged page, 50 random pages. See progress.md.\\n",'''
new='''    import csv
    vf = os.path.join(ROOT, "_build", "table_visual.csv")
    vv = {}
    if os.path.exists(vf):
        for r in csv.DictReader(open(vf, encoding="utf-8")):
            vv[r["table"]] = r["verdict"]
    cnt = {k: sum(1 for x in vv.values() if x == k) for k in ("OK", "FIXED", "WRONG")}
    L += ["\\n## 5. Visual checks (by hand)\\n",
          f"Tables compared with their picture so far: {len(vv)} (OK {cnt['OK']}, fixed {cnt['FIXED']}, still wrong {cnt['WRONG']}). "
          "Every fix is listed in `tools/table_fixes.json` and keeps every letter and sign (except formulas written out from the picture, marked `equation`). "
          "Verdicts: `_build/table_visual.csv`. Still wrong: " + (", ".join(k for k, x in vv.items() if x == "WRONG") or "none") + ". "
          "Tables not yet looked at keep their 'Check (added)' line under the picture link.\\n",
          "Not done yet: the rest of the failed tables, every flagged page, 50 random pages. See progress.md.\\n",'''
assert s.count(old)==1; s=s.replace(old,new)
old2='''def pushprep():'''
new2='''def visual():
    import subprocess
    r = subprocess.run([sys.executable, "-I", "-X", "utf8", os.path.join(ROOT, "tools", "visual.py")], cwd=ROOT,
                       capture_output=True, text=True, encoding="utf-8")
    last = (r.stdout.strip().split("\\n") or [""])[-1]
    log(f"visual: {last}" + ("" if r.returncode == 0 else f" (exit {r.returncode}: {r.stderr.strip()[-300:]})"))
    print(r.stdout[-3000:])


def pushprep():'''
assert s.count(old2)==1; s=s.replace(old2,new2)
s=s.replace('"report": report, "pushprep": pushprep}','"report": report, "visual": visual, "pushprep": pushprep}')
open(p,'w',encoding='utf8',newline='\n').write(s)
