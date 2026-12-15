"""Step 1 - extract pages two ways (PyMuPDF + pdfplumber), tables, images, renders.

Usage:  python tools/extract.py FIRST_PDF_PAGE LAST_PDF_PAGE [--force]

Resumable: a page whose steps are all recorded in manifest.json is skipped
unless --force is given. Every step is written to tools/progress.log.
Page numbers here are PDF page numbers (1-based). The printed page number
is the PDF page label and is stored as "printed".
"""
import sys, os, json, hashlib, time, re
import pymupdf, pdfplumber

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CFG = json.load(open(os.path.join(ROOT, "tools", "config.json"), encoding="utf-8"))
PDF = CFG["pdf"]
MAN = os.path.join(ROOT, "manifest.json")
LOG = os.path.join(ROOT, "tools", "progress.log")
STEPS = ["text_pymupdf", "text_pdfplumber", "tables_auto", "images", "render", "ocr_check"]
OCR_MIN_CHARS = 200   # pages with fewer native characters are OCR candidates
FRAG_PX = 32          # embedded images smaller than this on both sides = fragments
DPI = 200


def log(page, step, status):
    line = f"{time.strftime('%Y-%m-%d %H:%M:%S')}\tp{page}\t{step}\t{status}"
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line)


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def load_manifest():
    if os.path.exists(MAN):
        return json.load(open(MAN, encoding="utf-8"))
    return {"source": None, "pages": {}}


