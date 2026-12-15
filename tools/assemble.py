"""Step 3 - build book/chNNN_*.md for one chapter from the extracted pages.

Usage: python tools/assemble.py CHAPTER   (settings in tools/chapters.json)

Book text is copied span by span. The only changes made:
  * running headers, sidebars and page numbers are dropped (layout.margin);
  * line breaks inside paragraphs are joined; a soft hyphen (U+00AD, the
    typesetter's automatic hyphenation) at a line end is removed and the word
    joined; a hard hyphen/dash at a line end is kept and joined without space;
  * the decorative square glyph before level-2 headings is dropped;
  * special spaces (en/em/no-break) become normal spaces;
  * superscript/subscript text is wrapped in <sup>/<sub>;
  * headings become Markdown headings; page markers [p. N] are inserted.
Figures and tables are placed at the first paragraph boundary at or after the
spot where they stand on the page (never inside a sentence).
Every join decision is logged to tools/joins_chNNN.log for the visual check.
"""
import sys, os, re, json
from layout import analyse, block_text, ROOT

SPACE_MAP = {" ": " ", " ": " ", " ": " ", "\xa0": " ", " ": " "}


def clean_space(s):
    for k, v in SPACE_MAP.items():
        s = s.replace(k, v)
    return s


def merged_lines(block):
    """Lines of a block, merging pieces that share a baseline, sorted by x."""
    groups = []
    for l in block["lines"]:
        spans = [dict(s, text=s["text"].replace("\n", "")) for s in l["spans"]]
        spans = [s for s in spans if s["text"] != ""]   # a few spans end with a line-break character
        if not spans:
            continue
        base = max(spans, key=lambda s: s["size"])["origin"][1]
        for g in groups:
            if abs(g["base"] - base) < 2.0:
                g["spans"] += spans; break
        else:
            groups.append({"base": base, "spans": list(spans)})
    # a group made only of small pieces (a superscript/subscript such as "*", "a", "29)")
    # whose baseline is a little off belongs to the line it touches: merge it there
    def big(g):
        return max(s["size"] for s in g["spans"])
    for g in sorted(groups, key=big):
        others = [h for h in groups if h is not g and big(h) > big(g) / 0.8]
        if not others:
            continue
        gx0 = min(s["bbox"][0] for s in g["spans"]); gx1 = max(s["bbox"][2] for s in g["spans"])
        gy = (min(s["bbox"][1] for s in g["spans"]) + max(s["bbox"][3] for s in g["spans"])) / 2
        for h in others:
            hy0 = min(s["bbox"][1] for s in h["spans"]); hy1 = max(s["bbox"][3] for s in h["spans"])
            hx0 = min(s["bbox"][0] for s in h["spans"]); hx1 = max(s["bbox"][2] for s in h["spans"])
            if hy0 - 1 <= gy <= hy1 + 1 and hx0 - 2 <= gx0 and gx1 <= hx1 + 4 and abs(h["base"] - g["base"]) < big(h) * 0.6:
                h["spans"] += g["spans"]; groups.remove(g)
                break
    for g in groups:
        g["spans"].sort(key=lambda s: s["origin"][0])
        g["x0"] = min(s["bbox"][0] for s in g["spans"])
    groups.sort(key=lambda g: g["base"])
    return groups


def span_md(spans):
    """Text of a line with <sup>/<sub> for small raised/lowered spans."""
    big = [s for s in spans if s["size"] >= 7.0] or spans
    base = max(big, key=lambda s: s["size"])["origin"][1]
    main = max(s["size"] for s in big)
    out = []
    for s in spans:
        t = s["text"]
        if s["font"].startswith("ZapfDingbats"):
            continue  # decorative square before level-2 headings
        if s["size"] < main * 0.75 and t.strip():
            dy = s["origin"][1] - base
            if dy < -0.8:
                t = f"<sup>{t.strip()}</sup>" + (" " if t.endswith(" ") else "")
            elif dy > 0.8:
                t = f"<sub>{t.strip()}</sub>" + (" " if t.endswith(" ") else "")
        out.append(t)
    return clean_space("".join(out))


def kind_of_line(g):
    f = [s for s in g["spans"] if s["text"].strip() and not s["font"].startswith("ZapfDingbats")]
    if not f:
        return "decor", None
    first = f[0]
    has_square = any(s["font"].startswith("ZapfDingbats") for s in g["spans"])
    if first["font"].startswith("GaramondPremr"):
        return "title", None
    if first["font"].startswith("ArnoPro-BoldCaption"):
        head = [s for s in f if s["font"].startswith("ArnoPro-BoldCaption")]
        rest = [s for s in f if not s["font"].startswith("ArnoPro-BoldCaption")]
        if first["size"] >= 12:
            return "h1", None
        if has_square:
            return "h2", None
        if rest:
            return "runin", len(head)
        return "h_plain", None
    return "text", None


