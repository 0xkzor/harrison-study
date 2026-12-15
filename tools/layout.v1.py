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


def load_page(pno):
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
    for b in blocks:
        r = pymupdf.Rect(b["bbox"])
        if r.x1 < CONTENT_X0 or r.x0 > CONTENT_X1 or (r.y1 < TOP_Y and (r.x1 < 40 or r.x0 > 570)):
            margin.append(b)
        else:
            rest.append(b)

    fig_caps = [b for b in rest if re.match(r"^\s*FIGURE \d+-\d+", block_text(b))]
    tab_caps = [b for b in rest if re.match(r"^\s*TABLE \d+-\d+", block_text(b))]
    body = [b for b in rest if b not in fig_caps and b not in tab_caps
            and fonts(b) and all(is_body_font(f) for f in fonts(b))]
    other = [b for b in rest if b not in fig_caps and b not in tab_caps and b not in body]

    items = []
    used = set()
    # tables: caption + following non-body (Univers) blocks in the same x-range, contiguous
    for c in tab_caps:
        cr = pymupdf.Rect(c["bbox"])
        reg = pymupdf.Rect(cr)
        members = [c]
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
                    if cr.width < 300 and ((cr.x0 < mid) != (r.x0 < mid)):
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
    for b in body:
        items.append(Item("body", pymupdf.Rect(b["bbox"]), [b]))
    # non-body text not claimed by a figure/table (should not happen; reported)
    for b in leftovers:
        items.append(Item("unclaimed", pymupdf.Rect(b["bbox"]), [b]))

    # reading order: full-width items split the page into bands; inside a band
    # the left column is read top to bottom, then the right column.
    full = sorted([i for i in items if i.rect.width > 330], key=lambda i: i.rect.y0)
    cols = [i for i in items if i.rect.width <= 330]
    order = []
    edges = [-1e9] + [f.rect.y0 for f in full] + [1e9]
    for k in range(len(edges) - 1):
        lo, hi = edges[k], edges[k + 1]
        band = [i for i in cols if lo <= (i.rect.y0 + i.rect.y1) / 2 < hi]
        left = sorted([i for i in band if (i.rect.x0 + i.rect.x1) / 2 < mid], key=lambda i: i.rect.y0)
        right = sorted([i for i in band if (i.rect.x0 + i.rect.x1) / 2 >= mid], key=lambda i: i.rect.y0)
        order += left + right
        if k < len(full):
            order.append(full[k])
    assert len(order) == len(items), (pno, len(order), len(items))
    info = {"margin": margin, "W": W, "mid": mid, "label": None}
    return order, info
