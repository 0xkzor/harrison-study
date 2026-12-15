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
from assemble import merged_lines, span_md, join
from assemble import kind_of_line as _kind_pilot


def kind_of_line(g):
    """As assemble.kind_of_line, but a tiny mark (superscript/subscript, e.g. the "*"
    after an author's name) does not turn a heading-only line into heading + text."""
    # headings in bold ITALIC type (names of germs, genes, families) are headings like the others
    # (2026-12-15, found on p. 1162: 87 of them had stayed plain text)
    sp0 = next((s for s in g["spans"] if s["text"].strip() and not s["font"].startswith("ZapfDingbats")), None)
    if sp0 and sp0["font"].startswith("ArnoPro-BoldItalic") and sp0["size"] >= 7:
        g = dict(g, spans=[dict(s, font="ArnoPro-BoldCaption") if s["font"].startswith("ArnoPro-BoldItalic") and s["size"] >= 7 else s for s in g["spans"]])
    # a heading that starts with a Greek letter in the Symbol face ("beta THALASSEMIA") takes the type of the words after it
    if sp0 and sp0["font"].startswith("Symbol"):
        nx = next((s for s in g["spans"] if s["text"].strip() and not s["font"].startswith(("Symbol", "ZapfDingbats")) and s["size"] >= 0.75 * sp0["size"]), None)
        i0 = g["spans"].index(sp0)
        if nx and nx["font"].startswith(("ArnoPro-Bold", "UniversLTStd-Bold")) and (nx["size"] < 9 or nx["size"] >= 9.4) and g["spans"].index(nx) <= i0 + 2 \
                and (sp0["font"].startswith("SymbolBold") or sp0["size"] >= 10):
            g = dict(g, spans=[dict(s, font=nx["font"], size=nx["size"]) if s["font"].startswith("Symbol") and i < g["spans"].index(nx) else s for i, s in enumerate(g["spans"])])
    k, n = _kind_pilot(g)
    if k == "text":
        # headings set in the table face (Univers) inside boxed sections
        f = [s for s in g["spans"] if s["text"].strip() and not s["font"].startswith("ZapfDingbats")]
        if f and f[0]["font"].startswith("Univers") and f[0]["size"] >= 9.4:
            uni = []
            for s in f:
                if not s["font"].startswith("Univers"):
                    break
                uni.append(s)
            if len(uni) == len(f):
                return "h_plain", None
            nxt = f[len(uni)]
            raw_before = "".join(s["text"] for s in g["spans"][:g["spans"].index(nxt)])   # incl. space-only pieces
            if raw_before.rstrip(" ").endswith("\u2003") or nxt["text"].startswith("\u2003"):
                return "runin", len(uni)
    if k == "runin":
        f = [s for s in g["spans"] if s["text"].strip() and not s["font"].startswith("ZapfDingbats")]
        head = [s for s in f if s["font"].startswith("ArnoPro-BoldCaption")]
        rest = [s for s in f if not s["font"].startswith("ArnoPro-BoldCaption")]
        hs = max(s["size"] for s in head) if head else 0
        if not head:
            return k, n
        if all(s["size"] < 0.75 * hs for s in rest):
            return "h_plain", None
        # a Greek letter or mark set in the Symbol face inside the heading (NF-\u03baB, \u03b11-, "Derivatives*")
        # belongs to the heading when it is bold or more heading type follows it
        pre = 0; two = False
        for i, s in enumerate(f):
            # "Pain • FREQUENCY  text": two headings on one line, the second in smaller type, belong to the heading line (2026-12-15)
            if s["text"].strip() == "\u2022" and i + 1 < len(f) and f[i + 1]["font"].startswith(("ArnoPro-Bold", "SymbolBold")):
                two = True; continue
            if two and s["font"].startswith(("ArnoPro-Bold", "SymbolBold")):
                pre = i + 1; continue
            if s["font"].startswith("ArnoPro-Bold") and (s["size"] >= 0.75 * hs or     # heading type, incl. bold italic names
                    any(t["font"].startswith("ArnoPro-Bold") and t["size"] >= 0.75 * hs for t in f[i + 1:i + 2])):  # or a small index (the 1 of α1) inside it
                pre = i + 1
            elif s["font"].startswith("Symbol") and ("Bold" in s["font"] or
                    any(t["font"].startswith("ArnoPro-BoldCaption") for t in f[i + 1:i + 2])):
                pre = i + 1
            else:
                break
        if pre == len(f):
            return "h_plain", None
        if pre > n:
            return k, pre
    return k, n