def join(prev, nxt, joins, where):
    """Join two pieces of the same paragraph across a line break."""
    p = prev.rstrip(" ")
    if p.endswith("­"):
        joins.append(f"{where}\tSOFT-HYPHEN\t{p[-25:]!r} + {nxt[:25]!r}")
        return p[:-1] + nxt.lstrip(" ")
    if p.endswith(("-", "‐", "‑", "–", "—", "/")):
        joins.append(f"{where}\tHARD-END {p[-1]!r}\t{p[-25:]!r} + {nxt[:25]!r}")
        return p + nxt.lstrip(" ")
    return p + " " + nxt.lstrip(" ")


def chapter_items(cfg, man):
    """All items of the chapter in reading order: (pdf_page, printed_page, Item)."""
    pages = list(range(cfg["first_pdf_page"], cfg["last_pdf_page"] + 1))
    seq = []
    for pno in pages:
        order, info = analyse(pno)
        printed = man["pages"][str(pno)]["printed"]
        for it in order:
            seq.append((pno, printed, it))

    def is_opener(it):
        return it.kind == "body" and any(s["font"].startswith("GaramondPremr") and s["size"] > 20
                                         for l in it.blocks[0]["lines"] for s in l["spans"])
    openers = [k for k, (p, _, it) in enumerate(seq) if is_opener(it)]
    start = [k for k in openers if seq[k][0] == pages[0]][0]
    endk = [k for k in openers if seq[k][0] == pages[-1] and k > start]
    end = endk[0] if endk else len(seq)
    # the next chapter's opener block may be preceded by its own title/author block
    while end > start and seq[end - 1][0] == pages[-1] and seq[end - 1][2].kind == "body" and \
            any(s["font"].startswith("GaramondPremr") for l in seq[end - 1][2].blocks[0]["lines"] for s in l["spans"]):
        end -= 1
    # chapter title block may sit just before/after the big number
    k0 = start
    while k0 > 0 and seq[k0 - 1][2].kind == "body" and seq[k0 - 1][0] == pages[0] and \
            any(s["font"].startswith("GaramondPremr") for l in seq[k0 - 1][2].blocks[0]["lines"] for s in l["spans"]):
        k0 -= 1
    seq = seq[k0:end]
    return seq


