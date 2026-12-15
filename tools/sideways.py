"""Tables printed sideways in the book -> real rows and columns.

The page is laid upright in a temporary PDF (show_pdf_page with a quarter turn),
then the same grid builder as for every other table (auto_table.build) is used.
python tools/sideways.py dry OUTDIR   writes the Markdown of every page to OUTDIR
"""
import sys, os, re, json
from types import SimpleNamespace as NS
import pymupdf
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import layout, auto_table
from assemble import span_md, join
# PDF page -> table
PAGES = {166: "18-3", 167: "18-3", 168: "18-3", 949: "118-4", 950: "118-4", 2181: "288-3", 2643: "343-1", 2644: "343-2",
         3368: "425-2", 3371: "425-3", 3372: "425-3", 3395: "429-1", 3396: "429-1", 3397: "429-1", 3955: "493-1"}


def upright(p):
    src = layout._pdf(); s = src[p - 1].rect
    o = pymupdf.open(); pg = o.new_page(width=s.height, height=s.width)
    pg.show_pdf_page(pg.rect, src, p - 1, rotate=-90)
    o = pymupdf.open("pdf", o.tobytes())
    d = layout.fix_symbol(o[0].get_text("dict", flags=pymupdf.TEXTFLAGS_DICT & ~pymupdf.TEXT_PRESERVE_IMAGES))
    return o, json.loads(json.dumps(d))


# extra cuts: inside one printed row, sub-rows that stand side by side (text that starts the new sub-row)
CUTS = {949: ("RBC exchange: Anemia", "Plasma exchange (plasma or")}


def txt(sp): return "".join(s["text"] for s in sp)


