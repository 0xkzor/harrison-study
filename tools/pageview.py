"""pageview.py OUT PDFPAGE...: draws on the printed page the number of each block in the order the book files carry it
(black = running text, blue = heading, red = table/figure/footnote block). 6 pages per sheet. For the check by eye."""
import sys, glob, re, os, csv
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
out = sys.argv[1]; pages = [int(x) for x in sys.argv[2:]]; sys.argv = ["x"]
import tidy, layout, pymupdf
D = layout._pdf(); R = tidy.ROOT
rows = list(csv.DictReader(open(glob.glob(R + "/chapters.csv")[0], encoding="utf-8-sig"))) if glob.glob(R + "/chapters.csv") else None
norm = lambda x: re.sub(r"[^a-z0-9]", "", re.sub(r"<[^>]+>|\*\(added.*?\)\*|\[p\. \w+\]", "", x).lower())
ALL = {}
def load():
    for f in sorted(glob.glob(R + "/book/*/*.md")):
        run = None
        for c in tidy.chunks(open(f, encoding="utf8").read()):
            fl = c.startswith("<!-- float"); mk = [m for m in re.finditer(r"\[p\. (\w+)\]", c)]
            if fl:
                if mk: ALL.setdefault(mk[0][1], []).append((f, "F", c))
                elif run: ALL.setdefault(run, []).append((f, "F", c))
                continue
            if c.startswith("<!--") and not c.startswith("<!-- outside"): continue
            parts = re.split(r"\[p\. (\w+)\]", c)
            for k in range(0, len(parts), 2):
                if k: run = parts[k - 1]
                if parts[k].strip() and run: ALL.setdefault(run, []).append((f, "H" if c.startswith("#") else "T", parts[k].strip()))
load()
def where(p, key):
    """rect of the first line whose text starts with key"""
    for b in p.get_text("dict")["blocks"]:
        for l in b.get("lines", []):
            x = norm("".join(s["text"] for s in l["spans"]))
            if len(x) > 3 and (x.startswith(key[:14]) or (len(x) < 14 and key.startswith(x))): return pymupdf.Rect(l["bbox"])
    return None
W, H = 440, 560; miss = []
for s in range(0, len(pages), 6):
    o = pymupdf.open(); g = o.new_page(width=W * 3, height=H * 2)
    for i, q in enumerate(pages[s:s + 6]):
        p = D[q - 1]; lab = str(q - 43); r = pymupdf.Rect(i % 3 * W, i // 3 * H, i % 3 * W + W - 4, i // 3 * H + H - 4)
        g.show_pdf_page(r, D, q - 1); z = min(r.width / p.rect.width, r.height / p.rect.height)
        ox = r.x0 + (r.width - p.rect.width * z) / 2; oy = r.y0 + (r.height - p.rect.height * z) / 2
        g.insert_text((r.x0 + 4, r.y0 + 12), f"PDF {q}", fontsize=11, color=(1, 0, 0))
        for n, (f, k, t) in enumerate(ALL.get(lab, []), 1):
            if k == "F":
                m = re.search(r"^(?:\*\*)?((?:TABLE|FIGURE) [^\n]+)", t, re.M); key = norm(m[1]) if m else norm(re.sub(r"<!--.*?-->|!\[.*?\)", "", t))
            else: key = norm(re.sub(r"^#+ |<!-- outside -->", "", t))
            w = where(p, key) if key else None
            if w is None: miss.append((q, n, k, t[:80].replace("\n", "/"))); continue
            c = {"T": (0, 0, 0), "H": (0, 0, 1), "F": (1, 0, 0)}[k]
            pt = pymupdf.Point(ox + w.x0 * z - 13, oy + w.y1 * z)
            g.draw_rect(pymupdf.Rect(pt.x - 1, pt.y - 9, pt.x + (12 if n > 9 else 7), pt.y + 2), color=c, fill=(1, 1, .5), width=.4)
            g.insert_text(pt, str(n), fontsize=9.5, color=c)
    g.get_pixmap(dpi=110).save(f"{out}/pv{s // 6 + 1:02d}.png")
for m in miss: print("not located:", *m)
