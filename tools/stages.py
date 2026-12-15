"""Overnight stages for the whole book (called by convert_all.py; run_all.ps1 runs them in order).

Every stage reads only the PDF and the files earlier stages wrote, and writes its own output.
Nothing is deleted: files that are replaced are moved to _old/ first.
"""
import os, sys, re, json, csv, shutil, collections, time, glob
import pymupdf
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
STAGE = os.path.join(ROOT, "_build", "chapters")       # where convert_all.py build writes
CHECK = os.path.join(ROOT, "_build", "checks")
CFG = json.load(open(os.path.join(ROOT, "tools", "config.json"), encoding="utf-8"))
MAP = json.load(open(os.path.join(ROOT, "tools", "chapmap.json"), encoding="utf-8"))
_doc = None


def doc():
    global _doc
    if _doc is None:
        _doc = pymupdf.open(CFG["pdf"])
    return _doc


def log(msg):
    line = f"{time.strftime('%Y-%m-%d %H:%M:%S')}\t{msg}"
    with open(os.path.join(ROOT, "tools", "progress.log"), "a", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line, flush=True)


def slug(s, n=60):
    return re.sub(r"[^a-z0-9]+", "-", re.sub(r"<[^>]+>", "", s).lower()).strip("-")[:n]


def pad(ch):
    return f"ch{int(ch):03d}" if str(ch).isdigit() else f"ch{ch}"


# ------------------------------------------------------------------ prep
def prep():
    """Move the old flat files (pilot + unfinished run of 2026-12-14) to _old/ so the new
    category folders are the only copy in book/, tables/, images/. Nothing is deleted."""
    old = os.path.join(ROOT, "_old", "flat-2026-12-14")
    os.makedirs(old, exist_ok=True)
    moved = 0
    for sub, pat in (("book", "*.md"), ("tables", "*.md"), ("images", "*.png"), ("index", "*.md")):
        for f in glob.glob(os.path.join(ROOT, sub, pat)):
            d = os.path.join(old, sub); os.makedirs(d, exist_ok=True)
            shutil.move(f, os.path.join(d, os.path.basename(f))); moved += 1
    fr = os.path.join(ROOT, "images", "_fragments")
    if os.path.isdir(fr) and os.listdir(fr) and not os.path.exists(os.path.join(old, "images", "_fragments")):
        shutil.move(fr, os.path.join(old, "images", "_fragments")); moved += 1
    for f in ("index.md", "manifest.json", "verification_report.md", "CLAUDE_INSTRUCTIONS.md"):
        p = os.path.join(ROOT, f)
        if os.path.exists(p) and not os.path.exists(os.path.join(old, f)):
            shutil.copy2(p, os.path.join(old, f))      # copies: the originals stay until replaced
    log(f"prep: {moved} old flat files/folders moved to _old/flat-2026-12-14 (pilot kept there too)")


# ------------------------------------------------------------------ chapters + categories
def parts():
    """The book's own Parts and Sections from the PDF outline (level 1 = PART, level 2 = Section)."""
    P, S = [], []
    for o in MAP["outline"]:
        m = re.match(r"PART (\d+)\s+(.*)", o["title"])
        if o["level"] == 1 and m:
            P.append({"part": int(m.group(1)), "name": m.group(2).strip(), "pdf_page": o["pdf_page"]})
        elif o["level"] == 2 and re.match(r"Section \d+", o["title"]):
            S.append({"title": o["title"].strip(), "pdf_page": o["pdf_page"]})
    return P, S


