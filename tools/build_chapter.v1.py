"""Build chapters of the whole book automatically, and check each one against the PDF.

python tools/build_chapter.py 1 2 3        build these chapters
python tools/build_chapter.py --all        every chapter in tools/chapmap.json (102 is skipped:
                                           it is the hand-checked pilot)
python tools/build_chapter.py 102 --out C:/somewhere   build into another folder (test)

Same text rules as assemble.py (the pilot): book text is copied span by span
from the PDF; the only changes are the ones listed there (line joins, soft
hyphens, page markers, headings, <sup>/<sub>). Nothing is typed by hand.

Per chapter it writes
  book/chN_NN_topic.md                running text, headings, page markers, tables, figure captions
  tables/chN_tableX-Y.md              every table (automatic grid from the printed rules)
  images/chN_pPPPP_tableX-Y.png       picture of every table (to read cells from)
  images/chN_pPPPP_figX-Y.png         picture of every figure
  tools/verify/chN.json               the check result
Check (the gate): the words of the book files (minus what was added: page
markers, Markdown signs, image links, "(added)" lines, comments) must be
(a) exactly the words of the chapter in the PDF as a multiset, and
(b) the running text in the same order, word for word.
A table whose automatic grid fails its own word check is still written, but is
marked in the book with a "Check (added):" line that points to its picture.
"""
import sys, os, re, json, collections, difflib, time, traceback
import pymupdf
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from layout import analyse, block_text, ROOT
from assemble import merged_lines, span_md, kind_of_line, join
from verify import block_words
import auto_table

CFG = json.load(open(os.path.join(ROOT, "tools", "config.json"), encoding="utf-8"))
DOC = pymupdf.open(CFG["pdf"])
CHMAP = json.load(open(os.path.join(ROOT, "tools", "chapmap.json"), encoding="utf-8"))["chapters"]
WS = re.compile(r"[\s\u2002\u2003\u2009\xa0\u202f]+")
DPI = 200
PILOT = {"102"}
# the book's index starts on this PDF page (from the PDF outline); the last chapter ends before it
INDEX_PAGE = [o["pdf_page"] for o in json.load(open(os.path.join(ROOT, "tools", "chapmap.json"), encoding="utf-8"))["outline"]
              if o["level"] == 1 and o["title"] == "Index"][0]


def label(pno):
    return DOC[pno - 1].get_label() or str(pno)


def opener_number(it):
    if it.kind != "body":
        return None
    for l in it.blocks[0]["lines"]:
        for s in l["spans"]:
            if s["font"].startswith("GaramondPremr") and s["size"] > 20 and re.fullmatch(r"\s*[A-Z]?\d+[A-Z]?\s*", s["text"]):
                return s["text"].strip()
    return None


def is_title_block(it):
    return it.kind == "body" and any(s["font"].startswith("GaramondPremr")
                                     for l in it.blocks[0]["lines"] for s in l["spans"] if s["text"].strip())


def chapter_seq(i, last_page_of_book):
    o = CHMAP[i]
    nxt = CHMAP[i + 1] if i + 1 < len(CHMAP) else None
    lastp = nxt["pdf_page"] if nxt else last_page_of_book
    seq = []
    for pno in range(o["pdf_page"], lastp + 1):
        order, _ = analyse(pno)
        for it in order:
            seq.append((pno, label(pno), it))
    start = [k for k, (p, _, it) in enumerate(seq) if p == o["pdf_page"] and opener_number(it) == o["number"]][0]
    end = len(seq)
    if nxt:
        e = [k for k, (p, _, it) in enumerate(seq) if k > start and p == nxt["pdf_page"] and opener_number(it) == nxt["number"]]
        end = e[0]
        # the next chapter's own title block may come just before its big number
        while end > start + 1 and seq[end - 1][0] == nxt["pdf_page"] and is_title_block(seq[end - 1][2]):
            end -= 1
    k0 = start
    while k0 > 0 and seq[k0 - 1][0] == o["pdf_page"] and is_title_block(seq[k0 - 1][2]):
        k0 -= 1
    return seq[k0:end]