from verify import block_words
import auto_table

CFG = json.load(open(os.path.join(ROOT, "tools", "config.json"), encoding="utf-8"))
DOC = pymupdf.open(CFG["pdf"])
CHMAP = json.load(open(os.path.join(ROOT, "tools", "chapmap.json"), encoding="utf-8"))["chapters"]
WS = re.compile(r"[\s\u2002\u2003\u2009\xa0\u202f]+")
DPI = 200
PILOT = {"102"}
# figure descriptions written by hand while checking against the page images (pilot: Ch. 102)
HAND = json.load(open(os.path.join(ROOT, "tools", "chapters.json"), encoding="utf-8"))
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


def lkey(block, g):
    return (id(block), round(g["base"], 2))


def is_display(g):
    """Display type: the chapter-title face (GaramondPremr) or banner-size
    heading type (part banners, 14.5 pt and up; real headings are 12.3 pt)."""
    sp = [x for x in g["spans"] if x["text"].strip() and not x["font"].startswith("ZapfDingbats")]
    if not sp:
        return False
    if all(x["font"].startswith("GaramondPremr") for x in sp):
        return True
    return all(x["font"].startswith("ArnoPro") for x in sp) and max(x["size"] for x in sp) >= 14.5


def goes_on(line):
    """A heading line whose heading continues on the next line: a broken word, or the second heading after a "\u2022"
    (checked on all such lines in the book: when another heading line follows at once, it is always the rest)."""
    line = line.rstrip(" ")
    return line.endswith(("\u00ad", "-", "\u2010", "\u2011", "/", "\u2013", "\u2014")) or "\u2022" in line


def tail_size(g):
    """Type size of a heading line; after a "\u2022" the second, smaller heading is the one that goes on (2026-12-15)."""
    sp = [x for x in g["spans"] if x["text"].strip()]
    for k in range(len(sp) - 1, -1, -1):
        if sp[k]["text"].strip().endswith("\u2022"):
            sp = sp[k + 1:] or sp
            break
    return max(x["size"] for x in sp)


def display_text(g):
    """Text of a display-type line; a space is put where two printed pieces
    stand apart with no space character between them."""
    out, prev = "", None
    for s in g["spans"]:
        if s["font"].startswith("ZapfDingbats"):
            continue
        t = s["text"].replace("\n", "")
        if prev is not None and out and not out[-1].isspace() and t[:1] and not t[0].isspace() \
                and s["bbox"][0] - prev["bbox"][2] > 0.15 * max(s["size"], prev["size"]):
            out += " "
        out += t
        prev = s
    return re.sub(r"\s+", " ", out.replace("\u2002", " ").replace("\xa0", " ")).strip()


def is_foot(it):
    """A footnote printed at the foot of a column (small type, starts with a star or a number): it stands in
    the middle of a running sentence, so it is kept out of the text and given after the paragraph (2026-12-15)."""
    if it.kind != "body" or it.rect.y1 < 735:
        return False
    sp = [s for l in it.blocks[0]["lines"] for s in l["spans"] if s["text"].strip()]
    return bool(sp) and max(s["size"] for s in sp) < 9.2 and re.match(r"[*\u2217\d]", sp[0]["text"].strip()) is not None