def save_manifest(m):
    tmp = MAN + ".tmp"
    json.dump(m, open(tmp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    os.replace(tmp, MAN)


def figure_regions(page, words_dict):
    """Rectangles of figures on the page (one per FIGURE caption).

    Figure material = embedded images + vector drawings + text that is NOT in
    the body font (Minion/Garamond/Arno/ZapfDingbats) and NOT table text,
    inside the content area (sidebars excluded). Each piece goes to the
    nearest caption. Returned rects include the caption.
    """
    W = page.rect.width
    caps, tables, labels = [], [], []
    for b in words_dict["blocks"]:
        if b.get("type") != 0:
            continue
        text = "".join(s["text"] for l in b["lines"] for s in l["spans"]).strip()
        fonts = {s["font"] for l in b["lines"] for s in l["spans"]}
        r = pymupdf.Rect(b["bbox"])
        if re.match(r"^FIGURE \d+-\d+", text):
            caps.append((r, text[:20]))
        elif any("Helvetica" in f for f in fonts) or (fonts and all(f.startswith("Symbol") for f in fonts)):
            labels.append(r)
    return caps, labels


def low_priority():
    """Run below normal priority so the PC stays usable (Windows)."""
    try:
        import ctypes
        k = ctypes.windll.kernel32
        k.SetPriorityClass(k.GetCurrentProcess(), 0x4000)  # BELOW_NORMAL
    except Exception:
        pass


STOP = os.path.join(ROOT, "tools", "STOP")   # create this file to pause cleanly
SAVE_EVERY = 20


def main():
    low_priority()
    a, b = int(sys.argv[1]), int(sys.argv[2])
    force = "--force" in sys.argv
    m = load_manifest()
    if not m.get("source"):
        log(0, "checksum", "computing sha256 of source PDF")
        m["source"] = {"file": os.path.basename(PDF), "sha256": sha256(PDF)}
        save_manifest(m)
    doc = pymupdf.open(PDF)
    m["source"]["pdf_pages"] = doc.page_count
    for d in ["raw/pymupdf", "raw/pdfplumber", "raw/pdfplumber_tables_auto", "images/embedded", "images/_fragments", "renders"]:
        os.makedirs(os.path.join(ROOT, d), exist_ok=True)

    for pno in range(a, b + 1):
        if os.path.exists(STOP):
            save_manifest(m); log(pno, "all", "STOP file found - paused before this page"); return
        key = str(pno)
        ent = m["pages"].get(key, {})
        if not force and all(s in ent.get("steps_done", []) for s in STEPS):
            log(pno, "all", "skip (already done)")
            continue
        page = doc[pno - 1]
        ent = {"pdf_page": pno, "printed": page.get_label(), "steps_done": []}
        tag = f"p{pno:04d}"

        # 1. PyMuPDF text: plain + full span dictionary (fonts, sizes, positions)
        t1 = page.get_text("text")
        open(os.path.join(ROOT, "raw/pymupdf", tag + ".txt"), "w", encoding="utf-8").write(t1)
        dct = page.get_text("dict", flags=pymupdf.TEXTFLAGS_DICT & ~pymupdf.TEXT_PRESERVE_IMAGES)
        json.dump(dct, open(os.path.join(ROOT, "raw/pymupdf", tag + ".json"), "w", encoding="utf-8"), ensure_ascii=False)
        ent["native_chars"] = len(t1.strip())
        ent["steps_done"].append("text_pymupdf"); log(pno, "text_pymupdf", f"{len(t1)} chars")

        # 2. pdfplumber text (independent text engine) + words with positions
        # pdfplumber freezes on some pages of the full 386 MB file (seen on
        # PDF p. 809), so it reads a one-page copy made by PyMuPDF (the page's
        # content stream and fonts are copied unchanged; pdfplumber still
        # decodes the text itself). Checked identical on pp. 805-808.
        one = pymupdf.open(); one.insert_pdf(doc, from_page=pno - 1, to_page=pno - 1)
        onefile = os.path.join(ROOT, "raw", "_onepage.pdf"); one.save(onefile); one.close()
        plumb1 = pdfplumber.open(onefile)
        pp = plumb1.pages[0]
        t2 = pp.extract_text() or ""
        open(os.path.join(ROOT, "raw/pdfplumber", tag + ".txt"), "w", encoding="utf-8").write(t2)
        words = pp.extract_words(keep_blank_chars=False, use_text_flow=True, extra_attrs=["fontname", "size"])
        json.dump(words, open(os.path.join(ROOT, "raw/pdfplumber", tag + ".words.json"), "w", encoding="utf-8"), ensure_ascii=False, default=float)
        ent["steps_done"].append("text_pdfplumber"); log(pno, "text_pdfplumber", f"{len(t2)} chars, {len(words)} words")

        # 3. tables, automatic first pass (verified + corrected by hand later)
        n_auto = 0
        try:
            tabs = pp.find_tables(table_settings={"vertical_strategy": "text", "horizontal_strategy": "text"})
        except Exception as e:
            tabs = []; log(pno, "tables_auto", f"ERROR {e}")
        captions = re.findall(r"^TABLE (\d+-\d+)", t1, re.M)
        for k, t in enumerate(tabs, 1):
            rows = t.extract()
            if not rows:
                continue
            n_auto += 1
            with open(os.path.join(ROOT, "raw/pdfplumber_tables_auto", f"{tag}_auto{k}.md"), "w", encoding="utf-8") as f:
                f.write(f"<!-- AUTOMATIC pdfplumber output, page {pno}, bbox {[round(v) for v in t.bbox]}. NOT VERIFIED. -->\n\n")
                for r in rows:
                    f.write("| " + " | ".join((c or "").replace("\n", " ") for c in r) + " |\n")
        ent["table_captions"] = captions
        ent["tables_auto"] = n_auto
        ent["steps_done"].append("tables_auto"); log(pno, "tables_auto", f"captions {captions}, auto-detected {n_auto}")

        # 4. every embedded image (each placement), fragments kept separately
        caps, _ = figure_regions(page, dct)
        imgs = []
        for i, info in enumerate(page.get_images(full=True), 1):
            xref, smask, w, h = info[0], info[1], info[2], info[3]
            rects = page.get_image_rects(xref)
            try:
                pix = pymupdf.Pixmap(doc, xref)
                if smask:
                    try:
                        pix = pymupdf.Pixmap(pix, pymupdf.Pixmap(doc, smask))
                    except Exception:
                        pass
                if pix.colorspace and pix.colorspace.n not in (1, 3):
                    pix = pymupdf.Pixmap(pymupdf.csRGB, pix)
                frag = max(w, h) < FRAG_PX
                folder = "images/_fragments" if frag else "images/embedded"
                name = f"{folder}/{tag}_emb{i:03d}_x{xref}.png"
                pix.save(os.path.join(ROOT, name))
                imgs.append({"file": name, "xref": xref, "w": w, "h": h, "fragment": frag,
                             "rects": [[round(v, 1) for v in r] for r in rects]})
            except Exception as e:
                imgs.append({"file": None, "xref": xref, "error": str(e)})
                log(pno, "images", f"ERROR xref {xref}: {e}")
        ent["images_embedded"] = len(page.get_images(full=True))
        ent["images_saved"] = sum(1 for x in imgs if x.get("file"))
        ent["images_pdfplumber"] = len(pp.images)
        plumb1.close()
        ent["images"] = imgs
        ent["steps_done"].append("images"); log(pno, "images", f"embedded {ent['images_embedded']}, saved {ent['images_saved']}, pdfplumber sees {len(pp.images)}")

        # 5. render pages with a figure, table, image or vector drawing
        has_visual = bool(caps or captions or imgs or len(page.get_drawings()) > 8)
        ent["figure_captions"] = [c[1].split(" ")[0].strip() for c in caps]
        if has_visual:
            pix = page.get_pixmap(dpi=DPI)
            rp = f"renders/{tag}.png"
            pix.save(os.path.join(ROOT, rp))
            ent["render"] = rp
        else:
            ent["render"] = None
        ent["steps_done"].append("render"); log(pno, "render", ent["render"] or "no visual content")

        # 6. OCR only if the page has (almost) no native text
        if ent["native_chars"] < OCR_MIN_CHARS:
            ent["text_source"] = "OCR NEEDED"
            log(pno, "ocr_check", f"ONLY {ent['native_chars']} native chars - OCR needed")
        else:
            ent["text_source"] = "native (PyMuPDF + pdfplumber)"
        ent["steps_done"].append("ocr_check"); log(pno, "ocr_check", ent["text_source"])

        m["pages"][key] = ent
        if pno % SAVE_EVERY == 0 or pno == b:
            save_manifest(m)
    save_manifest(m)


if __name__ == "__main__":
    main()
