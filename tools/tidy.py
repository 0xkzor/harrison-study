"""Stage 'tidy' (runs at the end of 'visual'): small repairs of the running text of the chapter files.
 1. a heading printed on two lines had become two headings -> one heading. Decided from the PDF: the second line
    stands right under the first in the same type (font, size, colour).
 2. a heading at the top of a page carried the marker of the page before -> the [p. N] marker goes in front of it.
    Decided from the PDF: the heading is not printed on the marked page and is printed on a later one.
 3. texts outside the columns (under a figure) get the page they are printed on, and the running page after them.
 4. the "(Continued)" label of a split table had become a heading -> plain line inside the table's own block.
 5. signs of one formula that stand on one printed line stand together again: "HCO3 -" -> "HCO3-"; the printed dot over
    V and Q (flow) came out as a full stop -> the letter with its dot.
 6. the display formulas of the running text (fractions) came out piece by piece -> written on one line, with a picture.
Never changes a word. Repeatable."""
import collections, glob, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import layout
SHOW = "show" in sys.argv; DRY = "dry" in sys.argv
D = layout._pdf()
N = lambda x: re.sub(r"[^a-z0-9α-ω]", "", re.sub(r"<[^>]+>|\u00ad", "", x).lower())
_c = {}
FORMULAS = [   # chapter, pdf page, crop, first piece .. last piece (regex), text
 ("004", 67, (312, 440, 562, 500), r"× =\n\n×\+\n\n.*?\(false-positive test rate\) (?=For example, consider)",
  "Posttest probability = (Pretest probability × test sensitivity) / [Pretest probability × test sensitivity + (1 – Pretest probability) × (false-positive test rate)]"),
 ("004", 67, (330, 543, 562, 587), r"\(0\.50\)\(0\.90\) Posttest probability\n\n.*?(?=The term predictive value)",
  "Posttest probability = (0.50)(0.90) / [(0.50)(0.90) + (0.50)(0.10)] = 0.90"),
 ("055", 380, (330, 622, 562, 668), r"CrCl\(mL/min\)\n\n.*?(?=MDRD: eGFR)",
  "**CrCl (mL/min)** = [(140 − age) × Lean Body Weight (kg)] / [Serum Creatinine (mg/dL) × 72] (× 0.85 if female)"),
 ("056", 403, (105, 717, 225, 752), r"\+\n\n×\n\n=\n\n\[K \]Osm TTKG\n\n.*?× serumurine\n",
  "TTKG = ([K<sup>+</sup>]<sub>urine</sub> × Osm<sub>serum</sub>) / ([K<sup>+</sup>]<sub>serum</sub> × Osm<sub>urine</sub>)"),
 ("058", 409, (370, 664, 490, 702), r"\[HCO <sup>[−–]</sup>\] pHpKlog\n\n.*?(?=Under most circumstances)",
  "pH = pK′ + log<sub>10</sub> ([HCO<sub>3</sub><sup>−</sup>] / α<sub>CO<sub>2</sub></sub>PCO<sub>2</sub>)"),
 ("066", 487, (340, 638, 522, 672), r"×MCV Hematocrit = Red cell number/liter\n\n10\n\n",
  "Hematocrit = (Red cell number/liter × MCV) / 10"),
]


def formulas(f, t, st):
    b = os.path.basename(f); cat = os.path.basename(os.path.dirname(f))
    for k, (ch, p, box, rx, txt) in enumerate(FORMULAS):
        if not b.startswith(f"ch{ch}_") or rx is None or not re.search(rx, t, re.S): continue
        pic = f"ch{ch}_p{p:04d}_formula-{k + 1}.png"
        new = (f"{txt}\n\n![formula on p. {p - 43}](../../images/{cat}/{pic})\n\n"
               "*(added: printed as a fraction, written here on one line; the picture shows it as printed)*\n\n")
        t = re.sub(rx, lambda m: new, t, count=1, flags=re.S); st["formulas"] += 1
        if not DRY:
            import pymupdf
            D[p - 1].get_pixmap(dpi=200, clip=pymupdf.Rect(box)).save(os.path.join(ROOT, "images", cat, pic))
    return t


def signs(t):
    """step 5"""
    SUP = r"<sup>(?:\d?[\u2212\u2013+\u2012-])</sup>"
    t = re.sub(r"(</sub>) (?=" + SUP + ")", r"\1", t)
    dot = lambda m: m[0].replace("V.", "V\u0307").replace("Q.", "Q\u0307")
    t = re.sub(r"\bV\. ?/ ?Q\. ?(?=\))|\bV\. ?/ ?Q\.", lambda m: "V\u0307/Q\u0307", t)
    t = re.sub(r"(?<!L\. )(?<!L\. <i>)\((?:V|Q)\.(?=\) (?:to each|to its))", dot, t)
    t = re.sub(r"\bV\. ?(?=<sub>[EDA]</sub>|A\b|CO<sub>2</sub>)", lambda m: "V\u0307", t)
    return t


