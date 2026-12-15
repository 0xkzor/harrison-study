"""Automatic table builder for the whole book (no hand-set positions).

python tools/auto_table.py PDFPAGE            -> prints every table on the page
Used by build_chapter.py. Harrison's tables are ruled: thin vertical lines
separate the columns and thin horizontal lines separate the rows; the header
row is a filled band. The grid is taken from those printed rules, and every
text span inside the table goes into the cell that contains the start of its
text (same placement rule as table_grid.py, which made the pilot tables).
Nothing is typed by hand: all text comes from the PDF spans.

Every table gets a status:
  ruled      - columns AND rows came from printed rules
  no-vrules  - no vertical rules found: columns from text positions (CHECK)
  no-hrules  - no horizontal rules: one line = one row (CHECK)
and a token check: the words in the Markdown must be exactly the words of the
table area in the PDF (same multiset). Any difference is reported.
"""
import sys, os, json, re
from collections import Counter
import pymupdf
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from assemble import span_md, join
from layout import analyse, ROOT, load_page

_doc = None


def doc():
    global _doc
    if _doc is None:
        cfg = json.load(open(os.path.join(ROOT, "tools", "config.json"), encoding="utf-8"))
        _doc = pymupdf.open(cfg["pdf"])
    return _doc


def merge(vals, tol):
    out = []
    for v in sorted(vals):
        if not out or v - out[-1] > tol:
            out.append(v)
    return out


def page_lines(pno, rect, blocks=None):
    """Lines inside rect; only from the given blocks (the table's own) if given."""
    d = {"blocks": blocks} if blocks is not None else load_page(pno)
    lines = []
    for b in d["blocks"]:
        if b.get("type") != 0:
            continue
        for l in b["lines"]:
            sp = [s for s in l["spans"] if s["text"] != ""]
            if not sp:
                continue
            bx = pymupdf.Rect(l["bbox"])
            if bx.x0 >= rect.x0 - 1 and bx.x1 <= rect.x1 + 1 and bx.y0 >= rect.y0 - 1 and bx.y1 <= rect.y1 + 1:
                lines.append(sp)
    return lines


def _bold(ss):
    sp = [x for x in ss if x["text"].strip()]
    return bool(sp) and all("Bold" in x["font"] or "Bd" in x["font"] for x in sp)


def _first_word_w(ss):
    """Approximate printed width of the first word of a piece (from its first span)."""
    s0 = next((x for x in ss if x["text"].strip()), ss[0])
    t = s0["text"].lstrip()
    fw = re.match(r"\S+", t)
    if not fw or not t:
        return 0.0
    return (s0["bbox"][2] - s0["bbox"][0]) * len(fw.group(0)) / max(len(s0["text"]), 1)


def grid_md(lines, cols, rows, x0, brcols=(), x1=None):
    """Cells from lines. A new line inside a cell is joined to the one before
    only if it is a wrap: the previous line had no room left for the next
    line's first word (the typesetting rule). Otherwise it is kept as a new
    line (<br>). A bold line on its own, larger than the cell text, is a
    subheading: it gets its own row (in bold). If the top row is not bold
    (no header in the printed table) an empty header row is put first."""
    sizes = Counter(round(max(s["size"] for s in sp), 1) for sp in lines)
    cell_size = sizes.most_common(1)[0][0] if sizes else 8.0
    rows = list(rows)
    sub_bases = []
    for sp in lines:
        base = max(sp, key=lambda s: s["size"])["origin"][1]
        cs = {sum(1 for x in cols if s["bbox"][0] >= x - 0.5) for s in sp if s["text"].strip()}
        if _bold(sp) and len(cs) == 1 and max(s["size"] for s in sp) >= cell_size + 0.3:
            sub_bases.append(base)
            rows += [base - max(s["size"] for s in sp) * 0.95, base + 1.5]
    rows = sorted(rows)
    right_edge = x1 if x1 is not None else (max(s["bbox"][2] for sp in lines for s in sp) if lines else x0)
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
    nr, nc = len(rows) + 1, len(cols) + 1
    out, bold_rows = [], []
    for r in range(nr):
        row, bolds = [], []
        for c in range(nc):
            pieces = sorted(cells.get((r, c), []), key=lambda t: (round(t[0], 0), t[1]))
            txt, last, last_x1 = None, None, None
            cleft = cols[c - 1] if c else x0
            cright = cols[c] if c < len(cols) else right_edge
            allbold = bool(pieces) and all(_bold(ss) for _, _, ss in pieces)
            for base, x, ss in pieces:
                t = span_md(ss)
                if txt is None:
                    txt = t
                elif last is not None and abs(base - last) < 1.5:
                    txt = txt + t
                else:
                    room = cright - 3 - (last_x1 + 0.25 * ss[0]["size"])
                    soft = txt.rstrip(" ").endswith(("\u00ad", "-", "\u2010", "\u2011", "/"))
                    if x < cleft + 4.5 and t.lstrip()[:1] in ("•", "–", "—"):
                        txt = txt.rstrip() + "<br>" + t.lstrip()      # a new bullet line
                    elif not soft and _first_word_w(ss) < room:
                        txt = txt.rstrip() + "<br>" + t.lstrip()      # line ended early: a real new line
                    else:
                        txt = join(txt, t, [], "")
                last = base
                last_x1 = max(s["bbox"][2] for s in ss)
            cell = re.sub(r"[ \t\n]+", " ", (txt or "").strip().replace("|", "\\|"))
            if cell and r in {sum(1 for y in rows if b > y) for b in sub_bases}:
                cell = f"**{cell}**"
            row.append(cell)
            bolds.append(allbold or not cell)
        if any(row):
            out.append(row)
            bold_rows.append(all(bolds))
    if out and not bold_rows[0]:
        out.insert(0, [""] * nc)
    return out


