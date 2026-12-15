"""Turn a table that is really an outline printed in side-by-side columns into ONE column, in reading
order (column 1 top to bottom, then column 2, ... within each bold section), and record the fix.
A cell piece that does not start with a list mark (I. A. 1. a. • –) is the wrapped rest of the item
above it in the same column and is joined to it. Letters and signs are unchanged (only order and
line breaks), so visual.py's letter check accepts it.
usage: python tools/listfix.py TABLE "note" [--dry] [--rows [--indent]]
--sub "A=>B": hand correction of the new text (repeatable; same letters).
--wrong: apply the reflow but keep the verdict WRONG (Check line + picture stay).
--two: a label | text table whose label was spread over columns (text = last column).
--rows: a ONE-column outline whose pieces were spread over columns (each row = one line)."""
import re, sys, glob, os, subprocess
sys.stdout.reconfigure(encoding="utf-8")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
lab, note = sys.argv[1], sys.argv[2]
dry = "--dry" in sys.argv
ch = lab.split("-")[0]
f = glob.glob(os.path.join(ROOT, "tables", "*", f"ch{int(ch):03d}_table{lab}.md"))[0]
txt = open(f, encoding="utf-8").read()
lines = txt.split("\n")
i0 = next(i for i, l in enumerate(lines) if l.startswith("|"))
i1 = i0
while i1 < len(lines) and lines[i1].startswith("|"):
    i1 += 1
block = lines[i0:i1]
mark = re.compile(r"^(\*\*)?(\(?([0-9]+|[A-Za-z]|[ivxIVX]+)[.)]\s|•|–|—|Note:|Source:|Abbreviations?:|[0-9]+(\.[0-9])? = )")
SEP = re.compile(r"^\|[-| :]+\|$")
rows = [[c.strip() for c in l.strip()[1:-1].split(" | ")] for l in block if not SEP.match(l)]
items = []          # final list of cells
cols = {}           # column -> list of items in the current section
foot = []           # --rows: footnote lines found inside the grid (put back under it)

def flush():
    for c in sorted(cols):
        items.extend(cols[c])
    cols.clear()

def glue(a, b):
    if b.startswith(("<sup>", "<sub>")) or a.endswith(("-", "/")):
        return a + b
    return a + " " + b

if "--rows" in sys.argv:
    # one-column outline whose pieces were spread over columns: each row is one line
    for r in rows:
        nonempty = [c for c in r if c]
        if not nonempty:
            continue
        line = nonempty[0]
        for c in nonempty[1:]:
            line = glue(line, c)
        if foot or (r[0].startswith("<sup>") and items):
            foot.append(line); continue     # table footnotes that were taken into the grid
        label = len(nonempty) > 1 and nonempty[0].endswith(":") and len(nonempty[0]) < 40
        if items and not label and not mark.match(line) and not line.startswith("**") and not items[-1].startswith("**"):
            items[-1] = glue(items[-1], line)
        else:
            depth = next(i for i, c in enumerate(r) if c) if "--indent" in sys.argv else 0
            items.append("&emsp;" * depth + line)   # --indent: the column a line starts in = its level
    rows = []

two = []            # --two: (label, text) pairs
if "--two" in sys.argv:
    # printed as label | text: the text is the cell in the LAST column; everything left of it is the label
    nc = max(len(r) for r in rows)
    for r in rows:
        nonempty = [(k, c) for k, c in enumerate(r) if c]
        if not nonempty:
            continue
        txt = nonempty[-1][1] if nonempty[-1][0] == nc - 1 else ""
        lab_cells = [c for k, c in nonempty if not (txt and k == nc - 1)]
        label = ""
        for c in lab_cells:
            label = glue(label, c) if label else c
        if label and not txt and two and not mark.match(label) and not label.startswith("**") and two[-1][1]:
            two[-1][1] = glue(two[-1][1], label)       # wrapped rest of the text cell above
        elif not label and two:
            two[-1][1] = glue(two[-1][1], txt) if two[-1][1] else txt
        else:
            two.append([label, txt])
    rows = []

for r in rows:
    nonempty = [(k, c) for k, c in enumerate(r) if c]
    if not nonempty:
        continue
    joined = " ".join(c for _, c in nonempty)
    if len(nonempty) == 1 and nonempty[0][1].startswith("**") or joined.startswith("Abbreviations:"):
        flush(); items.append(joined); continue
    for k, c in nonempty:
        lst = cols.setdefault(k, [])
        if lst and not mark.match(c):
            lst[-1] = lst[-1] + " " + c
        else:
            lst.append(c)
flush()
new = "\n".join(["|  |", "|---|"] + [f"| {x} |" for x in items])
if two:
    new = "\n".join(["|  |  |", "|---|---|"] + [f"| {x} | {y} |" for x, y in two])
if foot:
    ft = foot[0]
    for x in foot[1:]:
        ft = ft + ("\n" if re.match(r"(Abbreviations?|Source|Note):", x) else " ") + x   # own line, as printed
    new += "\n\n" + ft
old = "\n".join(block)
for k, arg in enumerate(sys.argv):
    if arg == "--sub":          # --sub "A=>B": a small hand correction inside the new text (letters unchanged)
        A, B = sys.argv[k + 1].split("=>")
        assert new.count(A) == 1, ("--sub text not found exactly once", A)
        new = new.replace(A, B)
print(new)
if not dry:
    subprocess.run([sys.executable, "-I", "-X", "utf8", os.path.join(ROOT, "tools", "addfix.py"), lab, ("WRONG" if "--wrong" in sys.argv else "FIXED"), note, old, new], check=True)