def authors(t, st):
    """The second line of the authors' names (bold, under the chapter title) stood as a heading: 91 chapters (2026-12-15)."""
    m = re.search(r"\A(.*?\n# [^\n]+\n+(?:\[p\. \w+\]\n+)?)([A-Z][^\n]{5,90}[^\n.:;])\n\n###? ([^\n]+)\n", t, re.S)
    if m and "<!-- float" not in m[1] and (m[2].endswith(",") or m[2].endswith(("Lynne Warner", "Vinay"))) and m[3] != m[3].upper():
        t = t[:m.start()] + m[1] + m[2] + " " + m[3] + "\n" + t[m.end():]; st["author lines joined"] += 1
    return t


def references(t, st):
    """A line of the reference list that starts with a year or "22:146" was taken for a new numbered item."""
    P = t.split("\n\n"); out = []; infl = False
    for x in P:
        if (not infl and out and re.match(r"(?:\d+(?:\.e\d+)?:[e\d]|\d+:[a-z]+\d|\d{4}\.(?:\s|$))", x)
                and re.match(r"[^#<|!\[\-]|\[p\. ", out[-1]) and len(out[-1]) > 40 and not re.search(r"[.!?:)]\s*$", out[-1])):
            out[-1] = out[-1].rstrip() + " " + x; st["reference lines joined"] += 1; continue
        for q in re.findall(r"<!-- /?float", x): infl = q == "<!-- float"
        out.append(x)
    return "\n\n".join(out)


def lines(p):
    if p not in _c:
        if len(_c) > 40:
            _c.clear()
        o = []
        if 1 <= p <= D.page_count:
            for b in D[p - 1].get_text("dict")["blocks"]:
                for l in b.get("lines", []):
                    sp = [s for s in l["spans"] if s["text"].strip()]
                    if sp:
                        k = lambda s: (s["font"].split("+")[-1], round(s["size"], 1), s["color"])
                        o.append(dict(n=N("".join(s["text"] for s in sp)), a=k(sp[0]), z=k(sp[-1]), x=l["bbox"][0],
                                      y=l["bbox"][1], h=l["bbox"][3] - l["bbox"][1], f=N(sp[0]["text"])))
        _c[p] = (o, "|" + "|".join(q["n"] for q in o if q["n"]) + "|")
    return _c[p]


def on(h, p):
    h = N(h)
    return not h or re.search(r"\|" + r"\|?".join(map(re.escape, h)), lines(p)[1]) is not None


GAP = []


def wrapped(a, b, pages):
    """is heading b the printed next line of heading a? Measured over the whole book: a wrapped line
    stands 0.98-1.10 x the type size lower, a new heading 1.65 x."""
    na, nb = N(a), N(b)
    if len(nb) < 2:
        return False
    for p in pages:
        o = lines(p)[0]
        for i, q in enumerate(o):
            if len(q["n"]) < 3 or not na.endswith(q["n"]):
                continue
            for r in o[i + 1:i + 3]:
                if r["f"] and (nb.startswith(r["f"]) or r["f"].startswith(nb)) and r["a"] == q["z"] \
                        and 0 < r["y"] - q["y"] < 1.3 * q["a"][1] and abs(r["x"] - q["x"]) < 16:
                    GAP.append((round((r["y"] - q["y"]) / q["a"][1], 2), a, b))
                    return True
    return False


def chunks(t):
    """blocks of a file: a float is one block, everything else is split at blank lines"""
    out, cur, fl = [], [], False
    for l in t.split("\n"):
        if l.startswith("<!-- float"):
            if cur: out.append("\n".join(cur)); cur = []
            fl = True
        if not fl and not l.strip():
            if cur: out.append("\n".join(cur)); cur = []
            continue
        cur.append(l)
        if l.startswith("<!-- /float"):
            fl = False; out.append("\n".join(cur)); cur = []
    if cur: out.append("\n".join(cur))
    return out


