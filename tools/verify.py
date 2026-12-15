"""Step 2 - automatic checks for one chapter. Writes tools/verify_chNNN.json
and prints a summary. The visual (page image) check is done separately and
recorded in verification_report.md.

python tools/verify.py CHAPTER
Checks:
 1 coverage      every PDF page of the chapter has a manifest entry, raw text from
                 both engines, a render, and all steps done
 2 cross-check   PyMuPDF vs pdfplumber, per page: the multiset of all printed
                 characters (spaces and soft hyphens ignored) must be equal
 3 images        unique images saved = unique images embedded (PyMuPDF), and
                 image placements = pdfplumber's image count
 4 references    every "Fig. X-Y" / "Table X-Y" of this chapter mentioned in the text
                 has a saved figure image / table file; references to other
                 chapters are listed
 5 book = PDF    the words of book/chNNN_*.md (minus what was added: page markers,
                 Markdown signs, image links, "Description (added)" lines, file
                 comments) are exactly the words of the chapter in the PDF:
                 (a) all words incl. tables and captions, as a multiset,
                 (b) running text only, in reading order, as an exact sequence
"""
import sys, os, re, json, glob, collections, difflib
import pymupdf
from layout import analyse, block_text, ROOT
from assemble import chapter_items

sys.stdout.reconfigure(encoding="utf-8")
WS = re.compile(r"[\s    \xa0]+")


def norm_chars(t):
    t = t.replace("­", "")
    return collections.Counter(c for c in t if not c.isspace() and c not in "    \xa0")


def block_words(b, skip_dingbats=True):
    """Words of a PDF block as printed (lines joined like the assembler does)."""
    lines = []
    for l in b["lines"]:
        t = "".join(s["text"].replace("\n", "") for s in l["spans"]
                    if not (skip_dingbats and s["font"].startswith("ZapfDingbats")))
        lines.append(t)
    txt = ""
    for t in lines:
        if txt.rstrip(" ").endswith("­"):
            txt = txt.rstrip(" ")[:-1] + t.lstrip(" ")
        elif txt.rstrip(" ").endswith(("-", "–", "—", "/")):
            txt = txt.rstrip(" ") + t.lstrip(" ")
        else:
            txt = txt + " " + t
    return [w for w in WS.split(txt.replace("­", "")) if w]


def book_words(md, keep_floats=True):
    out = []
    md = re.sub(r"<!--.*?-->", " ", md, flags=re.S)
    lines = md.split("\n")
    in_float = False
    for ln in lines:
        s = ln.strip()
        if s.startswith("Description (added):"):
            continue
        if s.startswith("!["):
            continue
        if re.match(r"^\|(\s*-+\s*\|)+$", s):
            continue
        is_float_line = s.startswith("|") or s.startswith("**TABLE") or s.startswith("FIGURE ") or \
            s.startswith("<sup>a</sup>") or s.startswith("<sup>b</sup>") or s.startswith("Note:") or \
            s.startswith("Abbreviations:") or s in ("**Oral Compounds**", "**Intravenous Compounds**")
        if not keep_floats and is_float_line:
            continue
        s = re.sub(r"\[p\. [^\]]+\]", " ", s)
        s = re.sub(r"^#+ ", "", s)
        s = s.replace("<br>", " ").replace("**", "")
        s = re.sub(r"</?su[pb]>", "", s)
        s = s.replace("\\|", "\u0000").replace("|", " ").replace("\u0000", "|")
        out += [w for w in WS.split(s) if w]
    return out


