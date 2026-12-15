"""Write index.md (one line per chapter, by Part and Section) and index/chN.md
(per chapter: files, headings, tables, figures, check results).

python tools/make_index.py
Everything comes from tools/chapmap.json (the PDF's own outline + the chapter
openings found on the pages), tools/verify/chN.json and the book files.
Chapter 102 keeps its hand-written entry (pilot), copied from index_ch102.md.
"""
import os, re, json, glob
import pymupdf

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CM = json.load(open(os.path.join(ROOT, "tools", "chapmap.json"), encoding="utf-8"))
DOC = pymupdf.open(json.load(open(os.path.join(ROOT, "tools", "config.json"), encoding="utf-8"))["pdf"])


def headings(path):
    out = []
    for ln in open(path, encoding="utf-8"):
        m = re.match(r"^(#{2,3}) (.*)", ln.rstrip("\n"))
        if m:
            out.append(("  " if m.group(1) == "###" else "") + re.sub(r"</?su[pb]>", "", m.group(2)))
    return out


def pages_of(path):
    p = re.findall(r"\[p\. ([^\]]+)\]", open(path, encoding="utf-8").read())
    return (p[0], p[-1]) if p else ("?", "?")


def figures(paths):
    out = []
    for path in paths:
        txt = open(path, encoding="utf-8").read()
        for m in re.finditer(r"\[p\. ([^\]]+)\]\n\n!\[FIGURE ([^\]]+)\]\(\.\./([^)]+)\)\n\n(.*?)\n", txt):
            cap = re.sub(r"</?su[pb]>", "", m.group(4))
            cap = re.sub(r"^FIGURE \S+\s*", "", cap)
            out.append((m.group(2), cap[:90], m.group(3), m.group(1), os.path.basename(path)))
    return out


def main():
    os.makedirs(os.path.join(ROOT, "index"), exist_ok=True)
    chap = {c["number"]: c for c in CM["chapters"]}
    lines = ["# index.md - what is in this repo", "",
             "Source: *Harrison's Principles of Internal Medicine*, 22nd edition (the PDF named in",
             "tools/config.json; SHA-256 in tools/contents.json). Pages are PRINTED page numbers (as in `[p. N]`).",
             "",
             "Every chapter (1-505) is in `book/` as Markdown, word for word from the PDF, with its tables",
             "in `tables/` and pictures of every table and figure in `images/`. Each chapter has a detail",
             "page `index/chN.md` (files, headings, tables, figures, check result). Chapter 102 (the pilot)",
             "was also checked by eye, table by table; see `index/ch102.md`.",
             "",
             "Check column: **PASS** = the running text, captions and checked tables in the book files are the",
             "PDF's words, in the PDF's order (automatic word-for-word check). **FAIL** = see `index/chN.md`",
             "and `tools/verify/chN.json`; read that chapter's pages with `tools/page.py` instead.",
             "Flagged tables: their grid did not pass its own check; read the cells in the table's picture.",
             "", "---", ""]
    n_pass = n_fail = n_missing = 0
    for o in CM["outline"]:
        t = o["title"]
        m = re.match(r"^(\d+)\s+(.*)", t)
        if not m:
            if t.startswith("PART"):
                lines += ["", f"## {t}", ""]
            elif t.startswith("SECTION"):
                lines += ["", f"### {t}", ""]
            continue
        ch = m.group(1)
        if ch not in chap:
            continue
        vf = os.path.join(ROOT, "tools", "verify", f"ch{ch}.json")
        files = sorted(glob.glob(os.path.join(ROOT, "book", f"ch{ch}_*.md")),
                       key=lambda p: int(re.search(rf"ch{ch}_(\d+)_", os.path.basename(p)).group(1)))
        if ch == "102":
            status = "PASS (pilot, checked by eye)"
            v = {"tables": [], "notes": []}
        elif os.path.exists(vf) and files:
            v = json.load(open(vf, encoding="utf-8"))
            status = v["text_check"]
        else:
            v, status = None, "NOT BUILT"
        if status.startswith("PASS"):
            n_pass += 1
        elif status == "FAIL":
            n_fail += 1
        else:
            n_missing += 1
        pr = (pages_of(files[0])[0], pages_of(files[-1])[1]) if files else ("?", "?")
        flagged = sum(1 for x in (v or {}).get("tables", []) if not x.get("verified"))
        extra = f"; {flagged} table(s) flagged" if flagged else ""
        lines.append(f"- **Ch. {ch}** {m.group(2)} - pp. {pr[0]}-{pr[1]} - {len(files)} file(s) `book/ch{ch}_*.md` - "
                     f"check: **{status}**{extra} - details `index/ch{ch}.md`")
        if ch == "102":
            continue   # hand-written detail page kept
        # detail page
        d = [f"# Chapter {ch}: {m.group(2)}", "",
             f"Printed pp. {pr[0]}-{pr[1]} (PDF pp. {chap[ch]['pdf_page']}-...). Text check: **{status}**"
             + (f" (words: {v['words_pdf']} in the PDF, {v['words_book']} in the book files)" if v else ""), ""]
        if v and status == "FAIL":
            d += ["**This chapter did not pass the automatic check.** Differences (PDF words vs book words):",
                  f"- only in the PDF: {v['words_only_in_pdf']}", f"- only in the book files: {v['words_only_in_book']}",
                  f"- order differences: {v['n_order_diffs']}",
                  "Read the affected pages straight from the PDF with tools/page.py.", ""]
        d += ["## Files and headings", ""]
        for f in files:
            a, b = pages_of(f)
            d.append(f"### book/{os.path.basename(f)} (pp. {a}-{b})")
            d += [f"- {h}" for h in headings(f)] or ["- (no headings)"]
            d.append("")
        if v and v.get("tables"):
            d += ["## Tables", "", "| Table | Printed page | File | Picture | Grid check |", "|---|---|---|---|---|"]
            for x in v["tables"]:
                d.append(f"| {x['label']} | {DOC[x['pdf_page'] - 1].get_label()} | {x['file']} | {x['image']} | "
                         f"{'passed' if x['verified'] else 'FLAGGED - read the picture'} |")
            d.append("")
        figs = figures(files)
        if figs:
            d += ["## Figures", "", "| Figure | Caption starts | Picture | Printed page | In file |", "|---|---|---|---|---|"]
            for lab, cap, img, pg, fn in figs:
                d.append(f"| {lab} | {cap.replace('|', '/')} | {img} | {pg} | {fn} |")
            d.append("")
        if v and v.get("notes"):
            d += ["## Notes from the build", ""] + [f"- {n}" for n in v["notes"]] + [""]
        open(os.path.join(ROOT, "index", f"ch{ch}.md"), "w", encoding="utf-8", newline="\n").write("\n".join(d) + "\n")
    lines += ["", "---", "", f"Chapters: {n_pass} PASS, {n_fail} FAIL, {n_missing} not built.", ""]
    open(os.path.join(ROOT, "index.md"), "w", encoding="utf-8", newline="\n").write("\n".join(lines))
    print(n_pass, "pass", n_fail, "fail", n_missing, "not built")


if __name__ == "__main__":
    main()