def main():
    st = collections.Counter(); away = []
    for f in sorted(glob.glob(os.path.join(ROOT, "book", "*", "ch*.md"))):
        t = open(f, encoding="utf-8").read(); t0 = t
        if os.path.basename(f).startswith("ch361_07"):      # the white title of TABLE 361-4 (p. 2790) stood a second time as a heading and cut the sentence
            t = re.sub(r"\n(?:\[p\. 2790\]\n\n)?### Recombinant or Purified Autoantigens[^\n]*\n", "", t)
            m = re.search(r"(termed “inflammaging,”)\n(.*?)\n\[p\. 2793\] (with an increased risk[^\n]*)\n", t, re.S)
            if m:
                mid = re.sub(r"^\[p\. \w+\]\n\n?", "", m[2], flags=re.M)
                mid = re.sub(r"(<!-- float[^\n]*)\n\n?(?=!\[picture of TABLE 361-\d\]\([^)]*_p(\d+)_)", lambda q: f"{q[1]}\n[p. {int(q[2]) - 43}]\n\n", mid)
                t = t[:m.start()] + f"{m[1]} [p. 2793] {m[3]}\n{mid.rstrip()}\n" + t[m.end():]; st["table title repeated as a heading"] += 1
        t = authors(t, st); t = references(t, st)
        L = t.split("\n")
        pg = lambda lab: int(lab) + 43
        # ---- 1. split headings
        out = []; run = None; infl = False; last = None
        for l in L:
            if l.startswith("<!-- float"): infl = True
            mk = re.findall(r"\[p\. (\d+)\]", l) if not infl else []
            m = re.match(r"(#{2,6}) (.+)$", l) if not infl else None
            if m and last is not None and run and "ontinued)" not in l + out[last]:
                a = re.match(r"(#{2,6}) (.+)$", out[last])
                if wrapped(a[2], m[2], range(pg(run), pg(run) + 5)):
                    g = "" if re.search(r"[/\u2010\u2011-]$", a[2]) else " "
                    del out[last + 1:]
                    out[last] = f"{m[1] if len(m[1]) > len(a[1]) else a[1]} {a[2]}{g}{m[2]}"; st["headings joined"] += 1
                    if SHOW: print("JOIN", os.path.basename(f)[:8], out[last])
                    continue
                if SHOW: print("KEEP", os.path.basename(f)[:8], a[0], "|", l)
            out.append(l)
            if m: last = len(out) - 1
            elif l.strip(): last = None
            if mk: run = mk[-1]
            if l.startswith("<!-- /float"): infl = False
        L = out
        # ---- 2. page of a heading
        out = []; run = None; infl = False; drop = None
        for i, l in enumerate(L):
            if l.startswith("<!-- float"): infl = True
            if not infl:
                mk = re.findall(r"\[p\. (\d+)\]", l)
                if re.match(r"#{2,6} ", l) and run and "ontinued)" not in l:
                    h = re.sub(r"^#+ ", "", l)
                    # the page the text after the heading(s) starts on
                    nx = next((re.match(r"\[p\. (\d+)\]", x) for x in L[i + 1:] if x.strip() and not x.startswith("#")), None)
                    if nx and int(nx[1]) > int(run) and not on(h, pg(run)):
                        if on(h, pg(nx[1])):
                            out += [f"[p. {nx[1]}]", ""]; run = drop = nx[1]; st["heading pages"] += 1
                        else:
                            st["heading page not found"] += 1; print("  tidy: heading on neither page:", os.path.basename(f), run, nx[1], l[:70])
                if mk:
                    if drop and l.startswith(f"[p. {drop}]"):        # now stands in front of the heading
                        l = l[len(f"[p. {drop}]"):].lstrip()
                        if not l:
                            while out and not out[-1].strip(): out.pop()
                        st["markers moved"] += 1
                    drop = None; run = mk[-1]
                elif l.strip() and not l.startswith("#"): drop = None
            out.append(l)
            if l.startswith("<!-- /float"): infl = False
        L = out
        # ---- 4. "(Continued)" labels: back to their table; the sentence they cut in two is joined again
        C = chunks("\n".join(L)); lab = lambda c: re.fullmatch(r"(?:#{2,6} )?\(Continued\)", c) is not None
        mark = lambda c: re.fullmatch(r"\[p\. \w+\]", c) is not None
        if any(lab(c) for c in C):
            istab = lambda c: c is not None and c.startswith("<!-- float") and "picture of TABLE" in c
            pgs = []; run = None
            for c in C:
                if not c.startswith("<!-- float"):
                    k = re.findall(r"\[p\. (\w+)\]", c); run = k[-1] if k else run
                pgs.append(run)
            i = 0
            while i < len(C):
                if not lab(C[i]): i += 1; continue
                real = lambda k: not (lab(C[k]) or mark(C[k]) or C[k].startswith("<!-- float"))
                a = next(k for k in range(i - 1, -1, -1) if real(k))
                b = next((k for k in range(i + 1, len(C)) if real(k)), len(C))
                # each label goes to the end of its table's block: next table in between, else the one before, else the nearest
                for k in range(a + 1, b):
                    if not lab(C[k]): continue
                    near = [x for x in range(k + 1, b) if istab(C[x])][:1] or [x for x in range(k - 1, a, -1) if istab(C[x])][:1] \
                        or sorted((x for x in range(len(C)) if istab(C[x])), key=lambda x: abs(x - k))[:1]
                    if near:
                        x = near[0]
                        if not re.search(r"\n\(Continued\)\n<!-- /float", C[x]):
                            C[x] = C[x].replace("\n<!-- /float", "\n\n(Continued)\n<!-- /float", 1)
                        else:
                            C[x] = C[x].replace("<!-- /float", "(Continued)\n<!-- /float", 1)
                        C[k] = None; st["(Continued) labels back to their table"] += 1
                    else:
                        away.append((f, pgs[k])); C[k] = None      # its table stands in another file of the chapter
                txt = lambda k: k < len(C) and not C[k].startswith(("#", "<!--", "|", "![", "Check (added)", "\u2022", "- "))
                if txt(a) and txt(b) and not re.search(r"[.?!:;\u201d]\W*(?:</sup>)?$", C[a]):
                    mk = [C[k] for k in range(a + 1, b) if C[k] and mark(C[k])]
                    t2 = C[b]; pa = pgs[a]
                    m0 = re.match(r"\[p\. (\w+)\] ?", t2)
                    if not m0 and mk and mk[-1] != f"[p. {pa}]": t2 = mk[-1] + " " + t2
                    if SHOW: print("SENT", os.path.basename(f)[:8], C[a][-40:], "++", t2[:40])
                    C[a] = C[a].rstrip() + " " + t2; C[b] = None; st["cut sentences joined"] += 1
                    for k in range(a + 1, b):
                        if C[k] and mark(C[k]): C[k] = None
                keep = [k for k in range(len(C)) if C[k] is not None]
                C = [C[k] for k in keep]; pgs = [pgs[k] for k in keep]; i = a + 1
        L = "\n\n".join(C).split("\n") + [""]
        # ---- 3. texts outside the columns
        out = []; run = None; infl = False; box = None
        for i, l in enumerate(L):
            if l.startswith("<!-- float"): infl = True
            if not infl:
                m = re.match(r"Check \(added\): the paragraphs from here .*? on p\. (\w+) \(", l)
                if m and run and m[1] != run:
                    while out and not out[-1].strip(): out.pop()
                    if out and re.fullmatch(r"\[p\. \w+\]", out[-1]):
                        out.pop()
                        while out and not out[-1].strip(): out.pop()
                    out += ["", f"[p. {m[1]}]", ""]; box = run; st["outside texts"] += 1
                elif l.strip() and box and not l.startswith(("<!-- outside", "Check (added): the paragraphs")):
                    if not l.startswith(("[p. ", "<!-- float")):
                        out += [f"[p. {box}]", ""]
                    if not l.startswith("<!-- float"): box = None
                mk = re.findall(r"\[p\. (\w+)\]", l)
                if mk: run = mk[-1]; box = None
            out.append(l)
            if l.startswith("<!-- /float"): infl = False
        n = "\n".join(out)
        n2 = signs(n); st["formula signs (files)"] += n2 != n
        n = formulas(f, n2, st)
        if n != t0:
            st["files"] += 1
            if not DRY: open(f, "w", encoding="utf-8", newline="\n").write(n)
    for f, run in away:
        ch = re.match(r"ch\d+_", os.path.basename(f))[0]; best = None
        prev = f"ch{int(re.sub('[^0-9]', '', ch)) - 1:03d}_"      # the end of the chapter before stands on the same page (p. 2619)
        for g in sorted(glob.glob(os.path.join(os.path.dirname(f), ch + "*.md"))) + sorted(glob.glob(os.path.join(ROOT, "book", "*", prev + "*.md"))):
            t = open(g, encoding="utf-8").read()
            for m in re.finditer(r"<!-- float.*?<!-- /float -->", t, re.S):
                q = re.search(r"\[p\. (\d+)\]", m[0])
                if "picture of TABLE" in m[0] and q and not re.search(r"\(Continued\)\n<!-- /float", m[0]):
                    k = abs(int(q[1]) - int(run))
                    if best is None or k < best[0]: best = (k, g, m.end() - len("<!-- /float -->"))
        if best:
            st["(Continued) labels back to their table (other file)"] += 1
            if SHOW: print("AWAY", os.path.basename(f), run, "->", os.path.basename(best[1]), best[0])
            if not DRY:
                t = open(best[1], encoding="utf-8").read(); t = t[:best[2]] + "\n(Continued)\n" + t[best[2]:]
                open(best[1], "w", encoding="utf-8", newline="\n").write(t)
        else:
            st["(Continued) WITHOUT A TABLE"] += 1; print("  tidy: no table for a (Continued) label:", os.path.basename(f), run)
    if SHOW:
        print("GAPS", sorted(collections.Counter(g[0] for g in GAP).items()))
        for g in sorted(GAP, key=lambda g: -g[0])[:40]: print("GAP", g)
    print("tidy:", "; ".join(f"{v} {k}" for k, v in st.items()) or "nothing to change")


if __name__ == "__main__":
    main()
