"""Build a Markdown table from the exact text spans inside a table area.

python tools/table_grid.py PDFPAGE x0 y0 x1 y1 --cols X1,X2,... --rows Y1,Y2,...
  cols = x positions where a new column starts (after the first)
  rows = y positions where a new row starts (after the first)
Prints Markdown rows: every span is placed in the cell that contains the
start of its text. No text is typed by hand: all of it comes from the PDF.
The result is then compared with the page image (visual check) and with
the raw text (token check in verify.py).
"""
import sys, os, json, re
import pymupdf
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from assemble import span_md, join

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main():
    sys.stdout.reconfigure(encoding="utf-8"); sys.stderr.reconfigure(encoding="utf-8")
    p = int(sys.argv[1]); x0, y0, x1, y1 = map(float, sys.argv[2:6])
    args = sys.argv[6:]
    cols = [float(v) for v in args[args.index("--cols") + 1].split(",")] if "--cols" in args else []
    rows = [float(v) for v in args[args.index("--rows") + 1].split(",")] if "--rows" in args else []
    # --br C,...: in these columns a line that starts at the cell's left edge
    # (a new bullet or sub-heading) begins a new line (<br>); an indented line
    # is a wrapped continuation and is joined with a space.
    brcols = [int(v) for v in args[args.index("--br") + 1].split(",")] if "--br" in args else []
    d = json.load(open(os.path.join(ROOT, "raw/pymupdf", f"p{p:04d}.json"), encoding="utf-8"))
    lines = []
    for b in d["blocks"]:
        if b.get("type") != 0:
            continue
        for l in b["lines"]:
            sp = [s for s in l["spans"] if s["text"] != ""]
            if not sp:
                continue
            bx = l["bbox"]
            if bx[0] >= x0 - 1 and bx[2] <= x1 + 1 and bx[1] >= y0 - 1 and bx[3] <= y1 + 1:
                lines.append(sp)
    # split each line's spans into cells by x, then group by cell
    cells = {}
    for sp in lines:
        base = max(sp, key=lambda s: s["size"])["origin"][1]
        r = sum(1 for y in rows if base > y)
        groups = {}
        for s in sp:
            c = sum(1 for x in cols if s["bbox"][0] >= x - 0.5)
            groups.setdefault(c, []).append(s)
        for c, ss in groups.items():
            cells.setdefault((r, c), []).append((base, ss[0]["bbox"][0], ss))
    nr = len(rows) + 1; nc = len(cols) + 1
    joins = []
    out = []
    for r in range(nr):
        row = []
        for c in range(nc):
            pieces = sorted(cells.get((r, c), []), key=lambda t: (round(t[0], 0), t[1]))
            # pieces on the same baseline belong to one visual line
            txt = None; last = None
            for base, x, ss in pieces:
                t = span_md(ss)
                if txt is None:
                    txt = t
                elif last is not None and abs(base - last) < 1.5:
                    txt = txt + t
                elif c in brcols and x < (cols[c - 1] if c else x0) + 4.5:
                    txt = txt.rstrip() + "<br>" + t.lstrip()
                else:
                    txt = join(txt, t, joins, f"r{r}c{c}")
                last = base
            cell = (txt or "").strip().replace("|", "\\|")
            cell = re.sub(r"\s+", " ", cell)
            row.append(cell)
        out.append("| " + " | ".join(row) + " |")
    print("\n".join(out))
    if joins:
        print("\n<!-- joins: " + " ;; ".join(joins) + " -->", file=sys.stderr)


if __name__ == "__main__":
    main()