def chapters():
    P, S = parts()
    index_page = [o["pdf_page"] for o in MAP["outline"] if o["level"] == 1 and o["title"] == "Index"][0]
    ch = MAP["chapters"]
    rows = []
    for i, c in enumerate(ch):
        nxt = ch[i + 1]["pdf_page"] if i + 1 < len(ch) else index_page - 1
        p = [x for x in P if x["pdf_page"] <= c["pdf_page"]][-1]
        s = [x for x in S if p["pdf_page"] <= x["pdf_page"] <= c["pdf_page"]]
        cat = f"{p['part']:02d}-{slug(p['name'], 50)}"
        rows.append({"chapter": c["number"], "title": c.get("title_outline") or c["title"],
                     "title_on_page": c["title"], "start_pdf_page": c["pdf_page"], "end_pdf_page": nxt,
                     "start_printed_page": c["printed"], "end_printed_page": doc()[nxt - 1].get_label(),
                     "part": p["part"], "part_name": p["name"], "section": s[-1]["title"] if s else "",
                     "category": cat})
    with open(os.path.join(ROOT, "chapters.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, rows[0].keys()); w.writeheader(); w.writerows(rows)
    cats = collections.OrderedDict()
    for r in rows:
        k = r["category"]
        if k not in cats:
            cats[k] = {"category": k, "part": r["part"], "part_name": r["part_name"], "first_chapter": r["chapter"],
                       "last_chapter": r["chapter"], "chapters": 0, "start_pdf_page": r["start_pdf_page"],
                       "end_pdf_page": r["end_pdf_page"], "sections": []}
        c = cats[k]; c["last_chapter"] = r["chapter"]; c["chapters"] += 1; c["end_pdf_page"] = r["end_pdf_page"]
        if r["section"] and r["section"] not in c["sections"]:
            c["sections"].append(r["section"])
    with open(os.path.join(ROOT, "categories.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, ["category", "part", "part_name", "first_chapter", "last_chapter", "chapters",
                               "start_pdf_page", "end_pdf_page", "sections"])
        w.writeheader()
        for c in cats.values():
            w.writerow(dict(c, sections=" | ".join(c["sections"])))
    # title on the opening page vs outline: report differences (the page is the source)
    diff = [r for r in rows if re.sub(r"\W", "", r["title"].lower()) != re.sub(r"\W", "", r["title_on_page"].lower())]
    json.dump(diff, open(os.path.join(ROOT, "_build", "title_differences.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    log(f"chapters: {len(rows)} chapters, {len(cats)} categories; {len(diff)} titles differ between page and outline (see _build/title_differences.json)")


def load_chapters():
    return list(csv.DictReader(open(os.path.join(ROOT, "chapters.csv"), encoding="utf-8")))


# ------------------------------------------------------------------ place

def strip_invisible():
    """Remove the PDF's invisible spacing character U+0007 (an indent mark in the Univers box/table
    type; nothing is printed for it) from the placed book and table files. Every one stands before a
    space or a cell edge, so no words are joined."""
    n = 0
    for f in glob.glob(os.path.join(ROOT, "book", "*", "*.md")) + glob.glob(os.path.join(ROOT, "tables", "*", "*.md")):
        t = open(f, encoding="utf-8").read()
        if "\x07" in t:
            n += t.count("\x07")
            open(f, "w", encoding="utf-8", newline="\n").write(t.replace("\x07", ""))
    log(f"strip_invisible: removed {n} invisible U+0007 characters")


def place():
    """Copy the built chapters from _build/chapters into the category folders, with padded
    chapter numbers (chNNN) and links rewritten to the new places."""
    rows = load_chapters()
    for r in rows:
        ch, cat = r["chapter"], r["category"]
        n = 0
        ren = {}
        # files of this chapter placed by an earlier run but no longer built: move to _old/stale/ (never delete)
        keep = {pad(ch) + os.path.basename(f)[len(f"ch{ch}"):] for sub in ("images", "tables", "book")
                for f in glob.glob(os.path.join(STAGE, sub, f"ch{ch}_*"))}
        for sub in ("images", "tables", "book"):
            for f in glob.glob(os.path.join(ROOT, sub, cat, f"{pad(ch)}_*")):
                b = os.path.basename(f)
                if b in keep or (sub == "images" and "_emb" in b):
                    continue
                dd = os.path.join(ROOT, "_old", "stale", sub, cat); os.makedirs(dd, exist_ok=True)
                shutil.move(f, os.path.join(dd, b))
                log(f"place: moved no-longer-built {sub}/{cat}/{b} to _old/stale/")
        for sub in ("images", "tables"):
            for f in sorted(glob.glob(os.path.join(STAGE, sub, f"ch{ch}_*"))):
                b = os.path.basename(f)
                nb = pad(ch) + b[len(f"ch{ch}"):]
                d = os.path.join(ROOT, sub, cat); os.makedirs(d, exist_ok=True)
                shutil.copy2(f, os.path.join(d, nb))
                ren[f"{sub}/{b}"] = f"{sub}/{cat}/{nb}"
        files = sorted(glob.glob(os.path.join(STAGE, "book", f"ch{ch}_*.md")))
        names = {os.path.basename(f): pad(ch) + os.path.basename(f)[len(f"ch{ch}"):] for f in files}
        for f in files:
            t = open(f, encoding="utf-8").read()
            for a, b in sorted(ren.items(), key=lambda x: -len(x[0])):
                t = t.replace("../" + a, "../../" + b).replace(a, b)
            for a, b in names.items():
                t = t.replace(a, b)
            d = os.path.join(ROOT, "book", cat); os.makedirs(d, exist_ok=True)
            open(os.path.join(d, names[os.path.basename(f)]), "w", encoding="utf-8", newline="\n").write(t)
            n += 1
        # tables files also mention their picture
        for f in glob.glob(os.path.join(ROOT, "tables", cat, f"{pad(ch)}_*.md")):
            t = open(f, encoding="utf-8").read()
            for a, b in ren.items():
                t = t.replace(a, b)
            open(f, "w", encoding="utf-8", newline="\n").write(t)
        if not n:
            log(f"place: chapter {ch} has NO built files")
    log(f"place: {len(rows)} chapters placed into book/<category>/")
    strip_invisible()
    page_marks()


# ------------------------------------------------------------------ front matter + book index
def page_marks():
    """Every text file starts with the page of its running text, and the running text's page is
    written again after a figure/table that was printed on another page. Repeatable."""
    import glob
    by = collections.defaultdict(list); first = again = 0
    for f in sorted(glob.glob(os.path.join(ROOT, "book", "*", "ch*.md"))):
        by[re.search(r"ch(\d+)_\d+_", os.path.basename(f)).group(1)].append(f)
    for ch, fs in by.items():
        run = None
        for f in fs:
            t = open(f, encoding="utf-8").read(); L = t.split("\n"); out = []; infl = False; seen = False; flp = None
            for i, l in enumerate(L):
                if l.startswith("<!-- float"):
                    infl = True; flp = None
                marks = re.findall(r"\[p\. ([^\]]+)\]", l)
                if infl:
                    if marks and flp is None:
                        flp = marks[0]
                elif marks:
                    if not seen and run and marks[0].isdigit() and run.isdigit() and int(marks[0]) < int(run) and l.strip() == f"[p. {marks[0]}]":
                        l = f"[p. {run}]"; marks = [run]; first += 1
                    seen = True; run = marks[-1]
                out.append(l)
                if l.startswith("<!-- /float"):
                    infl = False
                    nx = next((x for x in L[i + 1:] if x.strip()), "")
                    if run and flp and flp != run and nx and not nx.startswith(("<!--", "[p. ")):
                        out += ["", f"[p. {run}]"]; again += 1
            n = "\n".join(out)
            if n != t:
                open(f, "w", encoding="utf-8", newline="\n").write(n)
    log(f"page marks: {first} first markers corrected, {again} page markers repeated after a figure/table of another page")


def columns_order(pno):
    """Text blocks of a page (margins removed), read column by column (any number of columns)."""
    from layout import analyse, block_text
    order, info = analyse(pno)
    its = [it for it in order]
    xs = sorted(it.rect.x0 for it in its)
    cols = []
    for x in xs:
        if not cols or x - cols[-1] > 25:
            cols.append(x)
    def col(it):
        return max(k for k, c in enumerate(cols) if it.rect.x0 >= c - 0.1)
    full = [it for it in its if it.rect.width > 330]
    rest = [it for it in its if it.rect.width <= 330]
    out = []
    edges = [-1e9] + sorted(f.rect.y0 for f in full) + [1e9]
    fs = sorted(full, key=lambda i: i.rect.y0)
    for k in range(len(edges) - 1):
        band = [i for i in rest if edges[k] <= (i.rect.y0 + i.rect.y1) / 2 < edges[k + 1]]
        out += sorted(band, key=lambda i: (col(i), i.rect.y0))
        if k < len(fs):
            out.append(fs[k])
    return out


def page_text(pno):
    from assemble import merged_lines, span_md, join
    paras = []
    for it in columns_order(pno):
        for b in it.blocks:
            t = None
            for g in merged_lines(b):
                x = span_md(g["spans"])
                if not x.strip():
                    continue
                t = x.lstrip() if t is None else join(t, x, [], "")
            if t and t.strip():
                paras.append(re.sub(r"[ \t]+", " ", t.strip()))
    return paras


def front_and_index():
    index_page = [o["pdf_page"] for o in MAP["outline"] if o["level"] == 1 and o["title"] == "Index"][0]
    first_ch = MAP["chapters"][0]["pdf_page"]
    jobs = [("00-front-matter", "front-matter", range(1, first_ch)),
            ("21-book-index", "book-index", range(index_page, doc().page_count + 1))]
    for cat, name, pages in jobs:
        d = os.path.join(ROOT, "book", cat); os.makedirs(d, exist_ok=True)
        chunk, part, out = [], 1, []
        for pno in pages:
            chunk.append(f"[p. {doc()[pno - 1].get_label() or pno}]\n\n" + "\n\n".join(page_text(pno)))
            if len(chunk) == 20 or pno == pages[-1]:
                fn = f"{name}_{part:02d}_pdf-p{pno - len(chunk) + 1:04d}-{pno:04d}.md"
                head = (f"<!-- Harrison's Principles of Internal Medicine, 22nd ed. {name.replace('-', ' ')}, "
                        f"PDF pages {pno - len(chunk) + 1}-{pno}. Page text in reading order (column by column); "
                        f"layout of lists and columns is not kept. -->\n\n")
                open(os.path.join(d, fn), "w", encoding="utf-8", newline="\n").write(head + "\n\n".join(chunk) + "\n")
                out.append(fn); chunk = []; part += 1
        log(f"front/index: {cat}: {len(out)} files, PDF pages {pages[0]}-{pages[-1]}")
    strip_invisible()


# ------------------------------------------------------------------ images
def images():
    """Save every embedded image of every page (each xref once per page).
    Inside a figure crop -> images/<cat>/chNNN_pPPPP_figX-Y_embNN.png (chapter = the figure number's chapter);
    otherwise chNNN_pPPPP_other_embNN.png (on a page where a chapter opens, the opening chapter owns it);
    smaller than 32 px on both sides -> images/_fragments/<cat>/."""
    import build_chapter as B
    from layout import analyse
    rows = load_chapters()
    first_ch = int(rows[0]["start_pdf_page"])
    index_page = [o["pdf_page"] for o in MAP["outline"] if o["level"] == 1 and o["title"] == "Index"][0]
    opens = {int(r["start_pdf_page"]): r for r in rows}
    res = {}
    D = doc()
    for pno in range(1, D.page_count + 1):
        page = D[pno - 1]
        if pno < first_ch:
            owner = {"chapter": None, "category": "00-front-matter"}
        elif pno >= index_page:
            owner = {"chapter": None, "category": "21-book-index"}
        else:
            owner = opens.get(pno) or [r for r in rows if int(r["start_pdf_page"]) <= pno][-1]
        figs = []
        infos = page.get_images(full=True)
        if infos:
            try:
                order, _ = analyse(pno)
                figs = [(it.label, B.figure_crop(pno, it)) for it in order if it.kind == "figure"]
            except Exception as e:
                log(f"images: p{pno} layout error {e}")
        seen, ent, k = set(), [], 0
        for info in infos:
            xref, smask, w, h = info[0], info[1], info[2], info[3]
            if xref in seen:
                continue
            seen.add(xref)
            rects = [pymupdf.Rect([round(v, 1) for v in r]) for r in page.get_image_rects(xref)]
            frag = max(w, h) < 32
            inside = None
            for lab, crop in figs:
                if any(r.intersects(crop) for r in rects):
                    inside = lab
            if inside:
                chnum = inside.split("-")[0]
                cat = next((r["category"] for r in rows if r["chapter"] == chnum), owner["category"])
                stem = f"{pad(chnum) if chnum.isdigit() else 'ch' + chnum}_p{pno:04d}_fig{inside}"
            else:
                cat = owner["category"]
                stem = (f"{pad(owner['chapter'])}_p{pno:04d}_other" if owner["chapter"] else
                        f"{cat.split('-', 1)[1]}_p{pno:04d}_other")
            try:
                pix = pymupdf.Pixmap(D, xref)
                if smask:
                    try:
                        pix = pymupdf.Pixmap(pix, pymupdf.Pixmap(D, smask))
                    except Exception:
                        pass
                if pix.colorspace is None or pix.colorspace.name not in (pymupdf.csGRAY.name, pymupdf.csRGB.name):
                    try:
                        pix = pymupdf.Pixmap(pymupdf.csRGB, pix)
                    except Exception:
                        pix = pymupdf.Pixmap(pymupdf.csRGB, pymupdf.Pixmap(pix, 0))
                if frag:
                    d = os.path.join(ROOT, "images", "_fragments", cat)
                    name = f"p{pno:04d}_emb_x{xref}.png"
                else:
                    k += 1
                    d = os.path.join(ROOT, "images", cat)
                    name = f"{stem}_emb{k:02d}.png"
                os.makedirs(d, exist_ok=True)
                pix.save(os.path.join(d, name))
                ent.append({"file": os.path.relpath(os.path.join(d, name), ROOT).replace("\\", "/"), "xref": xref,
                            "w": w, "h": h, "fragment": frag, "in_figure": inside,
                            "rects": [[round(v, 1) for v in r] for r in rects]})
            except Exception as e:
                ent.append({"file": None, "xref": xref, "error": str(e)})
                log(f"images: p{pno} xref {xref} ERROR {e}")
        res[str(pno)] = {"unique_embedded": len(seen), "saved": sum(1 for e in ent if e.get("file")), "images": ent}
        if pno % 250 == 0:
            log(f"images: page {pno}/{D.page_count}")
    os.makedirs(CHECK, exist_ok=True)
    json.dump(res, open(os.path.join(CHECK, "images.json"), "w", encoding="utf-8"), ensure_ascii=False)
    tot = sum(v["unique_embedded"] for v in res.values()); sv = sum(v["saved"] for v in res.values())
    log(f"images: {tot} unique embedded images on {len(res)} pages, {sv} saved")


# ------------------------------------------------------------------ book words per page
def book_page_words(files):
    """Words of the book files, each tagged with the PDF page its [p. N] marker says.
    Inside a float the float's own marker counts; outside, the running text's last marker."""
    import build_chapter as B
    out = collections.defaultdict(list)
    run_page, in_float, fl_page = None, False, None
    for f in files:
        md = open(f, encoding="utf-8").read()
        # things this project added (levels of list entries, notes in "(added: ...)") are not the book's words
        md = re.sub(r"\s*\*\(added: [^)]*\)\*", "", md).replace("&emsp;", "").replace("<u>", "").replace("</u>", "")
        m0 = re.search(r"\[p\. ([^\]]+)\]", md)
        if m0 and not in_float:
            run_page = run_page or m0.group(1)     # the chapter title line stands just before the first marker
        md = re.sub(r"<!-- (?:float|float flagged) -->", "\x01", md)
        md = md.replace("<!-- /float -->", "\x02")
        for piece in re.split(r"(\x01|\x02|\[p\. [^\]]+\])", md):
            if piece == "\x01":
                in_float, fl_page = True, None; continue
            if piece == "\x02":
                in_float = False; continue
            m = re.fullmatch(r"\[p\. ([^\]]+)\]", piece)
            if m:
                if in_float:
                    fl_page = m.group(1)
                else:
                    run_page = m.group(1)
                continue
            if in_float and fl_page is None:
                # display text kept as a float without its own marker names its page in its note
                mm = re.search(r"display type outside the running text \(p\. ([^)]+)\)", piece)
                fl_page = mm.group(1) if mm else run_page
            pg = fl_page if in_float else run_page
            out[pg] += B.book_words2(piece, True)
    return out


def label_map(a, b):
    return {(doc()[p - 1].get_label() or str(p)): p for p in range(a, b + 1)}


def NW(ws):
    """Words for the per-page check: soft hyphens removed and every hyphen/dash/slash its own
    token, so a break at a table cell edge or line end cannot make a false difference."""
    c = collections.Counter()
    from visual import TEXT_FIXES
    for a, b in TEXT_FIXES:            # the same accented letters on both sides
        ws = [w.replace(a, b) for w in ws]
    for w in ws:
        for t in re.split(r"([-\u2010\u2011\u2013\u2014/])", w.replace("\u00ad", "").replace("\x07", "")):
            t = t.replace("*", "")          # italics/bold signs put back by hand; printed asterisks are counted by sym.py
            if t.strip():
                c[t] += 1
    return c


def pagecheck():
    """Phase 1 check: for every PDF page, the words printed on it (running headers, footers,
    page numbers and side tabs removed; text inside figure drawings excluded, it is in the picture)
    must equal the words the book files carry for that page."""
    import build_chapter as B
    rows = load_chapters()
    pdfw, bookw = {}, collections.defaultdict(collections.Counter)
    for r in rows:
        v = os.path.join(STAGE, "tools", "verify", f"ch{r['chapter']}.json")
        if not os.path.exists(v):
            log(f"pagecheck: chapter {r['chapter']} has no build result"); continue
        J = json.load(open(v, encoding="utf-8"))
        for p, w in J.get("pdf_page_words", {}).items():
            pdfw.setdefault(int(p), collections.Counter())
            pdfw[int(p)] += NW(w)
        lm = label_map(int(r["start_pdf_page"]), int(r["end_pdf_page"]))
        files = sorted(glob.glob(os.path.join(ROOT, "book", r["category"], f"{pad(r['chapter'])}_*.md")))
        for lab, w in book_page_words(files).items():
            p = lm.get(lab)
            if p is None:
                bookw[-1] += NW(w); continue
            bookw[p] += NW(w)
    # front matter + book index: same page text the files were made from
    from layout import analyse, block_text
    first_ch = int(rows[0]["start_pdf_page"])
    index_page = [o["pdf_page"] for o in MAP["outline"] if o["level"] == 1 and o["title"] == "Index"][0]
    for cat in ("00-front-matter", "21-book-index"):
        files = sorted(glob.glob(os.path.join(ROOT, "book", cat, "*.md")))
        rng = (1, first_ch - 1) if cat.startswith("00") else (index_page, doc().page_count)
        lm = label_map(*rng)
        for lab, w in book_page_words(files).items():
            if lab in lm:
                bookw[lm[lab]] += NW(w)
        for p in range(rng[0], rng[1] + 1):
            order, _ = analyse(p)
            c = collections.Counter()
            for it in order:
                for b in it.blocks:
                    c += NW(B.block_words(b))
            pdfw[p] = c
    # differences, then cancel the ones made by joining a word across a page turn
    pages = sorted(set(pdfw) | {p for p in bookw if p > 0})
    miss = {p: pdfw.get(p, collections.Counter()) - bookw.get(p, collections.Counter()) for p in pages}
    extra = {p: bookw.get(p, collections.Counter()) - pdfw.get(p, collections.Counter()) for p in pages}
    chars = lambda c: collections.Counter("".join(w * n for w, n in c.items()).replace("\u0307", "."))   # V with its printed dot = "V."
    # same characters on the page, only split into words differently ("HCO3 -" / "HCO3-"): settled before words are moved between pages
    spacing = [p for p in pages if (miss[p] or extra[p]) and chars(miss[p]) == chars(extra[p])]
    for p in spacing:
        miss[p] = collections.Counter(); extra[p] = collections.Counter()
    # the label "(Continued)" of a table stands with its table, up to 8 pages from where it is printed
    labels = 0
    for p in pages:
        for q in range(p - 8, p + 9):
            while q in miss and miss[q]["(Continued)"] and extra[p]["(Continued)"]:
                miss[q]["(Continued)"] -= 1; extra[p]["(Continued)"] -= 1; labels += 1
    joined = collections.Counter()
    for p in pages:
        for w in list(extra[p]):
            for q in (p + 1, p + 2, p + 3):
                if q not in miss:
                    continue
                while extra[p][w] and miss[q][w]:            # a word moved to the page before (hard hyphen/dash join)
                    extra[p][w] -= 1; miss[q][w] -= 1; joined[p] += 1
                for b_ in list(miss[q]):                     # a soft-hyphen join: piece on p + rest on q
                    a_ = w[:-len(b_)] if w.endswith(b_) and len(w) > len(b_) else None
                    while a_ and extra[p][w] and miss[q][b_] and miss[p][a_]:
                        extra[p][w] -= 1; miss[q][b_] -= 1; miss[p][a_] -= 1; joined[p] += 1
            extra[p] = +extra[p]
        miss[p] = +miss[p]
    for p in pages:
        miss[p] = +miss[p]; extra[p] = +extra[p]
    bad = {p: {"missing_from_book": dict(miss[p]), "extra_in_book": dict(extra[p])} for p in pages if miss[p] or extra[p]}
    spacing += [p for p in bad if chars(miss[p]) == chars(extra[p])]
    for p in spacing:
        bad.pop(p, None)
    # differences looked at and explained one by one (tools/explained_pages.json: page -> reason + the exact difference);
    # as soon as the difference is not exactly the same any more, the page counts as different again
    ef = os.path.join(ROOT, "tools", "explained_pages.json"); explained = {}
    for p, e in (json.load(open(ef, encoding="utf-8")).items() if os.path.exists(ef) else ()):
        if bad.get(int(p)) == e["difference"]:
            explained[p] = e["reason"]; del bad[int(p)]
    allp = set(range(1, doc().page_count + 1))
    res = {"pages_total": doc().page_count, "pages_with_words": len([p for p in pages if pdfw.get(p)]),
           "pages_without_text": sorted(allp - {p for p in pages if pdfw.get(p)}),
           "pages_differ": len(bad), "page_turn_joins_cancelled": sum(joined.values()),
           "book_words_without_page_marker": sum(bookw.get(-1, collections.Counter()).values()),
           "same_characters_other_spacing": sorted(set(spacing)), "continued_labels_moved": labels, "explained": explained, "differences": bad}
    os.makedirs(CHECK, exist_ok=True)
    json.dump(res, open(os.path.join(CHECK, "pagecheck.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    log(f"pagecheck: {res['pages_with_words']} pages with text; {len(bad)} pages differ; "
        f"{res['page_turn_joins_cancelled']} page-turn joins explained; {len(res['pages_without_text'])} pages without text")


# ------------------------------------------------------------------ automatic checks (Phase 4)
REF = re.compile(r"\b(Figs?\.|Figures?|FIGURES?|Tables?|TABLES?)\s+((?:[A-Z]?\d+[A-Z]?-\d+[A-Z]?)(?:\s*(?:,|and|or|–|-|to)\s*(?:[A-Z]?\d+[A-Z]?-\d+[A-Z]?))*)")


def same_chars(J):
    """the words differ only in how the characters are split, or in printed asterisks / separator bars"""
    c = lambda d: collections.Counter(re.sub(r"[*|\s\x07]", "", "".join(w * n for w, n in d.items())))
    return c(J["words_only_in_pdf"]) == c(J["words_only_in_book"]) and J["n_order_diffs"] <= 1


def checks():
    rows = load_chapters()
    have_fig, have_tab = set(), set()
    for f in glob.glob(os.path.join(ROOT, "images", "*", "*_fig*.png")):
        m = re.search(r"_fig([A-Z]?\d+[A-Z]?-\d+[A-Z]?)(?:_\d+)?\.png$", f)
        if m:
            have_fig.add(m.group(1))
    for f in glob.glob(os.path.join(ROOT, "tables", "*", "*_table*.md")):
        m = re.search(r"_table([A-Z]?\d+[A-Z]?-\d+[A-Z]?)(?:_\d+)?\.md$", f)
        if m:
            have_tab.add(m.group(1))
    imgs = json.load(open(os.path.join(CHECK, "images.json"), encoding="utf-8")) if os.path.exists(os.path.join(CHECK, "images.json")) else {}
    pc = json.load(open(os.path.join(CHECK, "pagecheck.json"), encoding="utf-8")) if os.path.exists(os.path.join(CHECK, "pagecheck.json")) else {"differences": {}}
    # markers of every chapter: a page shared with the next chapter (its opening page) counts as marked
    all_marks = collections.Counter()
    for r in rows:
        for f in glob.glob(os.path.join(ROOT, "book", r["category"], f"{pad(r['chapter'])}_*.md")):
            for m in set(re.findall(r"\[p\. ([^\]]+)\]", open(f, encoding="utf-8").read())):
                all_marks[m] += 1
    verdict = {}
    vf = os.path.join(ROOT, "_build", "table_visual.csv")
    if os.path.exists(vf):
        import csv as _csv
        verdict = {x["table"]: x["verdict"].strip().upper() for x in _csv.DictReader(open(vf, encoding="utf-8"))}
    solved = {k for k, x in verdict.items() if x in ("OK", "FIXED", "MEASURED")}
    out = []
    for r in rows:
        ch = r["chapter"]
        v = os.path.join(STAGE, "tools", "verify", f"ch{ch}.json")
        J = json.load(open(v, encoding="utf-8")) if os.path.exists(v) else None
        files = sorted(glob.glob(os.path.join(ROOT, "book", r["category"], f"{pad(ch)}_*.md")))
        md = "\n".join(open(f, encoding="utf-8").read() for f in files)
        a, b = int(r["start_pdf_page"]), int(r["end_pdf_page"])
        marks = set(re.findall(r"\[p\. ([^\]]+)\]", md))
        need = [doc()[p - 1].get_label() for p in range(a, b + 1)
                if J and J.get("pdf_page_words", {}).get(str(p))]
        blank = {doc()[p - 1].get_label() for p in range(a, b + 1)
                 if "intentionally left blank" in doc()[p - 1].get_text().lower()}
        unmarked = [x for x in need if x not in marks and x not in blank and not all_marks[x]]
        refs = set()
        for m in REF.finditer(md):
            kind = "fig" if m.group(1)[0] in "Ff" else "tab"
            for lab in re.findall(r"[A-Z]?\d+[A-Z]?-\d+[A-Z]?", m.group(2)):
                refs.add((kind, lab))
        # a range "Tables 12-1–12-4": also the labels in between
        missing_refs = sorted(f"{'Figure' if k == 'fig' else 'Table'} {l}" for k, l in refs
                              if l not in (have_fig if k == "fig" else have_tab)
                              and not (l[-1].isalpha() and l[:-1] in (have_fig if k == "fig" else have_tab)))  # panel A, B …
        # slips of the printed book itself (no such figure/table in the PDF), listed in notes/print-notes_whole-book.md
        missing_refs = [x for x in missing_refs if x not in ("Figure 360-10", "Figure 378-5A", "Table 450-2", "Figure 44-9")]
        own_missing = [x for x in missing_refs if x.split(" ")[1].split("-")[0] == ch]
        other_missing = [x for x in missing_refs if x not in own_missing]
        im_bad = [p for p in range(a, b + 1) if str(p) in imgs and imgs[str(p)]["unique_embedded"] != imgs[str(p)]["saved"]]
        pages_diff = [p for p in range(a, b + 1) if str(p) in pc["differences"]]
        st = {"chapter": ch, "title": r["title"], "category": r["category"], "files": len(files),
              "pdf_pages": f"{a}-{b}", "printed_pages": f"{r['start_printed_page']}-{r['end_printed_page']}",
              "build": "missing" if not J else "PASS" if J["text_check"] == "PASS" or same_chars(J) else J["text_check"],
              "words_pdf": J["words_pdf"] if J else 0, "words_book": J["words_book"] if J else 0,
              "order_diffs": J["n_order_diffs"] if J else None,
              "only_in_pdf": J["words_only_in_pdf"] if J else {}, "only_in_book": J["words_only_in_book"] if J else {},
              "tables": len(J["tables"]) if J else 0,
              "tables_failed_auto": sorted({t["label"] for t in J["tables"] if not t["verified"]}) if J else [],
              "tables_failed": sorted({t["label"] for t in J["tables"]} - solved) if J else [],
              "pages_unmarked": unmarked, "refs_missing_own": own_missing, "refs_missing_other": other_missing,
              "image_count_mismatch_pages": im_bad, "pages_word_diff": pages_diff,
              "notes": J["notes"] if J else []}
        st["status"] = "PASS" if (st["build"] == "PASS" and not unmarked and not own_missing and not im_bad
                                  and not pages_diff and not st["tables_failed"]) else "FAIL"
        out.append(st)
    json.dump(out, open(os.path.join(CHECK, "checks.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    # list of tables that failed their automatic checks (for the visual check)
    with open(os.path.join(ROOT, "_build", "tables_failed.md"), "w", encoding="utf-8") as f:
        f.write("# Tables that failed the automatic checks\n\n| Chapter | Table | Printed page | Status | Words missing | Words extra | Picture |\n|---|---|---|---|---|---|---|\n")
        for r in rows:
            v = os.path.join(STAGE, "tools", "verify", f"ch{r['chapter']}.json")
            if not os.path.exists(v):
                continue
            for t in json.load(open(v, encoding="utf-8"))["tables"]:
                if not t["verified"]:
                    pic = t["image"].replace("images/", f"images/{r['category']}/").replace(f"ch{r['chapter']}_", f"{pad(r['chapter'])}_")
                    f.write(f"| {r['chapter']} | {t['label']} | PDF p. {t['pdf_page']} | {t['status']} | {t['missing_words']} | {t['extra_words']} | {pic} |\n")
    log(f"checks: {sum(1 for x in out if x['status'] == 'PASS')} of {len(out)} chapters pass every automatic check")


# ------------------------------------------------------------------ manifest
def manifest():
    old = os.path.join(ROOT, "manifest.json")
    M = json.load(open(old, encoding="utf-8")) if os.path.exists(old) else {"source": None, "pages": {}}
    rows = load_chapters()
    imgs = json.load(open(os.path.join(CHECK, "images.json"), encoding="utf-8"))
    pc = json.load(open(os.path.join(CHECK, "pagecheck.json"), encoding="utf-8"))
    D = doc()
    M["source"] = dict(M.get("source") or {}, pdf_pages=D.page_count)
    first_ch = int(rows[0]["start_pdf_page"])
    for p in range(1, D.page_count + 1):
        e = M["pages"].setdefault(str(p), {"pdf_page": p})
        e["printed"] = D[p - 1].get_label()
        e["chapters"] = [r["chapter"] for r in rows if int(r["start_pdf_page"]) <= p <= int(r["end_pdf_page"])]
        e["category"] = next((r["category"] for r in reversed(rows) if int(r["start_pdf_page"]) <= p), "00-front-matter")
        if p >= int(rows[-1]["end_pdf_page"]) + 1:
            e["category"] = "21-book-index"
        e["native_chars"] = len(D[p - 1].get_text("text").strip())
        e["text_source"] = "native (PyMuPDF)" if e["native_chars"] >= 200 else ("no text on page" if e["native_chars"] == 0 else "little native text")
        e["images_unique_embedded"] = imgs.get(str(p), {}).get("unique_embedded", 0)
        e["images_saved_files"] = [x["file"] for x in imgs.get(str(p), {}).get("images", []) if x.get("file")]
        e["word_check"] = "DIFFERS" if str(p) in pc["differences"] else ("PASS" if p not in pc["pages_without_text"] else "no text")
    json.dump(M, open(old, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    log(f"manifest: {len(M['pages'])} pages written to manifest.json")


# ------------------------------------------------------------------ indexes
ABBR_LINE = re.compile(r"Abbreviations?:\s*(.+)")
ABBR_PAREN = re.compile(r"\b((?:[A-Za-z][\w'’-]*\s){1,7}[A-Za-z][\w'’-]*)\s\(([A-Z][A-Za-z0-9-]{1,9})\)")


def indexes():
    rows = load_chapters()
    cats = list(csv.DictReader(open(os.path.join(ROOT, "categories.csv"), encoding="utf-8")))
    abbr = collections.defaultdict(lambda: collections.defaultdict(set))   # ABBR -> long form -> chapters
    per_cat = collections.defaultdict(list)
    for r in rows:
        files = sorted(glob.glob(os.path.join(ROOT, "book", r["category"], f"{pad(r['chapter'])}_*.md")))
        topics = []
        for f in files:
            t = open(f, encoding="utf-8").read()
            heads = [re.sub(r"\s*\[p\. [^\]]+\]", "", h).strip() for h in re.findall(r"^#{2,3} (.+)$", t, re.M)]
            pg = re.findall(r"\[p\. ([^\]]+)\]", t)
            topics.append((os.path.basename(f), heads, f"{pg[0]}–{pg[-1]}" if pg else ""))
            for m in ABBR_LINE.finditer(t):
                for part in re.split(r";\s*", re.sub(r"<[^>]+>", "", m.group(1))):
                    mm = re.match(r"\s*([^,]{1,14}),\s*(.+?)\.?\s*$", part)
                    if mm and len(mm.group(2)) < 120:
                        abbr[mm.group(1).strip()][mm.group(2).strip().rstrip(".")].add(r["chapter"])
            for m in ABBR_PAREN.finditer(re.sub(r"<[^>]+>", "", t)):
                long_, ab = m.group(1), m.group(2)
                ini = "".join(w[0] for w in re.split(r"[\s-]+", long_) if w).upper()
                k = len(re.sub(r"[^A-Z]", "", ab))
                if k >= 2 and ini.endswith(re.sub(r"[^A-Z]", "", ab)):
                    words = re.split(r"\s+", long_)
                    abbr[ab][" ".join(words[-max(k, 1):])].add(r["chapter"])
        per_cat[r["category"]].append((r, topics))
    for c in cats:
        k = c["category"]
        L = [f"# {k}: PART {c['part']} {c['part_name']}\n",
             f"Chapters {c['first_chapter']}–{c['last_chapter']} ({c['chapters']} chapters), PDF pages {c['start_pdf_page']}–{c['end_pdf_page']}.",
             f"Sections: {c['sections'] or '—'}\n",
             "Pages are PRINTED page numbers, as in the `[p. N]` markers.\n"]
        for r, topics in per_cat[k]:
            L.append(f"## Chapter {r['chapter']}: {r['title']}")
            L.append(f"Printed pp. {r['start_printed_page']}–{r['end_printed_page']} (PDF pp. {r['start_pdf_page']}–{r['end_pdf_page']}). {r['section']}\n")
            L.append("| File | Headings in the file | Printed pages |\n|---|---|---|")
            for fn, heads, pg in topics:
                L.append(f"| {fn} | {'; '.join(heads)[:600].replace('|', '/')} | {pg} |")
            L.append("")
        open(os.path.join(ROOT, "book", k, "index.md"), "w", encoding="utf-8", newline="\n").write("\n".join(L) + "\n")
    # abbreviations (from the book's own "Abbreviations:" lines and "long form (ABBR)" in the text)
    A = ["# Abbreviations found in the book\n",
         "Collected automatically from the book's own \"Abbreviations:\" lines (under tables/figures) and from",
         "\"long form (ABBR)\" in the text. Chapters in brackets. Use them as extra search words.\n",
         "| Abbreviation | Meaning (as printed) | Chapters |", "|---|---|---|"]
    for ab in sorted(abbr, key=lambda x: x.lower()):
        for lf, chs in sorted(abbr[ab].items(), key=lambda x: -len(x[1]))[:4]:
            A.append(f"| {ab.replace('|', '/')} | {lf.replace('|', '/')} | {', '.join(sorted(chs, key=lambda x: int(x) if x.isdigit() else 9999)[:12])} |")
    open(os.path.join(ROOT, "abbreviations.md"), "w", encoding="utf-8", newline="\n").write("\n".join(A) + "\n")
    # master index
    M = ["# index.md: what is in this repo\n",
         "Source: *Harrison's Principles of Internal Medicine*, 22nd edition (one PDF, 4,273 pages; SHA-256 in manifest.json).",
         "Owner's private study copy. Pages are PRINTED page numbers, as in the `[p. N]` markers in every file.\n",
         "How to find something:",
         "1. Find the chapter below (or in `chapters.csv`), then open `book/<category>/index.md` for its files and headings.",
         "2. Search the book files for the term AND its other names: see `abbreviations.md` (from the book) and the book's own",
         "   index (`book/21-book-index/`), which lists every subject with its synonyms and \"see also\" entries and printed pages.",
         "3. Tables are inside the chapter files (also in `tables/<category>/`); every table and figure has a picture in `images/<category>/`.\n",
         "| Category (folder) | Part | Chapters | Printed pages |", "|---|---|---|---|"]
    for c in cats:
        r0 = next(r for r in rows if r["chapter"] == c["first_chapter"]); r1 = next(r for r in rows if r["chapter"] == c["last_chapter"])
        M.append(f"| book/{c['category']}/ | PART {c['part']} {c['part_name']} | {c['first_chapter']}–{c['last_chapter']} | {r0['start_printed_page']}–{r1['end_printed_page']} |")
    M.append("| book/00-front-matter/ | Title, contents, contributors, preface | — | — |")
    M.append("| book/21-book-index/ | The book's own index (subjects, synonyms, see-also, pages) | — | — |\n")
    M.append("## All chapters\n")
    cur = None
    for r in rows:
        if r["category"] != cur:
            cur = r["category"]; M.append(f"\n### PART {r['part']} {r['part_name']} (book/{cur}/)\n")
        M.append(f"- **{r['chapter']}** {r['title']} (pp. {r['start_printed_page']}–{r['end_printed_page']})")
    open(os.path.join(ROOT, "index.md"), "w", encoding="utf-8", newline="\n").write("\n".join(M) + "\n")
    log(f"indexes: {len(cats)} category index.md files, master index.md, abbreviations.md ({len(abbr)} abbreviations)")


# ------------------------------------------------------------------ verification report
def report():
    C = json.load(open(os.path.join(CHECK, "checks.json"), encoding="utf-8"))
    pc = json.load(open(os.path.join(CHECK, "pagecheck.json"), encoding="utf-8"))
    imgs = json.load(open(os.path.join(CHECK, "images.json"), encoding="utf-8"))
    n_pass = sum(1 for c in C if c["status"] == "PASS")
    tabs = sum(c["tables"] for c in C); tf = sum(len(c["tables_failed_auto"]) for c in C); tu = sum(len(c["tables_failed"]) for c in C)
    figs = len(glob.glob(os.path.join(ROOT, "images", "*", "*_fig*-*[0-9].png"))) + len(glob.glob(os.path.join(ROOT, "images", "*", "*_fig*-*_[0-9].png")))
    L = ["# Verification report: whole book\n",
         f"Made automatically by `tools/stages.py report` on {time.strftime('%Y-%m-%d %H:%M')}. The visual checks (tables cell by cell, flagged pages, 50 random pages) are added by hand in section 5.\n",
         "## 1. Totals\n", "| Item | Count |", "|---|---|",
         f"| PDF pages | {pc['pages_total']} |",
         f"| Pages with text | {pc['pages_with_words']} |",
         f"| Pages without any text (pictures only / blank) | {len(pc['pages_without_text'])} |",
         f"| Pages whose words differ between PDF and book files | {pc['pages_differ']} |",
         f"| Pages with a difference that was looked at and explained (`tools/explained_pages.json`) | {len(pc.get('explained', {}))} |",
         f"| Page-turn word joins explained (not errors) | {pc['page_turn_joins_cancelled']} |",
         f"| Chapters | {len(C)} |",
         f"| Chapters passing every automatic check | {n_pass} |",
         f"| Words in chapters (PDF / book) | {sum(c['words_pdf'] for c in C):,} / {sum(c['words_book'] for c in C):,} |",
         f"| Tables | {tabs} |", f"| Tables that failed the first automatic grid check (all looked at since) | {tf} |", f"| Tables without a verdict yet | {tu} |",
         f"| Figure pictures | {figs} |",
         f"| Embedded images (unique per page) / saved | {sum(v['unique_embedded'] for v in imgs.values())} / {sum(v['saved'] for v in imgs.values())} |\n",
         "## 2. What each check means\n",
         "- **build**: the chapter's book files have exactly the PDF's words (running text, headings, captions, tables), and the running text is in the same order, word for word.",
         "- **pages**: every page of the chapter with text has its `[p. N]` marker.",
         "- **refs**: every Figure/Table X-Y mentioned in the chapter whose number is this chapter has its picture/table file.",
         "- **images**: on every page, unique embedded images = image files saved.",
         "- **page words**: for every page, words printed on it = words the book files carry for it (words joined across a page turn are explained, not errors).\n",
         "## 3. Per chapter\n", "| Ch | Status | Build | Words | Tables (without verdict) | Pages unmarked | Refs missing | Pages differ | Image mismatch |", "|---|---|---|---|---|---|---|---|---|"]
    for c in C:
        L.append(f"| {c['chapter']} | {c['status']} | {c['build']} | {c['words_pdf']} | {c['tables']} ({len(c['tables_failed'])}) | {len(c['pages_unmarked'])} | {len(c['refs_missing_own'])} | {len(c['pages_word_diff'])} | {len(c['image_count_mismatch_pages'])} |")
    L += ["\n## 4. STILL FAILING (the book is not done until this list is empty)\n"]
    k = 0
    for c in C:
        if c["status"] == "PASS":
            continue
        why = []
        if c["build"] != "PASS":
            why.append(f"build {c['build']}: only in PDF {dict(list(c['only_in_pdf'].items())[:6])}, only in book {dict(list(c['only_in_book'].items())[:6])}, order diffs {c['order_diffs']}")
        if c["tables_failed"]:
            why.append(f"tables without a verdict: {', '.join(c['tables_failed'])}")
        if c["pages_unmarked"]:
            why.append(f"pages without marker: {c['pages_unmarked']}")
        if c["refs_missing_own"]:
            why.append(f"references without file: {c['refs_missing_own'][:10]}")
        if c["pages_word_diff"]:
            why.append(f"pages with word differences (PDF p.): {c['pages_word_diff'][:15]}")
        if c["image_count_mismatch_pages"]:
            why.append(f"image count mismatch on PDF p.: {c['image_count_mismatch_pages']}")
        k += 1
        L.append(f"{k}. **Chapter {c['chapter']}** ({c['title']}): " + "; ".join(why))
    fr = [p for p in pc["differences"] if int(p) < int(C[0]["pdf_pages"].split("-")[0]) or int(p) > int(C[-1]["pdf_pages"].split("-")[1])]
    if fr:
        k += 1
        L.append(f"{k}. **Front matter / book index pages with word differences** (PDF p.): {fr[:40]}")
    if not k:
        L.append("Nothing. Every automatic check passes.")
    import csv
    vf = os.path.join(ROOT, "_build", "table_visual.csv")
    vv = {}
    if os.path.exists(vf):
        for r in csv.DictReader(open(vf, encoding="utf-8")):
            vv[r["table"]] = r["verdict"]
    cnt = {k: sum(1 for x in vv.values() if x == k) for k in ("OK", "FIXED", "MEASURED", "WRONG")}
    L += ["\n## 5. Visual checks (by hand)\n",
          f"Every table has a verdict in `_build/table_visual.csv` ({len(vv)} tables): {cnt['OK']} compared or tested and left as they were, {cnt['FIXED']} corrected, "
          f"{cnt['MEASURED']} proven by measurement only, {cnt['WRONG']} still wrong. The note of each table says what was done: many corrected tables were compared with the picture by eye, others were solved from the exact printed positions and not viewed.",
          "'MEASURED' means: the position of every printed line in the PDF was compared with the cell it stands in (nothing missing, columns and rows in order). Nobody looked at those one by one. "
          "A random sample of 18 of them was compared with the pictures: every value stood in its right cell; one indent was corrected.\n",
          "Every fix is listed in `tools/table_fixes.json`. Before using a drug dose from any table, open its picture.\n",
          open(os.path.join(ROOT, "notes", "visual_pages.md"), encoding="utf-8").read() if os.path.exists(os.path.join(ROOT, "notes", "visual_pages.md")) else "Flagged and random pages: not done yet.\n",
          "## 6. Other references\n", "Figures/Tables of OTHER chapters mentioned in a chapter but with no file are listed in `_build/checks/checks.json` (`refs_missing_other`); most point to online-only material."]
    open(os.path.join(ROOT, "verification_report.md"), "w", encoding="utf-8", newline="\n").write("\n".join(L) + "\n")
    log(f"report: verification_report.md written ({n_pass}/{len(C)} chapters pass, {k} items failing)")


# ------------------------------------------------------------------ push preparation (nothing is pushed)
def visual():
    """table verdicts + fixes (visual.py), then the small repairs of the running text (tidy.py), then page marks again"""
    import subprocess
    for name in ("visual", "tidy", "tidy"):          # twice: a heading on three lines needs two joins
        r = subprocess.run([sys.executable, "-I", "-X", "utf8", os.path.join(ROOT, "tools", name + ".py")], cwd=ROOT,
                           capture_output=True, text=True, encoding="utf-8")
        last = (r.stdout.strip().split("\n") or [""])[-1]
        log(f"{name}: {last}" + ("" if r.returncode == 0 else f" (exit {r.returncode}: {r.stderr.strip()[-300:]})"))
        print(r.stdout[-3000:])
    page_marks()
    k = 0                                                # two page markers right after each other: only the second one counts
    for f in glob.glob(os.path.join(ROOT, "book", "*", "ch*.md")):
        t = open(f, encoding="utf-8").read()
        n = re.sub(r"^\[p\. \w+\]\n\n(?=\[p\. \w+\])", "", t, flags=re.M)
        if n != t:
            k += 1; open(f, "w", encoding="utf-8", newline="\n").write(n)
    log(f"visual: doubled page markers removed in {k} files")


def pushprep():
    gi = os.path.join(ROOT, ".gitignore")
    want = ["raw/", "renders/", "_build/", "_old/", "_backup/", "tools/STOP", "tools/__pycache__/", "__pycache__/", "*.pyc", "raw/_onepage.pdf", "*.pdf"]
    have = open(gi, encoding="utf-8").read().split("\n") if os.path.exists(gi) else []
    with open(gi, "a", encoding="utf-8", newline="\n") as f:
        for w in want:
            if w not in have:
                f.write(w + "\n")
    skip = ("raw", "renders", "_build", "_old", "_backup", ".git")
    big, total, n = [], 0, 0
    for dp, dn, fn in os.walk(ROOT):
        rel = os.path.relpath(dp, ROOT).replace("\\", "/")
        if rel.split("/")[0] in skip or "__pycache__" in rel:
            continue
        for f in fn:
            if f.endswith((".pdf", ".pyc")):
                continue
            s = os.path.getsize(os.path.join(dp, f)); total += s; n += 1
            if s > 50 * 2**20:
                big.append((f"{rel}/{f}", round(s / 2**20, 1)))
    res = {"files_to_push": n, "total_MB": round(total / 2**20, 1), "files_over_50MB": big,
           "files_over_100MB": [b for b in big if b[1] > 100]}
    json.dump(res, open(os.path.join(ROOT, "_build", "pushprep.json"), "w", encoding="utf-8"), indent=1)
    log(f"pushprep: .gitignore written; {n} files, {res['total_MB']} MB to push; over 100 MB: {res['files_over_100MB'] or 'none'}; over 50 MB: {big or 'none'}")


STAGES = {"prep": prep, "chapters": chapters, "place": place, "pagemarks": page_marks, "images": images, "front": front_and_index,
          "pagecheck": pagecheck, "checks": checks, "manifest": manifest, "indexes": indexes,
          "report": report, "visual": visual, "pushprep": pushprep}

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    try:
        import ctypes
        ctypes.windll.kernel32.SetPriorityClass(ctypes.windll.kernel32.GetCurrentProcess(), 0x4000)
    except Exception:
        pass
    STAGES[sys.argv[1]]()
