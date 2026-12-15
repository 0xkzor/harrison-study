"""Read one printed page of the book, live from the PDF (nothing is saved).

python tools/page.py 766            printed page 766 (the number printed on the page)
python tools/page.py --pdf 809      by PDF page number instead
python tools/page.py 766 --image    also save a picture of the page (200 DPI) and print its path

Prints the page in reading order (left column, then right column, full-width
items in place): headings, paragraphs, figure captions, and tables.
Line-end hyphenation is joined exactly as in the pilot chapter files.
TABLES are printed line by line as they sit on the page; the cell grid is
NOT rebuilt here, so before quoting a table cell, open the --image picture
and read the cell there.
"""
import sys, os, json, re, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from layout import analyse, block_text, ROOT
from assemble import merged_lines, span_md, join, kind_of_line
import pymupdf


def para_text(block):
    out, cur = [], None
    for g in merged_lines(block):
        kind, _ = kind_of_line(g)
        if kind == "decor":
            continue
        t = span_md(g["spans"])
        if kind in ("h1", "h2", "h_plain", "title"):
            if cur is not None:
                out.append(cur); cur = None
            out.append("## " + t.strip()); continue
        cur = t.strip() if cur is None else join(cur, t, [], "")
    if cur is not None:
        out.append(cur)
    return "\n".join(re.sub(r"[ \t]+", " ", x) for x in out)


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    a = sys.argv[1:]
    pages = json.load(open(os.path.join(ROOT, "tools", "pages.json"), encoding="utf-8"))
    if "--pdf" in a:
        pno = int(a[a.index("--pdf") + 1])
    else:
        lab = next(x for x in a if not x.startswith("--"))
        if lab not in pages["pdf_page_of"]:
            raise SystemExit(f"printed page {lab!r} not found")
        pno = int(pages["pdf_page_of"][lab])
    printed = pages["label"][str(pno)]
    print(f"=== Printed page {printed} (PDF page {pno}) ===\n")
    try:
        order, info = analyse(pno)
    except Exception as e:  # unusual page layout: plain text, flagged
        print(f"[layout not recognised ({e!r}); plain text in PDF order below - check with --image]\n")
        cfg = json.load(open(os.path.join(ROOT, "tools", "config.json"), encoding="utf-8"))
        print(pymupdf.open(cfg["pdf"])[pno - 1].get_text("text"))
        order = []
    for it in order:
        if it.kind == "body":
            print(para_text(it.blocks[0])); print()
        elif it.kind == "figure":
            print(f"[FIGURE {it.label} caption]"); print(para_text(it.caption))
            print(f"[the figure itself is a picture: open it with --image before saying what it shows]\n")
        elif it.kind == "table":
            print(f"[TABLE {it.label} - lines as printed; the cell grid is NOT rebuilt. "
                  f"Open --image and read the cell there before quoting it]")
            for b in sorted(it.blocks, key=lambda b: (b["bbox"][1], b["bbox"][0])):
                for g in merged_lines(b):
                    print("  " + span_md(g["spans"]).strip())
            print()
        else:
            print("[other text on the page]"); print(block_text(it.blocks[0]).strip()); print()
    if "--image" in a:
        cfg = json.load(open(os.path.join(ROOT, "tools", "config.json"), encoding="utf-8"))
        d = os.path.join(tempfile.gettempdir(), "harrison_view")
        os.makedirs(d, exist_ok=True)
        f = os.path.join(d, f"page_{printed}_pdf{pno}.png")
        pymupdf.open(cfg["pdf"])[pno - 1].get_pixmap(dpi=200).save(f)
        print(f"[page picture: {f}]")


if __name__ == "__main__":
    main()
