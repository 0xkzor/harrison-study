"""Triage of tables that failed the automatic grid check: score signs of a wrong row/column split.
Writes _build/table_triage.csv (chapter, table, score, reasons, table file, picture), worst first."""
import re, glob, os, csv, sys
sys.stdout.reconfigure(encoding="utf-8")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rows = [[c.strip() for c in l.split("|")[1:-1]] for l in open(os.path.join(ROOT, "_build", "tables_failed.md"), encoding="utf-8")
        if l.startswith("| ") and not l.startswith("| Chapter")]
out = []
for ch, lab, pg, st, miss, extra, pic in rows:
    fs = glob.glob(os.path.join(ROOT, "tables", "*", f"ch{ch}_table{lab}.md")) or glob.glob(os.path.join(ROOT, "tables", "*", f"ch{int(ch):03d}_table{lab}.md"))
    if not fs:
        out.append((ch, lab, 99, "table file not found", "", pic)); continue
    md = open(fs[0], encoding="utf-8").read()
    cells, ncols = [], set()
    for l in md.split("\n"):
        if l.startswith("|") and not re.match(r"^\|[-| ]+\|$", l):
            cs = [c.strip() for c in l.strip().strip("|").split("|")]
            ncols.add(len(cs)); cells.append(cs)
    score, why = 0, []
    if int(miss or 0) or int(extra or 0):
        score += 50; why.append(f"words {miss} missing {extra} extra")
    lower = sum(1 for r in cells for c in r[1:] if re.match(r"^[a-z]", c) and not re.match(r"^(e\.g|i\.e|vs|or|and|mg|g|mL|kg|pH|mm|cm|in|per|q\d|h|d|wk|mo|yr|x|n|p|bid|tid|qid|qd|po|iv|im|sc)\b", c))
    if lower: score += 3 * lower; why.append(f"{lower} cells start lowercase")
    hy = sum(1 for r in cells for c in r if re.search(r"[A-Za-z]-$", c) or re.search(r"[a-z]-\s*\d+\.\s", c))
    if hy: score += 5 * hy; why.append(f"{hy} cells end in a hyphen / hyphen before a number")
    longc = sum(1 for r in cells for c in r if len(c) > 600 and len(r) > 1)
    if longc: score += 4 * longc; why.append(f"{longc} very long cells in a multi-column row")
    if len(ncols) > 1: score += 2; why.append("rows with different cell counts")
    empty = sum(1 for r in cells for c in r if not c) ; tot = sum(len(r) for r in cells) or 1
    if empty / tot > 0.35: score += 6; why.append(f"{empty}/{tot} empty cells")
    out.append((ch, lab, score, "; ".join(why), os.path.relpath(fs[0], ROOT).replace(os.sep, "/"), pic))
out.sort(key=lambda r: -r[2])
with open(os.path.join(ROOT, "_build", "table_triage.csv"), "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f); w.writerow(["chapter", "table", "score", "reasons", "file", "picture"]); w.writerows(out)
import collections
print(collections.Counter("0" if r[2] == 0 else "1-9" if r[2] < 10 else "10+" for r in out))
for r in out[:25]: print(r[:4])