def render(pno, rect, name, out):
    rect = pymupdf.Rect(rect) & DOC[pno - 1].rect
    DOC[pno - 1].get_pixmap(dpi=DPI, clip=rect).save(os.path.join(out, name))


def figure_crop(pno, it):
    page = DOC[pno - 1]
    cap = pymupdf.Rect(it.caption["bbox"])
    band = pymupdf.Rect(max(cap.x0 - 12, 36), it.top - 2, min(cap.x1 + 12, 576), cap.y0 - 0.5)
    parts = [pymupdf.Rect(b["bbox"]) for b in it.labels]
    for im in page.get_image_info():
        r = pymupdf.Rect(im["bbox"])
        if r.intersects(band):
            parts.append(r & band)
    for d in page.get_drawings():
        r = pymupdf.Rect(d["rect"])
        if r.intersects(band) and (r & band).get_area() > 0:
            parts.append(r & band)
    crop = pymupdf.Rect(cap)
    for r in parts:
        crop |= r
    return (crop + (-4, -4, 4, 4)) & page.rect


def build(ch, out):
    i = [k for k, o in enumerate(CHMAP) if o["number"] == ch][0]
    title = CHMAP[i].get("title_outline") or CHMAP[i]["title"]
    seq = chapter_seq(i, INDEX_PAGE - 1)
    for d in ("book", "tables", "images"):
        os.makedirs(os.path.join(out, d), exist_ok=True)
    for d in ("book", "tables", "images"):
        for old in os.listdir(os.path.join(out, d)):
            if old.startswith(f"ch{ch}_"):
                os.remove(os.path.join(out, d, old))

    notes = []          # things the reader must know (also in verify json)
    table_reports = []
    used_names = set()

    def uniq(name):
        base, ext = os.path.splitext(name)
        n, k = name, 2
        while n in used_names:
            n = f"{base}_{k}{ext}"; k += 1
        used_names.add(n)
        return n

    def float_md(it, printed, pno):
        lab = it.label
        if it.kind == "table":
            md, rep = auto_table.build(pno, it)
            img = uniq(f"images/ch{ch}_p{pno:04d}_table{lab}.png")
            render(pno, pymupdf.Rect(it.rect) + (-4, -4, 4, 4), img, out)
            fn = uniq(f"tables/ch{ch}_table{lab}.md")
            ok = rep["status"] == "ruled" and rep["missing_words"] == 0 and rep["extra_words"] == 0
            rep.update({"file": fn, "image": img, "verified": ok})
            table_reports.append(rep)
            head = (f"<!-- TABLE {lab}, printed p. {printed} (PDF p. {pno}). Grid built automatically from the "
                    f"printed rules ({rep['status']}); word check: {rep['missing_words']} missing, "
                    f"{rep['extra_words']} extra. Picture: {img} -->\n\n")
            open(os.path.join(out, fn), "w", encoding="utf-8", newline="\n").write(head + md + "\n")
            chk = (f"\n\nCheck (added): this table's grid was made automatically from the printed page. Its words "
                   f"match the PDF, but a row or column split can still be wrong: confirm a cell in the picture {img} before quoting it.")
            if not ok:
                chk = (f"\n\nCheck (added): this table's layout was made automatically and did NOT pass its check "
                       f"({rep['status']}; {rep['missing_words']} words missing, {rep['extra_words']} extra). "
                       f"Read every cell in the picture {img} before using it.")
                notes.append(f"TABLE {lab} (p. {printed}) not verified: {rep['status']}, "
                             f"missing {rep['missing_words']} {rep['missing_sample']}, extra {rep['extra_words']} {rep['extra_sample']}")
            return (f"<!-- float -->\n[p. {printed}]\n\n![picture of TABLE {lab}](../{img})\n\n{md}{chk}\n<!-- /float -->")
        cap = None
        for g in merged_lines(it.caption):
            t = span_md(g["spans"])
            cap = t if cap is None else join(cap, t, [], "caption")
        cap = re.sub(r"\s+", " ", cap).strip()
        img = uniq(f"images/ch{ch}_p{pno:04d}_fig{lab}.png")
        render(pno, figure_crop(pno, it), img, out)
        return (f"<!-- float -->\n[p. {printed}]\n\n![FIGURE {lab}](../{img})\n\n{cap}\n\n"
                f"Description (added): none written. Open the picture to see the figure.\n<!-- /float -->")

    # ---- walk items -> markdown (same logic as assemble.py)
    out_chunks, pending, joins = [], [], []
    para = None
    in_refs = False
    title_parts, number = [], None
    cur_page = None
    col_left = {}
    title_done = False
    prev_head = None

    def flush_para():
        nonlocal para
        if para is not None:
            out_chunks.append(para.strip())
            para = None

    def boundary():
        flush_para()
        while pending:
            out_chunks.append(pending.pop(0))

    for pno, printed, it in seq:
        page_mark = f"[p. {printed}]"
        if it.kind in ("figure", "table"):
            pending.append(float_md(it, printed, pno))
            continue
        b = it.blocks[0]
        if it.kind == "unclaimed":
            boundary()
            txt = " ".join(span_md(g["spans"]).strip() for g in merged_lines(b))
            notes.append(f"p. {printed}: text outside the normal layout kept as its own paragraph: {txt[:60]!r}")
            out_chunks.append(f"Check (added): the next paragraph is printed outside the normal text columns "
                              f"(for example inside a picture or a box) on p. {printed}; its place in the reading order is not certain.")
            out_chunks.append(txt)
            continue
        colkey = (pno, (it.rect.x0 + it.rect.x1) / 2 < 306)
        if colkey not in col_left:
            xs = [g["x0"] for p2, _, it2 in seq if p2 == pno and it2.kind == "body"
                  and ((it2.rect.x0 + it2.rect.x1) / 2 < 306) == colkey[1]
                  for g in merged_lines(it2.blocks[0])]
            col_left[colkey] = min(xs)
        left = col_left[colkey]
        for g in merged_lines(b):
            kind, nhead = kind_of_line(g)
            if kind == "decor":
                continue
            if kind == "title" and not title_done:
                txt = span_md(g["spans"]).strip()
                if any(s["size"] > 20 for s in g["spans"]):
                    number = txt
                else:
                    title_parts.append(txt)
                continue
            if not title_done:
                out_chunks.append(f"# {number} {' '.join(title_parts)}\n\n{page_mark}")
                cur_page = printed
                title_done = True
                if kind == "h_plain":
                    out_chunks.append(span_md(g["spans"]).strip())
                    continue
            if kind == "title":
                # display type after the chapter opening (e.g. a part or section title)
                boundary()
                out_chunks.append(f"## {span_md(g['spans']).strip()}")
                notes.append(f"p. {printed}: display-type line after the chapter opening kept as a heading: {span_md(g['spans']).strip()[:60]!r}")
                continue
            new_page = printed != cur_page
            cur_page = printed
            if kind in ("h1", "h2", "h_plain") and prev_head and prev_head[0] == kind and prev_head[1] is b \
                    and para is None and out_chunks and out_chunks[-1] is prev_head[2]:
                merged = out_chunks[-1].split("\n")[0] + " " + span_md(g["spans"]).strip()
                rest_lines = out_chunks[-1][len(out_chunks[-1].split("\n")[0]):]
                out_chunks[-1] = merged + rest_lines
                prev_head = (kind, b, out_chunks[-1])
                continue
            if kind in ("h1", "h2", "h_plain", "runin"):
                boundary()
                tail = f"\n\n{page_mark}" if new_page else ""
                if kind == "h1":
                    in_refs = False
                    out_chunks.append(f"## {span_md(g['spans']).strip()}{tail}")
                    prev_head = (kind, b, out_chunks[-1])
                elif kind in ("h2", "h_plain"):
                    h = span_md(g["spans"]).strip()
                    in_refs = h.upper() == "FURTHER READING"
                    out_chunks.append(f"### {h}{tail}")
                    prev_head = (kind, b, out_chunks[-1])
                else:
                    in_refs = False
                    hs = [s for s in g["spans"] if s["text"].strip()][:nhead]
                    rest = g["spans"][g["spans"].index(hs[-1]) + 1:]
                    out_chunks.append(f"#### {span_md(hs).strip()}{tail}")
                    para = span_md(rest).lstrip()
                continue
            prev_head = None
            txt = span_md(g["spans"])
            indented = g["x0"] > left + 5
            starts_new = (not indented) if in_refs else indented
            if para is None or starts_new:
                boundary()
                para = (page_mark + " " if new_page else "") + txt.lstrip()
            elif new_page:
                pr = para.rstrip(" ")
                if pr.endswith("\u00ad"):
                    first, _, rest_txt = txt.lstrip().partition(" ")
                    joins.append(f"p{pno}\tSOFT-HYPHEN (page break)\t{pr[-25:]!r} + {txt[:25]!r}")
                    para = pr[:-1] + first + f" {page_mark} " + rest_txt
                else:
                    para = join(para, f"{page_mark} " + txt.lstrip(), joins, f"p{pno} (page break)")
            else:
                para = join(para, txt, joins, f"p{pno}")
    boundary()
    if not title_done:
        raise RuntimeError("chapter opening not found in the text")

    # ---- split into topic files at level-1 headings (##)
    files, cur = [], []
    for chunk in out_chunks:
        if cur and chunk.startswith("## "):
            files.append(cur); cur = []
        cur.append(chunk)
    files.append(cur)
    if len(files) > 1 and len("\n".join(files[0])) < 3000:
        files[1] = files[0] + files[1]; files.pop(0)
    last = None
    for chunks in files:
        if last and not re.search(r"\[p\. [^\]]+\]", chunks[0]):
            chunks[0] = chunks[0] + f"\n\n[p. {last}]"
        for c in chunks:
            for m in re.findall(r"\[p\. ([^\]]+)\]", c):
                last = m
    written = []
    for n, chunks in enumerate(files, 1):
        h = next((c for c in chunks if c.startswith("## ")), chunks[0])
        name = re.sub(r"^\[p\. [^\]]+\] ", "", h.split("\n")[0]).lstrip("# ").strip()
        slug = re.sub(r"[^a-z0-9]+", "-", re.sub(r"<[^>]+>", "", name).lower()).strip("-")[:60] or "text"
        fn = f"ch{ch}_{n:02d}_{slug}.md"
        head = (f"<!-- Harrison's Principles of Internal Medicine, 22nd ed. Chapter {ch}: {title}. "
                f"Part {n} of {len(files)}. Book text only (see CLAUDE_INSTRUCTIONS.md). -->\n")
        if n > 1:
            head += f"<!-- continues from {written[-1]} -->\n"
        open(os.path.join(out, "book", fn), "w", encoding="utf-8", newline="\n").write(head + "\n" + "\n\n".join(chunks) + "\n")
        written.append(fn)

    # ---- check: book = PDF
    md = "\n".join(open(os.path.join(out, "book", f), encoding="utf-8").read() for f in written)
    pdf_all, pdf_body = [], []
    for p, _, it in seq:
        if it.kind in ("body", "unclaimed"):
            w = block_words(it.blocks[0]); pdf_all += w; pdf_body += w
        elif it.kind == "figure":
            pdf_all += block_words(it.caption)
        elif it.kind == "table":
            for b in it.blocks:
                pdf_all += block_words(b)
    bk_all, bk_body = book_words2(md, True), book_words2(md, False)
    A, B = collections.Counter(pdf_all), collections.Counter(bk_all)
    sm = difflib.SequenceMatcher(a=pdf_body, b=bk_body, autojunk=False)
    diffs = [(op, pdf_body[i1:i2][:12], bk_body[j1:j2][:12]) for op, i1, i2, j1, j2 in sm.get_opcodes() if op != "equal"]
    only_pdf, only_book = dict(A - B), dict(B - A)
    pages = sorted({p for p, _, _ in seq})
    thin = [p for p in pages if len(DOC[p - 1].get_text("text").strip()) < 200]
    res = {"chapter": ch, "title": title, "pdf_pages": [pages[0], pages[-1]],
           "printed_pages": [label(pages[0]), label(pages[-1])], "files": written,
           "words_pdf": len(pdf_all), "words_book": len(bk_all),
           "words_only_in_pdf": only_pdf, "words_only_in_book": only_book,
           "running_text_order_diffs": diffs[:40], "n_order_diffs": len(diffs),
           "tables": table_reports, "notes": notes, "joins": len(joins),
           "pages_with_little_text": thin,
           "text_check": "PASS" if (A == B and not diffs) else "FAIL",
           "tables_all_verified": all(t["verified"] for t in table_reports)}
    os.makedirs(os.path.join(out, "tools", "verify"), exist_ok=True)
    json.dump(res, open(os.path.join(out, "tools", "verify", f"ch{ch}.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    return res


def book_words2(md, keep_floats):
    if not keep_floats:
        md = re.sub(r"<!-- float -->.*?<!-- /float -->", " ", md, flags=re.S)
    md = re.sub(r"<!--.*?-->", " ", md, flags=re.S)
    out = []
    for ln in md.split("\n"):
        s = ln.strip()
        if s.startswith(("Description (added):", "Check (added):", "![")):
            continue
        if re.match(r"^\|(\s*-+\s*\|)+$", s):
            continue
        s = re.sub(r"\[p\. [^\]]+\]", " ", s)
        s = re.sub(r"^#+ ", "", s)
        s = s.replace("<br>", " ").replace("**", "")
        s = re.sub(r"</?su[pb]>", "", s)
        s = s.replace("\\|", "\u0000").replace("|", " ").replace("\u0000", "|")
        out += [w for w in WS.split(s) if w]
    return out


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    try:
        import ctypes
        ctypes.windll.kernel32.SetPriorityClass(ctypes.windll.kernel32.GetCurrentProcess(), 0x4000)  # below normal
    except Exception:
        pass
    args = sys.argv[1:]
    out = ROOT
    if "--out" in args:
        k = args.index("--out"); out = args[k + 1]; del args[k:k + 2]
    if args == ["--all"]:
        chs = [o["number"] for o in CHMAP if o["number"] not in PILOT]
    else:
        chs = args
    summary_f = os.path.join(out, "tools", "build_summary.jsonl")
    os.makedirs(os.path.dirname(summary_f), exist_ok=True)
    for ch in chs:
        if os.path.exists(os.path.join(ROOT, "tools", "STOP")):
            print("STOP file found - paused before chapter", ch); return
        t0 = time.time()
        try:
            r = build(ch, out)
            line = {"chapter": ch, "text_check": r["text_check"], "words": r["words_pdf"],
                    "only_pdf": sum(r["words_only_in_pdf"].values()), "only_book": sum(r["words_only_in_book"].values()),
                    "order_diffs": r["n_order_diffs"], "tables": len(r["tables"]),
                    "tables_unverified": sum(1 for t in r["tables"] if not t["verified"]),
                    "notes": len(r["notes"]), "secs": round(time.time() - t0, 1)}
        except Exception as e:
            line = {"chapter": ch, "text_check": "ERROR", "error": f"{type(e).__name__}: {e}",
                    "trace": traceback.format_exc()[-600:]}
        print(json.dumps(line, ensure_ascii=False), flush=True)
        with open(summary_f, "a", encoding="utf-8") as f:
            f.write(json.dumps(line, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    main()
