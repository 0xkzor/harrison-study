"""Find every chapter opening in the extracted pages and write tools/chapmap.json.

python tools/chapmap.py

A chapter opening = the big chapter number (GaramondPremr font, size > 20,
text = digits, optionally with a letter, e.g. "102" or "S1") with the
chapter title (GaramondPremr, size 14-20) beside it. Found from the page
text itself (the PDF outline was wrong for Ch. 102, so it is only compared,
never trusted). Writes, for every chapter: number, title, PDF page and y of
the opening, printed page, and the range first_pdf_page..last_pdf_page
(last = the page where the next chapter opens, because a chapter can end
on the same page where the next one starts; assemble.py cuts there).
"""
import os, json, re, glob
import pymupdf, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from layout import load_page

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def openers(pno):
    d = load_page(pno)
    nums, titles = [], []
    for b in d["blocks"]:
        if b.get("type") != 0:
            continue
        for l in b["lines"]:
            for s in l["spans"]:
                if not s["font"].startswith("GaramondPremr") or not s["text"].strip():
                    continue
                if s["size"] > 20 and re.fullmatch(r"\s*[A-Z]?\d+[A-Z]?\s*", s["text"]):
                    nums.append(s)
                elif 14 <= s["size"] <= 20:
                    titles.append(s)
    out = []
    for n in nums:
        nb = n["bbox"]
        # title spans: to the right of the number, starting near its top
        t = [s for s in titles if s["bbox"][0] > nb[0] and s["bbox"][0] < nb[2] + 40
             and nb[1] - 25 < s["bbox"][1] < nb[3] + 80]
        t.sort(key=lambda s: (round(s["bbox"][1]), s["bbox"][0]))
        title = re.sub(r"\s+", " ", "".join(s["text"] for s in t)).strip()
        out.append({"number": n["text"].strip(), "y": round(nb[1], 1), "x": round(nb[0], 1), "title": title})
    return out


def main():
    cfg0 = json.load(open(os.path.join(ROOT, "tools", "config.json"), encoding="utf-8"))
    doc0 = pymupdf.open(cfg0["pdf"])
    pages = list(range(1, doc0.page_count + 1))
    found = []
    for p in pages:
        if p % 200 == 0:
            print("page", p, flush=True)
        for o in openers(p):
            o["pdf_page"] = p
            o["printed"] = doc0[p - 1].get_label()
            found.append(o)
    found.sort(key=lambda o: (o["pdf_page"], o["y"] if o["x"] < 306 else o["y"] + 10000))
    for i, o in enumerate(found):
        o["first_pdf_page"] = o["pdf_page"]
        o["last_pdf_page"] = found[i + 1]["pdf_page"] if i + 1 < len(found) else None
    # outline, for comparison only
    cfg = json.load(open(os.path.join(ROOT, "tools", "config.json"), encoding="utf-8"))
    doc = pymupdf.open(cfg["pdf"])
    toc = [{"level": l, "title": t, "pdf_page": p} for l, t, p in doc.get_toc()]
    json.dump({"pages_scanned": [pages[0], pages[-1], len(pages)] if pages else None,
               "chapters": found, "outline": toc},
              open(os.path.join(ROOT, "tools", "chapmap.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(len(pages), "pages scanned;", len(found), "chapter openings;", len(toc), "outline entries")


if __name__ == "__main__":
    main()