def main():
    ch = sys.argv[1]
    cfg = json.load(open(os.path.join(ROOT, "tools", "chapters.json"), encoding="utf-8"))[ch]
    man = json.load(open(os.path.join(ROOT, "manifest.json"), encoding="utf-8"))
    pages = list(range(cfg["first_pdf_page"], cfg["last_pdf_page"] + 1))
    res = {"chapter": ch, "pages": pages, "problems": [], "review_pages": []}

    # 1 coverage
    cov = []
    for p in pages:
        e = man["pages"].get(str(p))
        ok = bool(e) and len(e["steps_done"]) == 6 and all(os.path.exists(os.path.join(ROOT, f)) for f in
            [f"raw/pymupdf/p{p:04d}.txt", f"raw/pdfplumber/p{p:04d}.txt"] + ([e["render"]] if e and e["render"] else []))
        cov.append((p, ok, e["text_source"] if e else None))
        if not ok:
            res["problems"].append(f"coverage: page {p} incomplete")
    res["coverage"] = cov

    # 2 cross-check
    cross = []
    for p in pages:
        a = open(os.path.join(ROOT, f"raw/pymupdf/p{p:04d}.txt"), encoding="utf-8").read()
        b = open(os.path.join(ROOT, f"raw/pdfplumber/p{p:04d}.txt"), encoding="utf-8").read()
        ca, cb = norm_chars(a), norm_chars(b)
        only_a = dict(ca - cb); only_b = dict(cb - ca)
        cross.append({"page": p, "chars_pymupdf": sum(ca.values()), "chars_pdfplumber": sum(cb.values()),
                      "only_pymupdf": only_a, "only_pdfplumber": only_b})
        if only_a or only_b:
            res["review_pages"].append(p)
    res["cross_check"] = cross

    # 3 images
    imgs = []
    for p in pages:
        e = man["pages"][str(p)]
        placements = sum(len(i.get("rects", [])) for i in e["images"])
        saved_files = [i["file"] for i in e["images"] if i.get("file") and os.path.exists(os.path.join(ROOT, i["file"]))]
        ok = e["images_embedded"] == len(saved_files) and placements == e["images_pdfplumber"]
        imgs.append({"page": p, "unique_embedded": e["images_embedded"], "saved": len(saved_files),
                     "placements": placements, "pdfplumber": e["images_pdfplumber"], "ok": ok})
        if not ok:
            res["problems"].append(f"images: page {p} counts differ")
    res["images"] = imgs

    # 4 references
    files = sorted(glob.glob(os.path.join(ROOT, "book", f"ch{ch}_*.md")))
    md = "\n".join(open(f, encoding="utf-8").read() for f in files)
    body_md = re.sub(r"<!--.*?-->", "", md, flags=re.S)
    refs = set()
    for m in re.finditer(r"\b(Figs?\.|Figures?|Tables?)\s+(\d+-\d+)((?:\s*(?:,|and|–|-)\s*\d+-\d+)*)", body_md):
        kind = "Fig" if m.group(1).startswith("Fig") else "Table"
        for n in [m.group(2)] + re.findall(r"\d+-\d+", m.group(3) or ""):
            refs.add((kind, n))
    ref_rows = []
    for kind, n in sorted(refs):
        own = n.split("-")[0] == ch
        if kind == "Fig":
            have = [v["file"] for p in pages for k, v in man["pages"][str(p)].get("figures", {}).items() if k == n]
        else:
            have = [cfg["tables_md"][n]] if n in cfg.get("tables_md", {}) else []
        ref_rows.append({"ref": f"{kind} {n}", "this_chapter": own, "files": have})
        if own and not have:
            res["problems"].append(f"reference {kind} {n} has no file")
    res["references"] = ref_rows

    # 5 book = PDF
    seq = chapter_items(cfg, man)
    pdf_all, pdf_body = [], []
    for p, _, it in seq:
        if it.kind == "body":
            w = block_words(it.blocks[0]); pdf_all += w; pdf_body += w
        elif it.kind == "figure":
            pdf_all += block_words(it.caption)
        elif it.kind == "table":
            for b in it.blocks:
                pdf_all += block_words(b)
    bk_all = book_words(md, True)
    bk_body = book_words(md, False)
    A, B = collections.Counter(pdf_all), collections.Counter(bk_all)
    res["words_pdf"] = len(pdf_all); res["words_book"] = len(bk_all)
    res["words_only_in_pdf"] = dict(A - B); res["words_only_in_book"] = dict(B - A)
    if A != B:
        res["problems"].append("book vs PDF: word multiset differs")
    sm = difflib.SequenceMatcher(a=pdf_body, b=bk_body, autojunk=False)
    diffs = [(op, pdf_body[i1:i2], bk_body[j1:j2]) for op, i1, i2, j1, j2 in sm.get_opcodes() if op != "equal"]
    res["body_sequence_diffs"] = diffs
    if diffs:
        res["problems"].append(f"book vs PDF: running text order differs in {len(diffs)} places")

    json.dump(res, open(os.path.join(ROOT, "tools", f"verify_ch{ch}.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("coverage:", all(c[1] for c in cov), [(c[0], c[2]) for c in cov])
    print("cross-check pages with differences:", res["review_pages"])
    for c in cross:
        if c["only_pymupdf"] or c["only_pdfplumber"]:
            print("   p", c["page"], "only PyMuPDF:", c["only_pymupdf"], "only pdfplumber:", c["only_pdfplumber"])
    print("images:", [(i["page"], i["unique_embedded"], i["saved"], i["placements"], i["pdfplumber"], i["ok"]) for i in imgs])
    print("references:", [(r["ref"], bool(r["files"]) if r["this_chapter"] else "other chapter") for r in ref_rows])
    print("words PDF", len(pdf_all), "book", len(bk_all), "only in PDF", res["words_only_in_pdf"], "only in book", res["words_only_in_book"])
    print("running-text order differences:", len(diffs))
    for d in diffs[:20]:
        print("   ", d)
    print("PROBLEMS:", res["problems"] or "none")


if __name__ == "__main__":
    main()