def main():
    ch = sys.argv[1]
    cfg = json.load(open(os.path.join(ROOT, "tools", "chapters.json"), encoding="utf-8"))[ch]
    tables = cfg.get("tables_md", {})
    figs = cfg.get("figures", {})
    pages = list(range(cfg["first_pdf_page"], cfg["last_pdf_page"] + 1))
    man = json.load(open(os.path.join(ROOT, "manifest.json"), encoding="utf-8"))

    seq = chapter_items(cfg, man)
    open(os.path.join(ROOT, "tools", f"items_ch{ch}.log"), "w", encoding="utf-8").write(
        "\n".join(f"p{p}\t{it.kind}\t{it.label or ''}\t{[round(v) for v in it.rect]}\t{block_text(it.blocks[0])[:70]!r}" for p, _, it in seq))

    # ---- walk items -> markdown
    out = []            # list of markdown chunks (strings)
    para = None         # current open paragraph text
    pending = []        # floats waiting for a paragraph boundary
    joins = []
    in_refs = False
    title_parts, number, authors = [], None, None
    cur_page = None
    col_left = {}

    def flush_para():
        nonlocal para
        if para is not None:
            out.append(para.strip())
            para = None

    def boundary():
        flush_para()
        while pending:
            out.append(pending.pop(0))

    title_done = False
    prev_head = None
    for pno, printed, it in seq:
        page_mark = f"[p. {printed}]"
        if it.kind in ("figure", "table"):
            pending.append(float_md(it, printed, ch, tables, figs, pno))
            continue
        if it.kind == "unclaimed":
            raise SystemExit(f"UNCLAIMED non-body block on p{pno}: {block_text(it.blocks[0])[:80]!r}")
        b = it.blocks[0]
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
            if kind == "title":
                txt = span_md(g["spans"]).strip()
                if any(s["size"] > 20 for s in g["spans"]):
                    number = txt
                else:
                    title_parts.append(txt)
                continue
            if not title_done:
                # chapter heading, then (if this line is it) the authors line
                out.append(f"# {number} {' '.join(title_parts)}\n\n{page_mark}")
                cur_page = printed
                title_done = True
                if kind == "h_plain":
                    out.append(span_md(g["spans"]).strip())
                    continue
            new_page = printed != cur_page
            cur_page = printed
            if kind in ("h1", "h2", "h_plain") and prev_head and prev_head[0] == kind and prev_head[1] is b \
                    and para is None and out and out[-1] is prev_head[2]:
                # second line of a heading that wraps onto two lines
                merged = out[-1].split("\n")[0] + " " + span_md(g["spans"]).strip()
                rest_lines = out[-1][len(out[-1].split("\n")[0]):]
                out[-1] = merged + rest_lines
                prev_head = (kind, b, out[-1])
                continue
            if kind in ("h1", "h2", "h_plain", "runin"):
                boundary()
                tail = f"\n\n{page_mark}" if new_page else ""
                if kind == "h1":
                    in_refs = False
                    out.append(f"## {span_md(g['spans']).strip()}{tail}")
                    prev_head = (kind, b, out[-1])
                elif kind in ("h2", "h_plain"):
                    h = span_md(g["spans"]).strip()
                    in_refs = h.upper() == "FURTHER READING"
                    out.append(f"### {h}{tail}")
                    prev_head = (kind, b, out[-1])
                else:
                    in_refs = False
                    hs = [s for s in g["spans"] if s["text"].strip()][:nhead]
                    rest = g["spans"][g["spans"].index(hs[-1]) + 1:]
                    out.append(f"#### {span_md(hs).strip()}{tail}")
                    para = span_md(rest).lstrip()
                continue
            # ordinary text line
            prev_head = None
            txt = span_md(g["spans"])
            indented = g["x0"] > left + 5
            starts_new = (not indented) if in_refs else indented
            if para is None or starts_new:
                boundary()
                para = (page_mark + " " if new_page else "") + txt.lstrip()
            elif new_page:
                # page break inside a paragraph: marker goes between words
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

    # ---- split into topic files at level-1 headings (##)
    files, cur = [], []
    for chunk in out:
        if cur and chunk.startswith("## "):
            files.append(cur); cur = []
        cur.append(chunk)
    files.append(cur)
    if len(files) > 1 and len("\n".join(files[0])) < 3000:
        files[1] = files[0] + files[1]; files.pop(0)
    # every file opens with the page its first text is on
    last = None
    for chunks in files:
        if last and not re.search(r"\[p\. [^\]]+\]", chunks[0]):
            chunks[0] = chunks[0] + f"\n\n[p. {last}]"
        for c in chunks:
            for m in re.findall(r"\[p\. ([^\]]+)\]", c):
                last = m
    os.makedirs(os.path.join(ROOT, "book"), exist_ok=True)
    for old in os.listdir(os.path.join(ROOT, "book")):
        if old.startswith(f"ch{ch}_"):
            os.remove(os.path.join(ROOT, "book", old))
    written = []
    first_page = seq[0][1]; last_page = seq[-1][1]
    for n, chunks in enumerate(files, 1):
        h = next((c for c in chunks if c.startswith("## ")), chunks[0])
        name = re.sub(r"^\[p\. [^\]]+\] ", "", h.split("\n")[0]).lstrip("# ").strip()
        slug = re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")[:60]
        fn = f"ch{ch}_{n:02d}_{slug}.md"
        pages_in = re.findall(r"\[p\. ([^\]]+)\]", "\n".join(chunks))
        head = (f"<!-- Harrison's Principles of Internal Medicine, 22nd ed. Chapter {ch}: {cfg['title']}. "
                f"Part {n} of {len(files)}. Book text only (see CLAUDE_INSTRUCTIONS.md). -->\n")
        if n > 1:
            head += f"<!-- continues from {written[-1]} -->\n"
        body = "\n\n".join(chunks) + "\n"
        open(os.path.join(ROOT, "book", fn), "w", encoding="utf-8", newline="\n").write(head + "\n" + body)
        written.append(fn)
    open(os.path.join(ROOT, "tools", f"joins_ch{ch}.log"), "w", encoding="utf-8").write("\n".join(joins) + "\n")
    print("wrote", written)
    print("joins", len(joins), "soft", sum("SOFT" in j for j in joins), "hard", sum("HARD" in j for j in joins))


def float_md(it, printed, ch, tables, figs, pno):
    lab = it.label
    if it.kind == "table":
        f = tables.get(lab)
        if not f:
            raise SystemExit(f"no verified Markdown for TABLE {lab} (tools/chapters.json tables_md)")
        md = open(os.path.join(ROOT, f), encoding="utf-8").read().strip()
        md = re.sub(r"^<!--.*?-->\s*", "", md, flags=re.S)
        return f"[p. {printed}]\n\n{md}"
    cap = None
    for g in merged_lines(it.caption):
        t = span_md(g["spans"])
        cap = t if cap is None else join(cap, t, [], "caption")
    cap = re.sub(r"\s+", " ", cap).strip()
    info = figs.get(lab + ("@" + str(pno)), figs.get(lab, {}))
    img = info.get("image", "")
    desc = info.get("description", "(missing)")
    return f"[p. {printed}]\n\n![FIGURE {lab}](../{img})\n\n{cap}\n\nDescription (added): {desc}"


if __name__ == "__main__":
    main()
