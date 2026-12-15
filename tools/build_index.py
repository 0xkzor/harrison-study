"""Build the search aids for reading the whole book straight from the PDF.

python tools/build_index.py      (about 1-2 minutes; run again only if the PDF changes)

Writes (no book text is stored, only words -> page numbers and the contents):
  tools/wordindex.json  - every word (lower case) -> list of PDF pages it is on
  tools/pages.json      - PDF page -> printed page label, and printed label -> PDF page
  tools/contents.json   - the PDF's own table of contents (part / section /
                          chapter -> first PDF page), with each entry's page range
The PDF's SHA-256 is recorded so a changed file is noticed.
"""
import os, json, re, hashlib, time
import pymupdf

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CFG = json.load(open(os.path.join(ROOT, "tools", "config.json"), encoding="utf-8"))


def norm_text(t):
    """Page text with line-end hyphenation joined, for searching."""
    t = t.replace("­\n", "").replace("­", "")
    t = t.replace("µ", "μ")                      # micro sign -> Greek mu
    t = re.sub(r"[‐‑]", "-", t)
    return t


def tokens(t):
    return set(w for w in re.findall(r"[0-9A-Za-zÀ-ɏͰ-Ͽ]+", t.lower()) if w)


def main():
    t0 = time.time()
    doc = pymupdf.open(CFG["pdf"])
    h = hashlib.sha256()
    with open(CFG["pdf"], "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    index, labels = {}, {}
    for i in range(doc.page_count):
        page = doc[i]
        labels[i + 1] = page.get_label()
        for w in tokens(norm_text(page.get_text("text"))):
            index.setdefault(w, []).append(i + 1)
    toc = doc.get_toc()
    contents = []
    for k, (lvl, title, p) in enumerate(toc):
        nxt = next((q for l2, _, q in toc[k + 1:] if l2 <= lvl), doc.page_count + 1)
        contents.append({"level": lvl, "title": title, "first_pdf_page": p,
                         "last_pdf_page": max(p, nxt) if nxt <= doc.page_count else doc.page_count,
                         "first_printed": labels.get(p)})
    meta = {"pdf_sha256": h.hexdigest(), "pdf_pages": doc.page_count}
    json.dump({"meta": meta, "index": index}, open(os.path.join(ROOT, "tools", "wordindex.json"), "w", encoding="utf-8"), ensure_ascii=False)
    json.dump({"meta": meta, "label": labels, "pdf_page_of": {v: k for k, v in labels.items()}},
              open(os.path.join(ROOT, "tools", "pages.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    json.dump({"meta": meta, "note": "From the PDF's own outline. The outline can be off by a page "
               "(it said Ch. 102 ends on PDF p. 811; it really ends on p. 812, where Ch. 103 starts). "
               "A chapter can end on the page where the next one starts.", "contents": contents},
              open(os.path.join(ROOT, "tools", "contents.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"{doc.page_count} pages, {len(index)} words, {len(contents)} contents entries, {time.time()-t0:.0f}s")


if __name__ == "__main__":
    main()