def pdf_stream(seq, skip_display):
    """Words of the running text of the chapter in the PDF, in reading order.
    Lines are joined like a reader would: a soft hyphen at a line end joins the
    word (also across columns and pages); a hard hyphen/dash/slash at a line
    end inside a block joins without space."""
    txt = ""
    prev_small = False
    foots = [x for x in seq if is_foot(x[2])]
    fid = {id(x[2]) for x in foots}
    seq = [x for x in seq if id(x[2]) not in fid] + ([] if skip_display else foots)
    for _, _, it in seq:
        if it.kind not in ("body", "unclaimed"):
            continue
        first = True
        for g in merged_lines(it.blocks[0]):
            if is_display(g):
                if skip_display:
                    continue
                t = display_text(g)
            else:
                t = "".join(x["text"] for x in g["spans"] if not x["font"].startswith("ZapfDingbats"))
            if not t.strip():
                continue
            r = txt.rstrip(" ")
            if r.endswith("\u00ad"):
                txt = r[:-1] + t.lstrip(" ")
            elif r.endswith(("-", "\u2010", "\u2011", "\u2013", "\u2014", "/")) and not prev_small:
                txt = r + t.lstrip(" ")
            else:
                # a raised/lowered dash at a line end is a charge sign (Cl<sup>–</sup>), not a hyphen: the
                # book keeps the space after it, as printed (rule found on Ch. 56, 2026-12-15)
                txt = txt + " " + t
            sp_ = [x for x in g["spans"] if x["text"].strip() and not x["font"].startswith("ZapfDingbats")]
            main_ = max((x["size"] for x in sp_), default=0)
            prev_small = bool(sp_) and sp_[-1]["size"] < 0.75 * main_
            first = False
    return [w.replace("\u00ad", "") for w in WS.split(txt) if w.replace("\u00ad", "")]


def render(pno, rect, name, out):
    rect = pymupdf.Rect(rect) & DOC[pno - 1].rect
    DOC[pno - 1].get_pixmap(dpi=DPI, clip=rect).save(os.path.join(out, name))


