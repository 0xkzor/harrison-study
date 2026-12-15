"""Write tables/ch102_table102-N.md from the PDF spans (via table_grid.py).

Regions, columns and rows were set by looking at the page images.
All text comes from the PDF; the only hand-made change is listed in FIXES
and was checked against the page image.
"""
import subprocess, sys, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TG = [sys.executable, os.path.join(ROOT, "tools", "table_grid.py")]


def grid(*a):
    r = subprocess.run(TG + [str(x) for x in a], capture_output=True, text=True, encoding="utf-8", cwd=ROOT)
    if r.returncode:
        raise SystemExit(r.stderr)
    return [l for l in r.stdout.strip().split("\n") if l.strip()]


def one(*a):
    """Single-cell region -> its text."""
    rows = grid(*a)
    return " ".join(l.strip().strip("|").strip() for l in rows)


def hdr(row):
    n = row.count("|") - 1
    return row + "\n|" + "---|" * n


def write(name, caption, parts, notes, page):
    md = f"<!-- Harrison's 22e, PDF p. {page}. Cells built from PDF text spans (tools/make_tables_ch102.py), checked cell by cell against renders/p{page:04d}.png. -->\n\n"
    md += f"**{caption}**\n\n" + "\n\n".join(parts)
    if notes:
        md += "\n\n" + "\n\n".join(notes)
    open(os.path.join(ROOT, "tables", name), "w", encoding="utf-8", newline="\n").write(md + "\n")
    print("wrote", name)


FIXES = []

# TABLE 102-1 (PDF p. 808) - no column headings are printed
cap = one(808, 54, 622, 300, 647.5)
rows = grid(808, 54, 647, 300, 746, "--cols", 145, "--rows", "659,671,684,696,708,720,732")
t = "|  |  |\n|---|---|\n" + "\n".join(rows)
write("ch102_table102-1.md", cap, [t], [], 808)

# TABLE 102-2 (PDF p. 809)
cap = one(809, 36, 24, 300, 51)
rows = grid(809, 36, 50, 300, 656, "--cols", 90, "--rows", "63,98,132,222", "--br", 1)
t = hdr(rows[0]) + "\n" + "\n".join(rows[1:])
notes = grid(809, 36, 656, 300, 700, "--rows", 680)
write("ch102_table102-2.md", cap, [t], [n.strip().strip("|").strip() for n in notes], 809)

# TABLE 102-3 (PDF p. 810)
cap = one(810, 54, 25, 575, 41)
rows = grid(810, 54, 40, 575, 189, "--cols", "158,255,374,474", "--rows", "54,66,78,90,102,114,127,139,151,163,175")
t = hdr(rows[0]) + "\n" + "\n".join(rows[1:])
notes = grid(810, 54, 190, 575, 232, "--rows", "207,219")
write("ch102_table102-3.md", cap, [t], [n.strip().strip("|").strip() for n in notes], 810)

# TABLE 102-4 (PDF p. 810) - two printed sub-tables
cap = one(810, 54, 384, 312, 399)
oral_h = one(810, 54, 399, 312, 411)
oral = grid(810, 54, 412, 312, 572, "--cols", "146,211", "--rows", "434,458,470,482,494,529,541")
iv_h = one(810, 54, 572, 312, 586)
iv = grid(810, 54, 586, 312, 702, "--cols", "146,211", "--rows", "608,620,632,653,665,689")
# FIX: the polysaccharide iron content cell has three separately printed values
# on three lines ("50–200", "15/mL", "125/mL"); keep them as three lines.
bad = "| 50–200 15/mL 125/mL |"
oral = [r.replace(bad, "| 50–200<br>15/mL<br>125/mL |") if bad in r else r for r in oral]
FIXES.append("TABLE 102-4: polysaccharide iron cell kept as 3 printed lines (50–200 / 15/mL / 125/mL)")
assert any("50–200<br>15/mL<br>125/mL" in r for r in oral)
p1 = f"**{oral_h}**\n\n" + hdr(oral[0]) + "\n" + "\n".join(oral[1:])
p2 = f"**{iv_h}**\n\n" + hdr(iv[0]) + "\n" + "\n".join(iv[1:])
notes = grid(810, 54, 703, 312, 752, "--rows", 731)
write("ch102_table102-4.md", cap, [p1, p2], [n.strip().strip("|").strip() for n in notes], 810)
print("FIXES:", FIXES)