def table(p):
    """(caption, header+rows, notes, words missing, words extra)"""
    o, d = upright(p)
    L = []
    for b in d["blocks"]:
        b["lines"] = [l for l in b.get("lines", []) if l["dir"][0] > 0.9 and txt(l["spans"]).strip()]
        if not b["lines"]: continue
        for g in auto_table.merged_lines(b):
            sp = [s for s in g["spans"] if s["text"] != ""]
            if txt(sp).strip(): L.append(sp)
    base = lambda sp: max(sp, key=lambda s: s["size"])["origin"][1]
    x0 = min(s["bbox"][0] for sp in L for s in sp); x1 = max(s["bbox"][2] for sp in L for s in sp)
    H, V, F = [], [], []
    for g in o[0].get_drawings():
        for it in g["items"]:
            if it[0] == "re": r = pymupdf.Rect(it[1])
            elif it[0] == "l": r = pymupdf.Rect(min(it[1].x, it[2].x), min(it[1].y, it[2].y), max(it[1].x, it[2].x), max(it[1].y, it[2].y))
            else: continue
            if r.width < 1.2 and r.height > 5 and r.y0 > 30 and r.y1 < 572: V.append(r)
            elif r.height < 3 and r.width > 12: H.append(r)
            elif r.width > 300 and r.height > 6: F.append(r)
    full = [r for r in H if r.width > 60]
    caps = [sp for sp in L if txt(sp).startswith("TABLE")]
    capy = base(caps[0]) if caps else 0
    cols = auto_table.merge([r.x0 for r in V if x0 + 8 < r.x0 < x1 - 8], 3)
    bot = max(r.y1 for r in V)                          # the column lines end where the table ends
    for r in full:
        if bot - 2 <= r.y0 <= bot + 5: bot = max(bot, r.y0)
    ys = auto_table.merge([r.y0 for r in H if capy + 3 < r.y0 < bot - 2] + [y for f in F for y in (f.y0, f.y1) if capy + 3 < y < bot - 2], 3.2)
    cuts = [base(sp) - 7 for sp in L if txt(sp).strip().startswith(CUTS.get(p, ("\0",)))]
    body = [sp for sp in L if capy + 1 < base(sp) <= bot + 1]
    notes = sorted([sp for sp in L if base(sp) > bot + 1], key=lambda sp: (round(base(sp)), sp[0]["bbox"][0]))
    ce = [x0] + cols + [x1]
    def covered(y, c):      # does the row line at y run through column c?
        m0, m1 = ce[c] + 3, ce[c + 1] - 3
        seg = [(r.x0, r.x1) for r in H if abs(r.y0 - y) < 3.3] + [(f.x0, f.x1) for f in F if min(abs(f.y0 - y), abs(f.y1 - y)) < 3.3]
        return any(a < m1 and b > m0 for a, b in seg) or any(abs(y - q) < .1 for q in cuts)
    ys = sorted(ys + cuts)
    cells = {}
    for sp in body:
        gr = {}
        for s in sp: gr.setdefault(sum(1 for x in cols if s["bbox"][0] >= x - .5), []).append(s)
        for c, ss in gr.items():
            r = sum(1 for y in ys if base(sp) > y)
            while r > 0 and not covered(ys[r - 1], c): r -= 1
            cells.setdefault((r, c), []).append((base(sp), ss))
    rows, sub = [], []
    for r in range(len(ys) + 1):
        row = []
        for c in range(len(cols) + 1):
            ps = sorted(cells.get((r, c), []), key=lambda t: (round(t[0]), t[1][0]["bbox"][0])); t = None; last = None
            for b_, ss in ps:
                u = span_md(ss)
                size = max(s["size"] for s in ss)
                if t is None: t = u
                elif abs(b_ - last) < 1.5: t += u
                elif r == 0: t = join(t, u, [], "")
                else:
                    lead = b_ - last
                    end = max(s["bbox"][2] for s in prev); fw = auto_table._first_word_w(ss)
                    early = end + .25 * size + fw < ce[c + 1] - 8 and t.rstrip().endswith((".", ":")) and u.lstrip()[:1].isupper()
                    if lead > 1.2 * size or early: t = t.rstrip() + "<br>" + u.lstrip()
                    else: t = join(t, u, [], "")
                last, prev = b_, ss
            row.append(re.sub(r"\s+", " ", (t or "")).strip().replace("|", "\\|"))
        if any(row):
            only = [k for k, v in enumerate(row) if v]
            if only == [0] and all("Bold" in s["font"] or "Bd" in s["font"] for _, ss in cells[(r, 0)] for s in ss if s["text"].strip()):
                row[0] = f"**{row[0]}**"
            rows.append(row)
    nt, lb = [], None
    for sp in notes:
        u = span_md(sp)
        if txt(sp).strip() in ("(Continued)",): nt.append("(Continued)"); lb = base(sp); continue
        lead = base(sp) - lb if lb else 99
        if nt and lead < 1.5: nt[-1] += u
        elif nt and lead < 1.28 * max(s["size"] for s in sp): nt[-1] = join(nt[-1], u, [], "")
        else: nt.append(u)
        lb = base(sp)
    nt = [re.sub(r"\s+", " ", x).strip() for x in nt]
    cap = re.sub(r"\s+", " ", span_md(caps[0])).strip() if caps else ""
    W = lambda s: auto_table.Counter(re.sub(r"</?(?:sup|sub|br)>|\*\*|[\s\u00ad]|\\", "", s))
    have = W(cap + "".join("".join(r) for r in rows) + "".join(nt)); want = W("".join(span_md(sp) for sp in L))
    return cap, rows, nt, want - have, have - want, o


