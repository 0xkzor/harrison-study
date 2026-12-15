"""Page layout analysis shared by assemble.py and verify.py.

Classifies every text block of a page (from raw/pymupdf/pNNNN.json) as
margin (running header/footer/sidebar/page number), body, figure caption,
figure label (text inside a figure), table, and puts items in reading order
for the two-column Harrison layout.
"""
import json, os, re
import pymupdf

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTENT_X0, CONTENT_X1 = 36, 576   # outside = sidebar tabs, page numbers
TOP_Y = 40                         # page numbers sit above this
BODY_FONTS = ("MinionPro", "GaramondPremr", "ArnoPro", "ZapfDingbats", "Symbol")


_DOC = None


# Greek letters and arrows the PDF stores as plain characters in its Symbol faces. Every one of the
# 175 places was read from the printed page (2026-12-15); the bold face is shifted by one letter.
_SYM = str.maketrans({"a": "α", "b": "β", "g": "γ", "d": "δ", "k": "κ", "D": "Δ", "\uf8e8": "®"})
_SYMB = str.maketrans({"`": "α", "a": "β", "c": "δ", "f": "γ", "l": "μ", "k": "λ", "ä": "↑", "å": "↓"})


def fix_symbol(d):
    for b in d["blocks"]:
        for l in b.get("lines", ()):
            for s in l["spans"]:
                if s["font"].split("+")[-1].startswith("Symbol"):
                    s["text"] = s["text"].translate(_SYMB if "Bold" in s["font"] else _SYM)
    return d


def load_page(pno):
    return fix_symbol(_load_page(pno))


def _load_page(pno):
    """Span dictionary of a PDF page: the saved pilot copy if there is one,
    otherwise read live from the PDF (nothing is saved)."""
    f = os.path.join(ROOT, "raw/pymupdf", f"p{pno:04d}.json")
    if os.path.exists(f):
        return json.load(open(f, encoding="utf-8"))
    global _DOC
    if _DOC is None:
        cfg = json.load(open(os.path.join(ROOT, "tools", "config.json"), encoding="utf-8"))
        _DOC = pymupdf.open(cfg["pdf"])
    d = _DOC[pno - 1].get_text("dict", flags=pymupdf.TEXTFLAGS_DICT & ~pymupdf.TEXT_PRESERVE_IMAGES)
    return json.loads(json.dumps(d))   # same shape as the saved copies (lists, not tuples)


def _pdf():
    global _DOC
    if _DOC is None:
        cfg = json.load(open(os.path.join(ROOT, "tools", "config.json"), encoding="utf-8"))
        _DOC = pymupdf.open(cfg["pdf"])
    return _DOC


def table_area(pno, cr, others=()):
    """The printed table area that starts at caption rect cr: the caption plus
    every coloured background / rule (vector drawing) connected to it, going
    down the page. Harrison tables are printed on a tinted background with
    rules, so this is the table's real outline even when it spans both columns."""
    page = _pdf()[pno - 1]
    rects = []
    for d in page.get_drawings():
        r = pymupdf.Rect(d["rect"])
        if r.is_empty and not (r.width > 0 or r.height > 0):
            continue
        if r.x0 < CONTENT_X0 - 6 or r.x1 > CONTENT_X1 + 6 or r.y0 < cr.y0 - 5:
            continue
        if any(r.intersects(o) for o in others):
            continue      # background of another table's caption
        rects.append(r)
    reg = pymupdf.Rect(cr)
    left = list(rects)
    changed = True
    while changed:
        changed = False
        grow = reg + (-3, -3, 3, 3)
        keep = []
        for r in left:
            rr = pymupdf.Rect(r.x0, r.y0, max(r.x1, r.x0 + 0.1), max(r.y1, r.y0 + 0.1))
            if rr.intersects(grow):
                reg |= rr; changed = True
            else:
                keep.append(r)
        left = keep
    # never reach into another table: stop before any other caption inside the area
    for o in others:
        if o.intersects(reg):
            if o.y0 > cr.y1 and not (o.x0 >= cr.x1 - 2 or o.x1 <= cr.x0 + 2):
                reg.y1 = min(reg.y1, o.y0 - 1)          # another table below, same column(s)
            elif o.x0 >= cr.x1 - 2:
                reg.x1 = min(reg.x1, o.x0 - 1)          # another table to the right
            elif o.x1 <= cr.x0 + 2:
                reg.x0 = max(reg.x0, o.x1 + 1)          # another table to the left
    return reg


def block_text(b):
    return "".join(s["text"] for l in b["lines"] for s in l["spans"])