def words(s):
    s = re.sub(r"</?(?:sup|sub|br)>", " ", s).replace("\\|", "\u0000").replace("|", " ").replace("\u0000", "|").replace("­", "")
    # a hard hyphen/dash/slash at a line end is kept and the pieces joined without a space
    # ("nutrient-" + "dense" -> "nutrient-dense"); compare with the pieces split after those signs
    s = re.sub(r"([-\u2010\u2011\u2013\u2014/])(?=\S)", r"\1 ", s)
    return Counter(w for w in re.split(r"\s+", s) if w)


def build(pno, item):
    """Markdown + report for one table item from layout.analyse."""
    page = doc()[pno - 1]
    reg = pymupdf.Rect(item.rect)
    cap = item.blocks[0]
    capr = pymupdf.Rect(cap["bbox"])
    dr = []
    for d in page.get_drawings():
        r = d["rect"]
        if r.x0 >= reg.x0 - 6 and r.x1 <= reg.x1 + 6 and r.y0 >= capr.y0 - 4 and r.y1 <= reg.y1 + 6:
            dr.append((r, d))
    vx = merge([r.x0 for r, d in dr if r.width < 0.6 and r.height > 5], 2.0)
    hy = merge([r.y0 for r, d in dr if r.height < 0.6 and r.width > 20], 1.5)
    fills = [r for r, d in dr if d.get("fill") and r.height > 3 and r.width > 50]
    # caption text
    cap_txt = None
    for l in cap["lines"]:
        sp = [s for s in l["spans"] if s["text"] != ""]
        if sp:
            t = span_md(sp)
            cap_txt = t if cap_txt is None else join(cap_txt, t, [], "")
    cap_txt = re.sub(r"\s+", " ", (cap_txt or "")).strip()
    body_top = max([capr.y1] + [f.y0 for f in fills if f.y0 < capr.y1 + 30 and f.y0 >= capr.y1 - 3])
    body_top = capr.y1 - 0.5
    body_bot = max(hy) if hy else reg.y1
    status = "ruled"
    if not vx:
        status = "no-vrules"
    if len([y for y in hy if y > body_top + 2]) < 2:
        status = "no-hrules" if status == "ruled" else status + "+no-hrules"
    x0, x1 = reg.x0, reg.x1
    body = pymupdf.Rect(x0 - 2, body_top, x1 + 2, body_bot + 0.5)
    lines = [sp for sp in page_lines(pno, body, item.blocks) if not any(id(cap) == id(b) for b in [])]
    # drop caption lines (they sit above body_top anyway)
    cols = [x for x in vx if x0 + 8 < x < x1 - 8]
    if not cols and status.startswith("no-vrules"):
        # columns from text: x positions where many lines start
        starts = Counter(round(sp[0]["bbox"][0]) for sp in lines)
        cand = [x for x, n in starts.items() if n >= 2 and x > x0 + 15]
        cols = merge(cand, 6)
    rows = [y for y in hy if body_top + 2 < y < body_bot - 1]
    if status.endswith("no-hrules"):
        bases = merge([max(sp, key=lambda s: s["size"])["origin"][1] for sp in lines], 1.5)
        rows = [b - 2 for b in bases[1:]]
    grid = grid_md(lines, cols, rows, x0, x1=x1)
    # notes: text under the bottom rule, inside the table item
    notes_rect = pymupdf.Rect(x0 - 2, body_bot + 0.5, x1 + 2, reg.y1 + 2)
    notes = []
    for sp in page_lines(pno, notes_rect, item.blocks):
        t = span_md(sp)
        x = sp[0]["bbox"][0]
        if notes and not (t.lstrip()[:1] in ("a", "b", "c", "d", "e", "f", "g", "h", "*", "†", "‡", "§", "¶") and x < x0 + 6 and False):
            notes[-1] = join(notes[-1], t, [], "")
        else:
            notes.append(t)
    md = f"**{cap_txt}**\n\n"
    if grid:
        n = max(len(r) for r in grid)
        md += "| " + " | ".join(grid[0]) + " |\n|" + "---|" * n + "\n"
        md += "\n".join("| " + " | ".join(r) + " |" for r in grid[1:])
    if notes:
        md += "\n\n" + "\n\n".join(re.sub(r"\s+", " ", n).strip() for n in notes)
    # token check against every word inside the whole table item area
    pdf_words = Counter()
    allr = pymupdf.Rect(x0 - 2, capr.y0 - 1, x1 + 2, reg.y1 + 2)
    for sp in page_lines(pno, allr, item.blocks):
        pdf_words += words(span_md(sp))
    md_words = words(md.replace("**", "").replace("---|", ""))
    # soft hyphen joins make one word out of two pieces: compare without them
    miss = pdf_words - md_words
    extra = md_words - pdf_words
    return md, {"label": item.label, "pdf_page": pno, "status": status, "cols": len(cols) + 1,
                "rows": len(grid), "missing_words": sum(miss.values()), "extra_words": sum(extra.values()),
                "missing_sample": list(miss)[:8], "extra_sample": list(extra)[:8]}


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    pno = int(sys.argv[1])
    order, _ = analyse(pno)
    for it in order:
        if it.kind == "table":
            md, rep = build(pno, it)
            print(md); print(json.dumps(rep, ensure_ascii=False)); print()


if __name__ == "__main__":
    main()