FIGS = {1448: "184-1", 1609: "208-9", 2819: "360-7", 3147: "403-3", 3589: "451-5", 3725: "465-1", 3872: "483-1"}
# sideways row labels of ordinary tables: (column, text of the row they start at, label)
LABELS = {
    643: ("81-1", [(0, "1 atypical nevus versus 0", "Elevated"), (0, "Family history of melanoma in 1", "Moderately elevated"),
                   (0, "Transplant recipient versus not", "High")]),
    3922: ("489-2", [(0, "| Social Support |", "SOCIAL"), (0, "| Functional Status |", "FUNCTIONAL"),
                     (0, "| Medications |", "GERIATRIC SYNDROMES"), (0, "| Depression |", "COGNITION AND AFFECT")]),
    2140: ("284-2", [(1, "| 5.5 | 20 |", "HEALTHY, DEPENDENT ON AGE, ACTIVITY *(added: this bar runs down to the row METs 7)*"),
                     (2, "| 35.0 | 10 |", "SEDENTARY HEALTHY *(added: this bar runs down to the row METs 4)*"),
                     (3, "| 24.5 | 7 |", "LIMITED *(added: this bar runs down to the row METs 2)*"),
                     (4, "| 21.0 | 6 |", "SYMPTOMATIC *(added: this bar runs down to the row METs 1)*")]),
}


def polish(p, rows, nt):
    """what was seen on the picture and cannot be measured"""
    if p in (3395, 3397):
        assert rows[0][7] == "CLINICAL FEATURES"; rows[0][7] = ""; rows[0][5] = "CLINICAL FEATURES"   # stands over columns 6 to 11
    if p == 3955:
        assert rows[0][2] == "PHYSICAL EXAMINATION" and rows[0][6] == "POINT-OF-CARE ULTRASOUND"
        rows[0][2] = ""; rows[0][1] = "PHYSICAL EXAMINATION"                                        # over columns 2 to 6
    if p == 3395:
        for r in rows: r[:] = [x.replace("Keratan sulfate Chondroitin-6 sulfate", "Keratan sulfate<br>Chondroitin-6 sulfate") for x in r]
    if p == 950:
        assert nt[1].startswith("Postransfusion")
        nt[1] = ("CCI = [Postransfusion count (/µL) – pretransfusion count (/µL)] / [Number of platelets transfused x 10<sup>11</sup>] "
                 "x Body surface area (m<sup>2</sup>) *(added: printed as a fraction; the brackets [ ] and the sign / stand for its line)*")
    return rows, nt


def md_of(rows):
    n = len(rows[0])
    return "\n".join("| " + " | ".join(r) + " |" + ("\n|" + "---|" * n if i == 0 else "") for i, r in enumerate(rows))


