"""Find where a word or phrase is printed in the book (whole PDF).

python tools/find.py "ferric carboxymaltose" [--max 60] [--chapter 102]

Uses tools/wordindex.json to pick the pages that contain every word, then
opens only those pages in the PDF and checks the exact phrase (case is
ignored; line-end hyphenation is joined; the micro sign and Greek mu are
treated as the same letter; "-" also matches "–"). Prints, for every hit:
printed page, PDF page, the chapter it is in, and a short piece of the text
around it (to choose which pages to read; quote only from tools/page.py).
"""
import sys, os, json, re
import pymupdf
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_index import norm_text, tokens, ROOT, CFG


def chapter_of(pno, contents):
    best = None
    for c in contents:
        if c["first_pdf_page"] <= pno and (best is None or c["first_pdf_page"] >= best["first_pdf_page"]) \
                and c["level"] >= (best["level"] if best and best["first_pdf_page"] == c["first_pdf_page"] else 0):
            best = c
    return best["title"] if best else "?"


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    args = sys.argv[1:]
    mx = int(args[args.index("--max") + 1]) if "--max" in args else 60
    chap = args[args.index("--chapter") + 1] if "--chapter" in args else None
    phrase = " ".join(a for i, a in enumerate(args) if not a.startswith("--") and (i == 0 or not args[i - 1].startswith("--")))
    idx = json.load(open(os.path.join(ROOT, "tools", "wordindex.json"), encoding="utf-8"))["index"]
    labels = json.load(open(os.path.join(ROOT, "tools", "pages.json"), encoding="utf-8"))["label"]
    contents = json.load(open(os.path.join(ROOT, "tools", "contents.json"), encoding="utf-8"))["contents"]
    ws = tokens(norm_text(phrase))
    if not ws:
        raise SystemExit("nothing to search")
    pages = None
    for w in ws:
        s = set(idx.get(w, []))
        pages = s if pages is None else pages & s
    pages = sorted(pages or [])
    if chap:
        c = next((c for c in contents if re.match(rf"^{re.escape(chap)}\s", c["title"])), None)
        if not c:
            raise SystemExit(f"chapter {chap} not found in contents.json")
        pages = [p for p in pages if c["first_pdf_page"] <= p <= c["last_pdf_page"]]
    # exact phrase check on the candidate pages
    # build the pattern character by character: any space = any run of white
    # space (line breaks too); any dash/hyphen/minus matches every dash kind
    DASHES = "-‐‑‒–—−"
    pat = ""
    for ch in re.sub(r"\s+", " ", norm_text(phrase).lower().strip()):
        if ch == " ":
            pat += r"\s+"
        elif ch in DASHES:
            pat += "[" + re.escape(DASHES) + "]"
        else:
            pat += re.escape(ch)
    rx = re.compile(pat)
    doc = pymupdf.open(CFG["pdf"])
    hits = 0
    for p in pages:
        t = norm_text(doc[p - 1].get_text("text"))
        low = t.lower()
        found = [m.start() for m in rx.finditer(low)]
        for s in found:
            hits += 1
            if hits <= mx:
                snip = re.sub(r"\s+", " ", t[max(0, s - 70): s + len(phrase) + 70])
                print(f"p. {labels[str(p)]} (PDF {p}) | {chapter_of(p, contents)[:60]} | ...{snip}...")
    print(f"\n{hits} hit(s) on {len(set(pages))} candidate page(s)" + (f"; first {mx} shown, use --max" if hits > mx else ""))


if __name__ == "__main__":
    main()