def fonts(b):
    return [s["font"] for l in b["lines"] for s in l["spans"] if s["text"].strip()]


def is_body_font(f):
    return f.startswith(BODY_FONTS)


class Item:
    def __init__(self, kind, rect, blocks, label=None):
        self.kind, self.rect, self.blocks, self.label = kind, rect, blocks, label

    def __repr__(self):
        return f"<{self.kind} {self.label or ''} {[round(v) for v in self.rect]}>"


def analyse(pno, doc=None):
    """Return (items_in_reading_order, info) for one PDF page."""
    d = load_page(pno)
    W = d["width"]; mid = W / 2
    blocks = [b for b in d["blocks"] if b.get("type") == 0 and block_text(b).strip()]
    margin, rest = [], []

    def in_margin(r):
        return r.x1 < CONTENT_X0 or r.x0 > CONTENT_X1 or (r.y1 < TOP_Y and (r.x1 < 40 or r.x0 > 570))

    # a page number merged by the PDF reader into a text block (e.g. "3864" on p. 3907): split it off
    split = []

    def sub_line(l, spans):
        bb = pymupdf.Rect(spans[0]["bbox"])
        for x in spans[1:]:
            bb |= pymupdf.Rect(x["bbox"])
        return dict(l, spans=spans, bbox=tuple(bb))
    for b in blocks:
        # ... or even into the same line as body text ("3860 declaration. Economic …" on p. 3903)
        lines = []
        for l in b["lines"]:
            ms = [x for x in l["spans"] if x["text"].strip() and in_margin(pymupdf.Rect(x["bbox"]))]
            rs = [x for x in l["spans"] if x not in ms]
            if ms and any(x["text"].strip() for x in rs):
                lines += [sub_line(l, ms), sub_line(l, rs)]
            else:
                lines.append(l)
        b = dict(b, lines=lines)
        ml = [l for l in b["lines"] if in_margin(pymupdf.Rect(l["bbox"]))]
        if ml and len(ml) < len(b["lines"]):
            keep = [l for l in b["lines"] if l not in ml]
            for part in (ml, keep):
                bb = pymupdf.Rect(part[0]["bbox"])
                for l in part[1:]:
                    bb |= pymupdf.Rect(l["bbox"])
                split.append(dict(b, lines=part, bbox=tuple(bb)))
        else:
            split.append(b)
    blocks = split
    # a block whose lines sit in BOTH columns and none crosses the middle was merged by the PDF reader
    # (e.g. a figure caption at the foot of the left column + the last lines of the right column,
    # same heights, p. 1400): split it into one block per column
    split = []
    for b in blocks:
        ls = b["lines"]
        left = [l for l in ls if l["bbox"][2] <= mid + 4]
        right = [l for l in ls if l["bbox"][0] >= mid - 4]
        if left and right and len(left) + len(right) == len(ls):
            for part in (left, right):
                bb = pymupdf.Rect(part[0]["bbox"])
                for l in part[1:]:
                    bb |= pymupdf.Rect(l["bbox"])
                split.append(dict(b, lines=part, bbox=tuple(bb)))
        else:
            split.append(b)
    blocks = split
    # a figure caption glued by the PDF reader behind a label of the picture ("2%" + "FIGURE 342-1 ...", p. 2637)
    split = []
    for b in blocks:
        k = next((i for i, l in enumerate(b["lines"]) if i and re.match(r"^\s*FIGURE \d+-\d+\s", "".join(x["text"] for x in l["spans"]))), None)
        for part in ((b["lines"][:k], b["lines"][k:]) if k else ()):
            bb = pymupdf.Rect(part[0]["bbox"])
            for l in part[1:]:
                bb |= pymupdf.Rect(l["bbox"])
            split.append(dict(b, lines=part, bbox=tuple(bb)))
        if not k:
            split.append(b)
    blocks = split
    for b in blocks:
        r = pymupdf.Rect(b["bbox"])
        if r.x1 < CONTENT_X0 or r.x0 > CONTENT_X1 or (r.y1 < TOP_Y and (r.x1 < 40 or r.x0 > 570)):
            margin.append(b)
        else:
            rest.append(b)

    # text printed sideways (rotated tables): kept apart, never mixed into the running text
    rotated = [b for b in rest if all(abs(l.get("dir", (1, 0))[0]) < 0.5 for l in b["lines"])]
    rest = [b for b in rest if b not in rotated]
    fig_caps = [b for b in rest if re.match(r"^\s*FIGURE \d+-\d+", block_text(b))]
    tab_caps = [b for b in rest if re.match(r"^\s*TABLE \d+-\d+", block_text(b))]
    areas = [table_area(pno, pymupdf.Rect(c["bbox"]), [pymupdf.Rect(o["bbox"]) for o in tab_caps if o is not c] +
                        [pymupdf.Rect(o["bbox"]) for o in fig_caps]) for c in tab_caps]

    def in_table(b):
        r = pymupdf.Rect(b["bbox"])
        ctr = pymupdf.Point((r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2)
        return any(ctr in (a + (-2, -2, 2, 2)) for a in areas)

    def mostly_body(b):
        """Running text with headings set in the table face (Univers), as in the
        boxed TREATMENT sections: mostly body font, the rest Univers only."""
        n_body = n_uni = n_other = 0
        for l in b["lines"]:
            for x in l["spans"]:
                k = len(x["text"].strip())
                if is_body_font(x["font"]):
                    n_body += k
                elif x["font"].startswith("Univers"):
                    n_uni += k
                else:
                    n_other += k
        return n_other == 0 and n_body > 0 and n_body >= n_uni and not in_table(b)

    body = [b for b in rest if b not in fig_caps and b not in tab_caps
            and fonts(b) and (all(is_body_font(f) for f in fonts(b)) or mostly_body(b))]
    other = [b for b in rest if b not in fig_caps and b not in tab_caps and b not in body]

    items = []
    used = set()
    # tables: caption + following non-body (Univers) blocks in the same x-range, contiguous
    for c in tab_caps:
        cr = pymupdf.Rect(c["bbox"])
        area = areas[tab_caps.index(c)]
        reg = pymupdf.Rect(cr)
        members = [c]
        # every table-font block inside the printed table area belongs to the table
        for b in other:
            if id(b) in used:
                continue
            r = pymupdf.Rect(b["bbox"])
            ctr = pymupdf.Point((r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2)
            if ctr in (area + (-2, -2, 2, 2)) and not any("Helvetica" in f for f in fonts(b)):
                reg |= r; members.append(b); used.add(id(b))
        wide = area.width >= 300
        changed = True
        while changed:
            changed = False
            for b in other:
                if id(b) in used:
                    continue
                r = pymupdf.Rect(b["bbox"])
                if r.y0 >= cr.y0 - 1 and r.x0 >= reg.x0 - 30 and r.x1 <= max(reg.x1, cr.x1) + 300 \
                        and r.y0 <= reg.y1 + 14 and not any("Helvetica" in f for f in fonts(b)):
                    # must not cross into the other column when the table is one column wide
                    if cr.width < 300 and not wide and ((cr.x0 < mid) != (r.x0 < mid)):
                        continue
                    reg |= r; members.append(b); used.add(id(b)); changed = True
        label = re.match(r"^\s*TABLE (\d+-\d+)", block_text(c)).group(1)
        items.append(Item("table", reg, members, label))

    # figures: caption + label text blocks above it inside the caption's x-range
    for c in fig_caps:
        cr = pymupdf.Rect(c["bbox"])
        reg = pymupdf.Rect(cr)
        members = []
        # region above the caption up to the nearest body block in the same x-range
        top = 24
        for b in body:
            r = pymupdf.Rect(b["bbox"])
            if r.y1 <= cr.y0 + 1 and r.x1 > cr.x0 and r.x0 < cr.x1:
                top = max(top, r.y1)
        for b in other:
            if id(b) in used:
                continue
            r = pymupdf.Rect(b["bbox"])
            if r.y0 >= top - 2 and r.y1 <= cr.y0 + 2 and r.x1 > cr.x0 - 10 and r.x0 < cr.x1 + 10:
                members.append(b); used.add(id(b)); reg |= r
        label = re.match(r"^\s*FIGURE (\d+-\d+)", block_text(c)).group(1)
        it = Item("figure", reg, [c] + members, label)
        it.caption, it.labels, it.top = c, members, top
        items.append(it)

    leftovers = [b for b in other if id(b) not in used]
    # notes printed a little below a table ("Abbreviations: ...", "Source: ...") belong to it
    NOTE_START = ("Abbreviation", "Source", "Note", "Data from", "Adapted", "Reproduced", "Modified", "Key:")
    tabs = [i for i in items if i.kind == "table"]
    for b in list(leftovers):
        r = pymupdf.Rect(b["bbox"])
        first = next((x for l in b["lines"] for x in l["spans"] if x["text"].strip()), None)
        sup_start = first is not None and first["size"] < 6.5
        if not (block_text(b).lstrip().startswith(NOTE_START) or sup_start):
            continue
        if not all(f.startswith("Univers") for f in fonts(b)):
            continue
        near = [t for t in tabs if t.rect.y1 - 2 <= r.y0 <= t.rect.y1 + 60 and r.x0 < t.rect.x1 and r.x1 > t.rect.x0]
        if near:
            t = min(near, key=lambda t: r.y0 - t.rect.y1)
            t.blocks.append(b); t.rect |= r; leftovers.remove(b)
    # short lines in the table face outside any table/figure, e.g. a heading inside a box
    for b in list(leftovers):
        if all(f.startswith("Univers") for f in fonts(b)) and len(b["lines"]) <= 3 and not in_table(b) \
                and max(x["size"] for l in b["lines"] for x in l["spans"] if x["text"].strip()) >= 9.4:
            body.append(b); leftovers.remove(b)
    # figure labels (Helvetica) next to a figure on the same page are figure text
    figs = [i for i in items if i.kind == "figure"]
    for b in list(leftovers):
        if figs and all("Helvetica" in f or f.startswith("Symbol") for f in fonts(b)):
            r = pymupdf.Rect(b["bbox"])
            f = min(figs, key=lambda i: abs((i.rect.y0 + i.rect.y1) / 2 - (r.y0 + r.y1) / 2))
            f.blocks.append(b); f.labels.append(b); leftovers.remove(b)
    # sideways labels inside a figure (e.g. receptor names drawn vertically) are figure text
    for b in list(rotated):
        r = pymupdf.Rect(b["bbox"])
        ctr = pymupdf.Point((r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2)
        for f in figs:
            cap = pymupdf.Rect(f.caption["bbox"])
            band = pymupdf.Rect(cap.x0 - 12, f.top - 2, cap.x1 + 12, cap.y1)
            if ctr in band:
                f.blocks.append(b); f.labels.append(b); rotated.remove(b)
                break
    if rotated:
        rr = pymupdf.Rect(rotated[0]["bbox"])
        for b in rotated[1:]:
            rr |= pymupdf.Rect(b["bbox"])
        items.append(Item("rotated", rr, rotated, None))
    for b in body:
        items.append(Item("body", pymupdf.Rect(b["bbox"]), [b]))
    # non-body text not claimed by a figure/table (should not happen; reported)
    for b in leftovers:
        items.append(Item("unclaimed", pymupdf.Rect(b["bbox"]), [b]))

    # reading order: full-width items split the page into bands; inside a band
    # the left column is read top to bottom, then the right column.
    # A wide figure or table with running text BESIDE it (a narrow piece of one column runs down its side)
    # does not split the page: the column goes on past it (p. 136, 980; found 2026-12-15). It is read with
    # the column on its own side.
    def beside(f):
        for i in items:
            if i.kind != "body" or i.rect.width > 330:
                continue
            for l in i.blocks[0]["lines"]:
                r = pymupdf.Rect(l["bbox"])
                if min(r.y1, f.rect.y1) - max(r.y0, f.rect.y0) > 4 and r.width > 60 and (r.x1 <= f.rect.x0 + 3 or r.x0 >= f.rect.x1 - 3):
                    return "R" if r.x0 < f.rect.x0 else "L"
        return None
    side = {id(i): beside(i) for i in items if i.kind in ("figure", "table") and i.rect.width > 330}
    info_side = [(i.kind, i.label, side[id(i)]) for i in items if side.get(id(i))]
    full = sorted([i for i in items if i.rect.width > 330 and not side.get(id(i))], key=lambda i: i.rect.y0)
    cols = [i for i in items if i.rect.width <= 330 or side.get(id(i))]
    order = []

    def is_left(i):
        return side[id(i)] == "L" if side.get(id(i)) else (i.rect.x0 + i.rect.x1) / 2 < mid
    edges = [-1e9] + [f.rect.y0 for f in full] + [1e9]
    for k in range(len(edges) - 1):
        lo, hi = edges[k], edges[k + 1]
        band = [i for i in cols if lo <= (i.rect.y0 + i.rect.y1) / 2 < hi]
        left = sorted([i for i in band if is_left(i)], key=lambda i: i.rect.y0)
        right = sorted([i for i in band if not is_left(i)], key=lambda i: i.rect.y0)
        order += left + right
        if k < len(full):
            order.append(full[k])
    assert len(order) == len(items), (pno, len(order), len(items))
    info = {"side": info_side, "margin": margin, "W": W, "mid": mid, "label": None}
    return order, info
