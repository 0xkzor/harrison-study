"""Second, independent reading of every page: pdfplumber vs PyMuPDF.

python tools/crosscheck.py [FIRST LAST]      (default: every page; resumable)

The book files are made from PyMuPDF's reading of the PDF. This reads each page
again with a different engine (pdfplumber) and compares the two readings as a
multiset of printed characters (spaces and soft hyphens ignored). A page where
the engines disagree is listed in tools/crosscheck.jsonl for a look at the page
picture. pdfplumber reads a one-page copy of the page (it freezes on the full
386 MB file; the copy keeps the page's content stream and fonts unchanged).
Create tools/STOP to pause.
"""
import sys, os, json, collections, time, tempfile
import pymupdf, pdfplumber

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CFG = json.load(open(os.path.join(ROOT, "tools", "config.json"), encoding="utf-8"))
OUT = os.path.join(ROOT, "tools", "crosscheck.jsonl")
STOP = os.path.join(ROOT, "tools", "STOP")
SKIP = set(" \t\n\r­   \xa0 ")


def chars(t):
    return collections.Counter(c for c in t if c not in SKIP)


def main():
    try:
        import ctypes
        ctypes.windll.kernel32.SetPriorityClass(ctypes.windll.kernel32.GetCurrentProcess(), 0x4000)
    except Exception:
        pass
    doc = pymupdf.open(CFG["pdf"])
    a, b = (int(sys.argv[1]), int(sys.argv[2])) if len(sys.argv) > 2 else (1, doc.page_count)
    done = set()
    if os.path.exists(OUT):
        for ln in open(OUT, encoding="utf-8"):
            done.add(json.loads(ln)["page"])
    tmp = os.path.join(tempfile.gettempdir(), "hs_onepage.pdf")
    with open(OUT, "a", encoding="utf-8") as f:
        for pno in range(a, b + 1):
            if pno in done:
                continue
            if os.path.exists(STOP):
                print("STOP file found - paused before page", pno); return
            page = doc[pno - 1]
            ca = chars(page.get_text("text"))
            one = pymupdf.open(); one.insert_pdf(doc, from_page=pno - 1, to_page=pno - 1); one.save(tmp); one.close()
            try:
                with pdfplumber.open(tmp) as pl:
                    cb = chars("".join(c["text"] for c in pl.pages[0].chars))
                err = None
            except Exception as e:
                cb, err = collections.Counter(), f"{type(e).__name__}: {e}"
            soft = page.get_text("text").count("\u00ad")
            oa, ob = dict(ca - cb), dict(cb - ca)
            # known, explained differences (seen in the pilot): pdfplumber reads the invisible
            # soft hyphen as "-", and the decorative heading square "■" only exists in PyMuPDF
            ra, rb = dict(oa), dict(ob)
            if rb.get("-", 0) == soft:
                rb.pop("-", None)
            ra.pop("\u25a0", None)
            rec = {"page": pno, "printed": page.get_label(), "soft_hyphens": soft,
                   "explained_only": not ra and not rb and err is None,
                   "unexplained_pymupdf": ra, "unexplained_pdfplumber": rb,
                   "pymupdf": sum(ca.values()),
                   "pdfplumber": sum(cb.values()), "only_pymupdf": dict(ca - cb), "only_pdfplumber": dict(cb - ca),
                   "same": ca == cb and err is None}
            if err:
                rec["error"] = err
            f.write(json.dumps(rec, ensure_ascii=False) + "\n"); f.flush()
            if pno % 100 == 0:
                print("page", pno, time.strftime("%H:%M:%S"), flush=True)


if __name__ == "__main__":
    main()