def figure_crop(pno, it):
    page = DOC[pno - 1]
    cap = pymupdf.Rect(it.caption["bbox"])
    band = pymupdf.Rect(max(cap.x0 - 12, 36), it.top - 2, min(cap.x1 + 12, 576), cap.y0 - 0.5)
    # same rule as the pilot (figures.py): figure labels + every placement of an embedded image
    # + vector drawings inside the band above the caption; the caption itself is text in the book
    parts = [pymupdf.Rect(b["bbox"]) for b in it.labels]
    for info in page.get_images(full=True):
        for r in page.get_image_rects(info[0]):
            r = pymupdf.Rect([round(v, 1) for v in r])   # rounded like the manifest the pilot used
            if r.intersects(band):
                parts.append(r & band)
    for d in page.get_drawings():
        r = pymupdf.Rect(d["rect"])
        if r.intersects(band) and (r & band).get_area() > 0:
            parts.append(r & band)
    if not parts:
        parts = [band]
    crop = pymupdf.Rect(parts[0])
    for r in parts[1:]:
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
            tr = pymupdf.Rect(it.rect)
            if lab == "253-2":      # drawings inside this table reach further right than its words
                tr.x1 = 558
            render(pno, tr + (-4, -4, 4, 4), img, out)
            fn = uniq(f"tables/ch{ch}_table{lab}.md")
            # second check: the table's words, joined like the text, against its own printed blocks
            pdfw = norm_words(w for b in it.blocks for w in block_words(b))
            mdw = norm_words(book_words2(md, True))
            rep["block_check_missing"] = dict(pdfw - mdw)
            rep["block_check_extra"] = dict(mdw - pdfw)
            ok = rep["status"] == "ruled" and rep["missing_words"] == 0 and rep["extra_words"] == 0 \
                and pdfw == mdw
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
                             f"missing {rep['missing_words']} {rep['missing_sample']}, extra {rep['extra_words']} {rep['extra_sample']}, "
                             f"block check missing {list(rep['block_check_missing'])[:6]} extra {list(rep['block_check_extra'])[:6]}")
            tag = "float" if ok else "float flagged"
            return (f"<!-- {tag} -->\n[p. {printed}]\n\n![picture of TABLE {lab}](../{img})\n\n{md}{chk}\n<!-- /float -->")
        cap = None
        for g in merged_lines(it.caption):
            t = span_md(g["spans"])
            cap = t if cap is None else join(cap, t, [], "caption")
        cap = re.sub(r"\s+", " ", cap).strip()
        img = uniq(f"images/ch{ch}_p{pno:04d}_fig{lab}.png")
        render(pno, figure_crop(pno, it), img, out)
        desc = HAND.get(ch, {}).get("figures", {}).get(f"{lab}@{pno}", {}).get("description")
        desc = desc or "none written. Open the picture to see the figure."
        return (f"<!-- float -->\n[p. {printed}]\n\n![FIGURE {lab}](../{img})\n\n{cap}\n\n"
                f"Description (added): {desc}\n<!-- /float -->")

    # ---- chapter number + title: the big number and the title lines printed beside it
    o = CHMAP[i]
    title_keys, number, title_lines = set(), None, []
    for pno, printed, it in seq:
        if pno != o["pdf_page"] or it.kind != "body":
            continue
        for g in merged_lines(it.blocks[0]):
            if kind_of_line(g)[0] != "title":
                continue
            s0 = [x for x in g["spans"] if x["text"].strip()][0]
            if s0["size"] > 20 and s0["text"].strip() == o["number"]:
                number = o["number"]; nb = s0["bbox"]; title_keys.add(lkey(it.blocks[0], g))
                # the title may share the number's line (same baseline): keep the rest of that line
                rest = [x for x in g["spans"][g["spans"].index(s0) + 1:] if 13 <= x["size"] <= 20]
                if "".join(x["text"] for x in rest).strip():
                    title_lines.append((rest[0]["bbox"][1], rest[0]["bbox"][0],
                                        " ".join("".join(x["text"] for x in rest).split())))
    if number is None:
        raise RuntimeError("chapter number not found on its opening page")
    for pno, printed, it in seq:
        if pno != o["pdf_page"] or it.kind != "body":
            continue
        for g in merged_lines(it.blocks[0]):
            if kind_of_line(g)[0] != "title":
                continue
            s0 = [x for x in g["spans"] if x["text"].strip()][0]
            if 13 <= s0["size"] <= 20 and nb[0] < s0["bbox"][0] < nb[2] + 40 and nb[1] - 25 < s0["bbox"][1] < nb[3] + 80:
                title_lines.append((s0["bbox"][1], s0["bbox"][0], display_text(g)))
                title_keys.add(lkey(it.blocks[0], g))
    title_parts = [t for _, _, t in sorted(title_lines)]

    # ---- walk items -> markdown (same logic as assemble.py)
    out_chunks, pending, joins = [], [], []
    rot_words = []
    para = None
    in_refs = False
    cur_page = None
    col_left = {}
    title_done = False
    prev_head = None
    lp = None           # geometry of the text line before: (page, column, x from the column's left, y, reaches the right edge)
    item = None         # x (from the column's left) of the bullet/number of the list item being read
    col_right = {}

    def flush_para():
        nonlocal para
        if para is not None:
            out_chunks.append(para.strip())
            para = None

    def boundary():
        flush_para()
        while pending:
            out_chunks.append(pending.pop(0))

    def aside(chunk):
        """a part-title tab or sideways text: inside a running paragraph it waits for the end of the paragraph,
        as figures do (2026-12-15: it had cut the sentence in two)"""
        (out_chunks if para is None and not pending else pending).append(chunk)

    for pno, printed, it in seq:
        page_mark = f"[p. {printed}]"
        if it.kind in ("figure", "table"):
            pending.append(float_md(it, printed, pno))
            continue
        b = it.blocks[0]
        if is_foot(it):
            ft = None
            for g in merged_lines(b):
                t = span_md(g["spans"])
                ft = t.lstrip() if ft is None else join(ft, t, joins, f"p{pno} (footnote)")
            pending.append(f"<!-- float -->\n<!-- added: footnote printed at the foot of p. {printed} -->\n[p. {printed}]\n\n{ft.strip()}\n<!-- /float -->")
            notes.append(f"p. {printed}: footnote moved behind its paragraph: {ft.strip()[:60]!r}")
            continue
        if it.kind == "rotated":
            img = uniq(f"images/ch{ch}_p{pno:04d}_sideways.png")
            render(pno, pymupdf.Rect(it.rect) + (-6, -6, 6, 6), img, out)
            parts = []
            for rb in it.blocks:
                t = None
                # sideways lines: keep the PDF's own span order (sorting by x is wrong when turned)
                for ln in rb["lines"]:
                    sp = [dict(s, text=s["text"].replace("\n", "")) for s in ln["spans"]]
                    sp = [s for s in sp if s["text"] != ""]
                    if not sp:
                        continue
                    x = span_md(sp)
                    t = x.lstrip() if t is None else join(t, x, joins, f"p{pno} (sideways)")
                if t and t.strip():
                    parts.append(t.strip())
            notes.append(f"p. {printed}: text printed sideways (rotated table/box), {len(parts)} pieces; picture {img}")
            aside(f"<!-- float -->\n[p. {printed}]\n\n![picture of the sideways text on p. {printed}](../{img})\n\n"
                              f"Check (added): the text below is printed sideways on p. {printed} (a rotated table or box). It is given "
                              f"piece by piece, so the rows and columns are lost; read it in the picture {img}.\n\n"
                              + "\n\n".join(parts) + "\n<!-- /float -->")
            for rb in it.blocks:
                rot_words.extend(block_words(rb))
            continue
        if it.kind == "unclaimed":
            boundary()
            txt = None
            for g in merged_lines(b):
                t = span_md(g["spans"])
                txt = t.lstrip() if txt is None else join(txt, t, joins, f"p{pno} (outside text)")
            txt = (txt or "").strip()
            notes.append(f"p. {printed}: text outside the normal layout kept as its own paragraph: {txt[:60]!r}")
            if not (out_chunks and out_chunks[-1].startswith("<!-- outside -->")):
                out_chunks.append(f"Check (added): the paragraphs from here to the next heading or page marker sit outside the "
                                  f"normal text columns on p. {printed} (for example in a box or a picture); their place in the reading order is not certain.")
            out_chunks.append("<!-- outside -->" + txt)
            continue
        colkey = (pno, (it.rect.x0 + it.rect.x1) / 2 < 306)
        if colkey not in col_left:
            xs = [g["x0"] for p2, _, it2 in seq if p2 == pno and it2.kind == "body"
                  and ((it2.rect.x0 + it2.rect.x1) / 2 < 306) == colkey[1]
                  for g in merged_lines(it2.blocks[0])]
            col_left[colkey] = min(xs)
        left = col_left[colkey]
        tl = [g2["x0"] for g2 in merged_lines(b) if kind_of_line(g2)[0] == "text"]
        if len(tl) >= 3:
            left = min(tl)
        if colkey not in col_right:
            col_right[colkey] = max(max(s["bbox"][2] for s in g["spans"]) for p2, _, it2 in seq if p2 == pno and it2.kind == "body"
                                    and ((it2.rect.x0 + it2.rect.x1) / 2 < 306) == colkey[1] for g in merged_lines(it2.blocks[0]))
        glines = merged_lines(b)
        for gi, g in enumerate(glines):
            kind, nhead = kind_of_line(g)
            if kind == "decor":
                continue
            if kind == "title" and lkey(b, g) in title_keys:
                continue
            if is_display(g):
                kind = "title"
            if not title_done:
                out_chunks.append(f"# {number} {' '.join(title_parts)}\n\n{page_mark}")
                if not title_parts:
                    notes.append("chapter title lines not found beside the number")
                cur_page = printed
                title_done = True
                if kind == "h_plain":
                    out_chunks.append(span_md(g["spans"]).strip())
                    continue
            if kind == "title":
                # other display type on the page (e.g. a part or section label): own paragraph, marked
                dt = display_text(g)
                aside(f"<!-- float -->\n<!-- added: printed in display type outside the running text (p. {printed}) -->\n{dt}\n<!-- /float -->")
                notes.append(f"p. {printed}: display-type text kept as its own paragraph: {dt[:60]!r}")
                continue
            new_page = printed != cur_page
            cur_page = printed
            wraps = bool(prev_head) and para is None and bool(out_chunks) and out_chunks[-1] is prev_head[2] and \
                goes_on(out_chunks[-1].split("\n")[0])
            if kind in ("h1", "h2", "h_plain") and prev_head and para is None and out_chunks and out_chunks[-1] is prev_head[2] \
                    and ((prev_head[0] == kind and prev_head[1] is b) or
                         (wraps and prev_head[0] in ("h1", "h2", "h_plain") and (abs(prev_head[3] - tail_size(g)) < 0.3 or out_chunks[-1].split("\n")[0].rstrip(" ").endswith("\u2022")))):
                merged = join(out_chunks[-1].split("\n")[0], " " + span_md(g["spans"]).strip(), joins, f"p{pno} (heading)")
                rest_lines = out_chunks[-1][len(out_chunks[-1].split("\n")[0]):]
                out_chunks[-1] = merged + rest_lines
                prev_head = (kind, b, out_chunks[-1], tail_size(g))
                continue
            if kind == "runin" and prev_head and prev_head[0] in ("h2", "h_plain") \
                    and para is None and out_chunks and out_chunks[-1] is prev_head[2]:
                first_line = out_chunks[-1].split("\n")[0]
                hs_now = [s for s in g["spans"] if s["text"].strip()][:nhead]
                if goes_on(first_line) and \
                        (abs(prev_head[3] - max(s["size"] for s in hs_now)) < 0.3 or first_line.rstrip(" ").endswith("\u2022")):
                    rest = g["spans"][g["spans"].index(hs_now[-1]) + 1:]
                    head_raw, rest_raw = span_md(g["spans"][:g["spans"].index(hs_now[-1]) + 1]), span_md(rest)
                    m = re.match(r"[)\]]+[.,;:]?|[.,;:]", rest_raw)
                    if m and not head_raw.endswith(" "):
                        head_raw, rest_raw = head_raw + m.group(0), rest_raw[m.end():]
                    head_txt = join(re.sub(r"^#+ ", "", first_line), head_raw.strip(), joins, f"p{pno} (heading)")
                    out_chunks[-1] = f"#### {head_txt}" + out_chunks[-1][len(first_line):]
                    para = rest_raw.lstrip()
                    prev_head = None
                    continue
            if kind in ("h1", "h2", "h_plain", "runin") and para is not None and para.rstrip(" ").endswith("\u00ad") \
                    and not new_page:
                # a word broken with a soft hyphen always continues: the next line is not a new heading
                para = join(para, span_md(g["spans"]), joins, f"p{pno} (soft hyphen before heading type)")
                prev_head = None
                continue
            if kind in ("h1", "h2", "h_plain", "runin"):
                item = None
                lp = (colkey[0], colkey[1], g["x0"] - col_left[colkey], g["base"],
                      max(s["bbox"][2] for s in g["spans"]) > col_right[colkey] - 45) if kind == "runin" else None
                boundary()
                tail = f"\n\n{page_mark}" if new_page else ""
                if kind == "h1":
                    in_refs = False
                    out_chunks.append(f"## {span_md(g['spans']).strip()}{tail}")
                    prev_head = (kind, b, out_chunks[-1], tail_size(g))
                elif kind in ("h2", "h_plain"):
                    h = span_md(g["spans"]).strip()
                    # the reference list keeps its own subheadings (e.g. one per disease)
                    in_refs = in_refs or h.upper() == "FURTHER READING"
                    out_chunks.append(f"### {h}{tail}")
                    prev_head = (kind, b, out_chunks[-1], tail_size(g))
                else:
                    in_refs = False
                    hs = [s for s in g["spans"] if s["text"].strip()][:nhead]
                    rest = g["spans"][g["spans"].index(hs[-1]) + 1:]
                    head_raw, rest_raw = span_md(g["spans"][:g["spans"].index(hs[-1]) + 1]), span_md(rest)   # keep space-only pieces inside the heading
                    # closing punctuation printed in body type right after the head, e.g. "(See Chap. 29" + ")"
                    m = re.match(r"[)\]]+[.,;:]?|[.,;:]", rest_raw)
                    if m and not head_raw.endswith(" "):
                        head_raw, rest_raw = head_raw + m.group(0), rest_raw[m.end():]
                    out_chunks.append(f"#### {head_raw.strip()}{tail}")
                    para = rest_raw.lstrip()
                continue
            prev_head = None
            txt = span_md(g["spans"])
            indented = g["x0"] > left + 5
            starts_new = (not indented) if in_refs else indented
            # lists: a bullet or number starts an item, lines at the hanging indent go on with it (found 2026-12-15:
            # every wrapped line of a list item had become its own paragraph)
            rx, gy = g["x0"] - col_left[colkey], g["base"]
            full = max(s["bbox"][2] for s in g["spans"] if s["text"].strip() or len(g["spans"]) == 1) > col_right[colkey] - 45
            if not in_refs:
                raw = "".join(s["text"] for s in g["spans"]).lstrip()
                marker = raw.startswith("\u2022") or re.match(r"(?:\(?\d{1,2}[.)]|\(?[A-Za-z][.)])\s*\t|\d[\u2013+]?\s*=\s", raw) is not None
                size = max(s["size"] for s in g["spans"])
                same = lp is not None and lp[:2] == colkey
                near = same and 0 < gy - lp[3] < 1.35 * size
                ended = para is None or re.search(r"[.?!:;\u201d)]\W*(?:</sup>)?\s*$", para) is not None
                fresh = re.match(r"(?:<[^>]+>)?[A-Z0-9\u201c(]", raw) is not None
                if marker:
                    starts_new, item = True, rx
                elif item is not None and para is not None:
                    if rx > item + 5:
                        if near:
                            starts_new = (not lp[4]) and fresh and ended
                        elif same:
                            starts_new, item = ended, (item if not ended else None)      # extra space: the list is over
                        else:                       # next column or page: an item goes on when the line below is indented as well
                            nl = glines[gi + 1] if gi + 1 < len(glines) else None
                            hang = nl is not None and abs(nl["x0"] - g["x0"]) < 1
                            starts_new = ended and not hang
                            item = item if not starts_new else None
                    else:
                        starts_new = ended if (same and lp[2] > rx + 5) else indented
                        item = None
                elif starts_new and para is not None and near and abs(rx - lp[2]) < 1 and lp[4]:
                    starts_new = False              # an indented block of full lines (text beside a small picture, a quotation)
            lp = (colkey[0], colkey[1], rx, gy, full)
            if starts_new and para is not None:
                # an unfinished sentence followed by a small letter always goes on (2026-12-15)
                raw_ = "".join(s["text"] for s in g["spans"]).lstrip()
                if re.match(r"[a-z]", raw_) and not re.match(r"(?:[a-z][.)]|(?:de|del|della|van|von|da|di|la|le|el|al|ten|ter)\b)", raw_) \
                        and not re.search(r"[.?!:;\u201d]\W*(?:</sup>)?\s*$", para):
                    starts_new = False
                # a small raised/lowered sign or a closing sign never opens a paragraph: "[HCO3" + "-]" stands on one printed line (2026-12-15)
                t_ = txt.lstrip()
                if t_.startswith("<sub>") or (re.match(r"<sup>|[),;:\]%\u201d\u2019]|\.[a-z]", t_)
                        and not re.search(r"[.?!:;\u201d]\W*(?:</sup>)?\s*$", para)):
                    starts_new = False
            if para is not None and para.rstrip(" ").endswith(("\u00ad", "-", "\u2010", "\u2011", "/", "\u2013", "\u2014")):
                starts_new = False      # a word broken at the line end (soft or hard hyphen) continues on the next line
            if para is None or starts_new:
                boundary()
                para = (page_mark + " " if new_page else "") + txt.lstrip()
            elif new_page:
                pr = para.rstrip(" ")
                if pr.endswith("\u00ad"):
                    first, _, rest_txt = txt.lstrip().partition(" ")
                    joins.append(f"p{pno}\tSOFT-HYPHEN (page break)\t{pr[-25:]!r} + {txt[:25]!r}")
                    para = pr[:-1] + first + f" {page_mark} " + rest_txt
                elif pr.endswith(("-", "\u2010", "\u2011", "\u2013", "\u2014", "/")):
                    # a word joined by a hard hyphen/dash/slash across the page turn: keep the whole word
                    # together and put the marker after it, as for soft hyphens (rule found on Ch. 78/155/360, 2026-12-15)
                    first, _, rest_txt = txt.lstrip().partition(" ")
                    joins.append(f"p{pno}\tHARD-END (page break)\t{pr[-25:]!r} + {txt[:25]!r}")
                    para = pr + first + f" {page_mark}" + (f" {rest_txt}" if rest_txt else "")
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
    pdf_all, pdf_body = pdf_stream(seq, False), pdf_stream(seq, True)
    flagged = {(t["pdf_page"], t["label"]) for t in table_reports if not t["verified"]}
    pdf_all += rot_words
    pdf_ver = list(pdf_all)
    for p, _, it in seq:
        if it.kind == "figure":
            pdf_all += block_words(it.caption); pdf_ver += block_words(it.caption)
        elif it.kind == "table":
            for b in it.blocks:
                pdf_all += block_words(b)
                if (p, it.label) not in flagged:
                    pdf_ver += block_words(b)
    bk_all, bk_body, bk_ver = book_words2(md, True), book_words2(md, False), book_words2(md, "verified")
    A, B = collections.Counter(pdf_all), collections.Counter(bk_all)
    sm = difflib.SequenceMatcher(a=pdf_body, b=bk_body, autojunk=False)
    diffs = [(op, pdf_body[i1:i2][:12], bk_body[j1:j2][:12]) for op, i1, i2, j1, j2 in sm.get_opcodes() if op != "equal"]
    only_pdf, only_book = dict(A - B), dict(B - A)
    pages = sorted({p for p, _, _ in seq})
    # words of every page of this chapter, for the per-page check (stages.pagecheck)
    page_words = {}
    for pg in pages:
        its = [x for x in seq if x[0] == pg]
        w = pdf_stream(its, False)
        for _, _, it in its:
            if it.kind == "figure":
                w += block_words(it.caption)
            elif it.kind in ("table", "rotated"):
                for b in it.blocks:
                    w += block_words(b)
        page_words[str(pg)] = w
    thin = [p for p in pages if len(DOC[p - 1].get_text("text").strip()) < 200]
    res = {"chapter": ch, "title": title, "pdf_pages": [pages[0], pages[-1]],
           "printed_pages": [label(pages[0]), label(pages[-1])], "files": written,
           "words_pdf": len(pdf_all), "words_book": len(bk_all),
           "words_only_in_pdf": only_pdf, "words_only_in_book": only_book,
           "running_text_order_diffs": diffs[:40], "n_order_diffs": len(diffs),
           "tables": table_reports, "notes": notes, "joins": len(joins),
           "pages_with_little_text": thin,
           # running text + captions + every table that passed its own checks, word for word
           "text_check": "PASS" if (norm_words(pdf_ver) == norm_words(bk_ver) and not diffs) else "FAIL",
           "all_words_equal_incl_flagged_tables": A == B,
           "tables_all_verified": all(t["verified"] for t in table_reports),
           "pdf_page_words": page_words}
    os.makedirs(os.path.join(out, "tools", "verify"), exist_ok=True)
    json.dump(res, open(os.path.join(out, "tools", "verify", f"ch{ch}.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    return res


def norm_words(ws):
    """Words split after hyphens/dashes/slashes (a line-end hyphen is joined
    without a space, so compare the pieces); soft hyphens removed."""
    out = collections.Counter()
    for w in ws:
        w = w.replace("\u00ad", "")
        w = re.sub(r"(?<=\S)\u2014", " \u2014", w)   # an em dash after a run-in heading: the book starts a new paragraph there
        for p in re.sub(r"([-\u2010\u2011\u2013\u2014/])(?=\S)", r"\1 ", w).split():
            out[p] += 1
    return out


def book_words2(md, keep_floats):
    if keep_floats == "verified":
        md = re.sub(r"<!-- float flagged -->.*?<!-- /float -->", " ", md, flags=re.S)
    if not keep_floats:
        md = re.sub(r"<!-- float( flagged)? -->.*?<!-- /float -->", " ", md, flags=re.S)
        md = "\n".join(l for l in md.split("\n") if not l.startswith("# "))   # chapter number + title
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
        out += [w.replace("\u00ad", "") for w in WS.split(s) if w.replace("\u00ad", "")]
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