def apply(stage):
    import glob, shutil, time
    root = layout.ROOT; dpi = 200
    chm = {}
    J = {}
    old = os.path.join(root, "_old", "sideways_pictures"); os.makedirs(old, exist_ok=True)
    rd = lambda f: open(f, encoding="utf-8").read()
    def wr(f, t): open(f, "w", encoding="utf-8", newline="\n").write(t)
    def find(p):
        fs = glob.glob(os.path.join(stage, "images", f"ch*_p{p:04d}_sideways.png")) + glob.glob(os.path.join(old, f"ch*_p{p:04d}_sideways.png"))
        ch = re.match(r"ch(\w+?)_", os.path.basename(fs[0])).group(1)
        for f in glob.glob(os.path.join(stage, "book", f"ch{ch}_*.md")):
            t = rd(f)
            for m in re.finditer(r"<!-- float -->.*?<!-- /float -->", t, re.S):
                if f"_p{p:04d}_sideways.png" in m.group(0):
                    return ch, f, t, m
        return ch, None, None, None
    def retire(ch, p):
        a = os.path.join(stage, "images", f"ch{ch}_p{p:04d}_sideways.png")
        if os.path.exists(a): shutil.move(a, os.path.join(old, os.path.basename(a)))
    count, heads = {}, {}
    for p, lab in PAGES.items():
        cap, rows, nt, miss, extra, o = table(p)
        assert not miss and not extra, (p, miss, extra)
        rows, nt = polish(p, rows, nt)
        count[lab] = count.get(lab, 0) + 1; n = count[lab]
        first = next(q for q in PAGES if PAGES[q] == lab)
        nh = 2 if lab in ("429-1", "493-1") else 1
        if cap: heads[lab] = [r[:] for r in rows[:nh]]
        ch, f, t, m = find(p)
        if f is None:
            print("sideways:", p, lab, "already done"); continue
        pr = re.search(r"\[p\. (\w+)\]", m.group(0)).group(1)
        if not cap:
            fp = str(int(pr) - (p - first))
            cap = f"TABLE {lab}"
            md = (f"**{cap}** *(added: this page carries on the table from the page before; the book prints no title and no column names here, "
                  f"the columns are those of p. {fp}: {'; '.join(re.sub('<sup>.*?</sup>', '', x) for x in heads[lab][-1] if x)})*\n\n"
                  + md_of([[""] * len(rows[0])] + rows))
        else:
            md = f"**{cap}**\n\n" + md_of(rows)
        if nt: md += "\n\n" + "\n\n".join(nt)
        suf = "" if n == 1 else f"_{n}"
        img = f"images/ch{ch}_p{p:04d}_table{lab}.png"
        r = pymupdf.Rect(1e4, 1e4, 0, 0)
        for b in o[0].get_text("dict")["blocks"]:
            for l in b.get("lines", []):
                if l["dir"][0] > .9: r |= pymupdf.Rect(l["bbox"])
        o[0].get_pixmap(dpi=dpi, clip=(r + (-8, -8, 8, 8)) & o[0].rect).save(os.path.join(stage, img))
        tf = f"tables/ch{ch}_table{lab}{suf}.md"
        wr(os.path.join(stage, tf), f"<!-- TABLE {lab}, printed p. {pr} (PDF p. {p}). Printed sideways in the book; grid built from the printed rules with the page "
           f"turned upright (tools/sideways.py); character check: 0 missing, 0 extra. Picture: {img} -->\n\n{md}\n")
        new = f"<!-- float -->\n[p. {pr}]\n\n![picture of TABLE {lab}](../{img})\n\n{md}\n<!-- /float -->"
        wr(f, t[:m.start()] + new + t[m.end():])
        retire(ch, p)
        vf = os.path.join(stage, "tools", "verify", f"ch{ch}.json"); j = json.load(open(vf, encoding="utf-8"))
        j["tables"] = [x for x in j["tables"] if not (x["label"] == lab and x["pdf_page"] == p)] + [
            {"label": lab, "pdf_page": p, "status": "ruled (sideways page turned)", "cols": len(rows[0]), "rows": len(rows), "missing_words": 0,
             "extra_words": 0, "missing_sample": [], "extra_sample": [], "file": tf, "image": img, "verified": True}]
        json.dump(j, open(vf, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print("sideways:", p, "TABLE", lab, "->", tf)
    for p, (lab, L) in LABELS.items():
        ch, f, t, m = find(p)
        if f is None:
            print("sideways:", p, lab, "already done"); continue
        wr(f, (t[:m.start()].rstrip("\n") + "\n\n" + t[m.end():].lstrip("\n")))
        files = glob.glob(os.path.join(stage, "tables", f"ch{ch}_table{lab}.md")) + \
            [g for g in glob.glob(os.path.join(stage, "book", f"ch{ch}_*.md")) if f"![picture of TABLE {lab}]" in rd(g)]
        assert len(files) == 2, files
        for g in files:
            ls = rd(g).split("\n")
            if os.sep + "tables" + os.sep in g and all(any(x.startswith(f"| {label} |") or f"| {label} " in x for x in ls) for _, _, label in L): continue   # already set by an earlier run
            for col, key, label in L:
                hit = [i for i, x in enumerate(ls) if x.startswith("|") and key in x]
                assert len(hit) == 1, (lab, key, len(hit))
                c = ls[hit[0]].split(" | "); c0 = c[0]
                cells = ls[hit[0]][1:-1].split("|")
                assert not cells[col].strip(), (lab, key, cells[col])
                cells[col] = f" {label} "; ls[hit[0]] = "|" + "|".join(cells) + "|"
            if lab == "284-2":          # class names stand in the middle of their printed cell: put them at its first row
                for a, b, v in (("| 52.5 |", "| 6.0 | 22 |", "NORMAL AND I"), ("| 49.0 |", None, None), ("| 45.5 |", None, None),
                                ("| 17.5 |", "| 21.0 |", "II"), ("| 10.5 |", "| 14.0 |", "III")):
                    i = next(i for i, x in enumerate(ls) if a in x); cells = ls[i][1:-1].split("|"); assert cells[0].strip(); cells[0] = "  "; ls[i] = "|" + "|".join(cells) + "|"
                    if b:
                        i = next(i for i, x in enumerate(ls) if b in x); cells = ls[i][1:-1].split("|"); assert not cells[0].strip(); cells[0] = f" {v} "; ls[i] = "|" + "|".join(cells) + "|"
            wr(g, "\n".join(ls))
        retire(ch, p); print("sideways:", p, "labels put into TABLE", lab)
    # FIGURE 118-2: a whole figure printed sideways
    p = 953; ch, f, t, m = find(p)
    if f:
        o, d = upright(p); bl = []; capt = None
        for b in d["blocks"]:
            b["lines"] = [l for l in b.get("lines", []) if l["dir"][0] > .9 and txt(l["spans"]).strip()]
            if not b["lines"]: continue
            u = None
            for g in auto_table.merged_lines(b):
                x = span_md([q for q in g["spans"] if q["text"] != ""]); u = x if u is None else join(u, x, [], "")
            u = re.sub(r"\s+", " ", u).strip(); r = pymupdf.Rect(b["bbox"])
            if u.startswith("FIGURE"): capt = (u, r)
            else: bl.append((r, u))
        crop = pymupdf.Rect(40, 45, 745, capt[1].y0 - 2)
        img = f"images/ch{ch}_p{p:04d}_fig118-2.png"
        o[0].get_pixmap(dpi=dpi, clip=crop).save(os.path.join(stage, img))
        pr = re.search(r"\[p\. (\w+)\]", m.group(0)).group(1)
        bl.sort(key=lambda x: (x[0].x0 > 390, round(x[0].y0 / 30), x[0].x0))
        wr(f, t[:m.start()] + f"<!-- float -->\n[p. {pr}]\n\n![FIGURE 118-2](../{img})\n\n{capt[0]}\n\nDescription (added): none written. Open the picture to see the figure. "
           "The words printed inside it follow.\n\n" + "\n\n".join(u for _, u in bl) + "\n<!-- /float -->" + t[m.end():])
        retire(ch, p); print("sideways:", p, "FIGURE 118-2")
    for p, fig in {**FIGS, 2045: None}.items():
        ch, f, t, m = find(p)
        if not f: continue
        what = (f"Check (added): these words are printed sideways inside FIGURE {fig} (for example along an axis). See the picture of the figure.") if fig else \
            "Check (added): these words are printed sideways at the left edge of TABLE 266-1, beside an arrow that joins the row Hypertrophic cardiomyopathy with the row LV dilated cardiomyopathy."
        new = re.sub(r"Check \(added\): the text below is printed sideways[^\n]*", lambda _: what, m.group(0))
        if new != m.group(0): wr(f, t[:m.start()] + new + t[m.end():]); print("sideways:", p, "words named as part of", fig or "TABLE 266-1")


if __name__ == "__main__":
    if sys.argv[1] == "apply":
        apply(sys.argv[2] if len(sys.argv) > 2 else os.path.join(layout.ROOT, "_build", "chapters")); sys.exit()
    out = sys.argv[2]; os.makedirs(out, exist_ok=True)
    for p in PAGES:
        cap, rows, nt, miss, extra, o = table(p)
        n = len(rows[0])
        md = f"**{cap}**\n\n" + "\n".join("| " + " | ".join(r) + " |" + ("\n|" + "---|" * n if i == 0 else "") for i, r in enumerate(rows)) + "\n\n" + "\n\n".join(nt)
        open(f"{out}/p{p}.md", "w", encoding="utf-8").write(md + "\n")
        print(p, PAGES[p], n, "cols", len(rows), "rows; characters missing", dict(miss), "extra", dict(extra))
