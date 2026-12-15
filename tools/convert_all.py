"""Convert the whole Harrison PDF into the study repo, chapter by chapter, in parallel.

    python tools/convert_all.py phase0            build Ch. 102 into _build/phase0 and compare with the approved pilot
    python tools/convert_all.py build [CH ...]    build chapters (all if none given) into _build/chapters (staging)
                                                  [--workers N]  (default 1: two copies of the 386 MB PDF do not fit in this PC's 3.4 GB RAM)
                                                  [--resume]     skip chapters already built

Every rule of the approved Ch. 102 pilot is in the code this calls:
  layout.py       running headers/footers/page numbers/sidebar tabs removed (margin blocks),
                  two-column reading order, table areas from the printed rules and tint,
                  notes under a table kept with the table, figure labels kept with the figure
  assemble.py     soft-hyphen joins (also across columns and page turns), hard-hyphen/dash/slash
                  line ends joined without a space, <sup>/<sub> for raised/lowered marks
  build_chapter.py  two-line headings merged, hidden line breaks at page turns joined
                  ("[p. N]" put inside the paragraph where the page turns), a page marker at the
                  start of every file, chapter split into topic files at level-1 headings,
                  word-for-word gate (book words = PDF words, running text in the same order)
  auto_table.py   caption box, grid from the printed rules, multi-line cells (<br> only for a real
                  new line, wraps joined), sub-tables with their own headings, footnote paragraphs,
                  word check per cell (the PDF prints no space between cells)
  extract.py      pdfplumber always reads a one-page copy (it freezes on the full 386 MB file)
Nothing is typed by hand. The only hand-written text is the figure descriptions kept in
tools/chapters.json (pilot); they are labelled "(added)".
"""
import sys, os, json, time, difflib, filecmp, multiprocessing as mp

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))


def low_priority():
    try:
        import ctypes
        k = ctypes.windll.kernel32
        k.SetPriorityClass(k.GetCurrentProcess(), 0x4000)   # below normal: the PC stays usable
    except Exception:
        pass


def _one(args):
    ch, out = args
    low_priority()
    import build_chapter, traceback
    t0 = time.time()
    try:
        try:
            r = build_chapter.build(ch, out)
        except Exception:
            # the PDF handle can go bad (seen when another process read the PDF at the same time):
            # reopen it everywhere and try this chapter once more
            import pymupdf, layout, auto_table
            build_chapter.DOC = pymupdf.open(build_chapter.CFG["pdf"])
            layout._DOC = None
            auto_table._doc = None
            r = build_chapter.build(ch, out)
        return {"chapter": ch, "text_check": r["text_check"], "words": r["words_pdf"],
                "only_pdf": sum(r["words_only_in_pdf"].values()), "only_book": sum(r["words_only_in_book"].values()),
                "order_diffs": r["n_order_diffs"], "tables": len(r["tables"]),
                "tables_unverified": sum(1 for t in r["tables"] if not t["verified"]),
                "files": r["files"], "pdf_pages": r["pdf_pages"], "secs": round(time.time() - t0, 1)}
    except Exception as e:
        return {"chapter": ch, "text_check": "ERROR", "error": f"{type(e).__name__}: {e}",
                "trace": traceback.format_exc()[-800:]}


def build(chs, out, workers=1):
    os.makedirs(out, exist_ok=True)
    summ = os.path.join(out, "build_summary.jsonl")
    done = 0
    with mp.Pool(workers, initializer=low_priority, maxtasksperchild=25) as pool:
        for line in pool.imap_unordered(_one, [(c, out) for c in chs]):
            done += 1
            with open(summ, "a", encoding="utf-8") as f:
                f.write(json.dumps(line, ensure_ascii=False) + "\n")
            print(f"[{done}/{len(chs)}]", json.dumps({k: v for k, v in line.items() if k not in ("files", "trace")}, ensure_ascii=False), flush=True)
            if os.path.exists(os.path.join(ROOT, "tools", "STOP")):
                print("STOP file found: stopping after the chapters already running"); pool.terminate(); break


def phase0():
    out = os.path.join(ROOT, "_build", "phase0")
    if os.path.exists(os.path.join(out, "build_summary.jsonl")):
        os.remove(os.path.join(out, "build_summary.jsonl"))
    build(["102"], out, workers=1)
    rep = {"identical": [], "different": {}}
    pairs = []
    for sub in ("book", "tables"):
        for f in sorted(os.listdir(os.path.join(out, sub))):
            if f.startswith("ch102_"):
                pairs.append((os.path.join(ROOT, sub, f), os.path.join(out, sub, f), f"{sub}/{f}"))
    for a, b, name in pairs:
        if not os.path.exists(a):
            rep["different"][name] = ["not in the pilot"]; continue
        A = open(a, encoding="utf-8").read().split("\n"); B = open(b, encoding="utf-8").read().split("\n")
        if sub == "tables" or name.startswith("tables/"):
            A = [l for l in A if not l.startswith("<!--")]; B = [l for l in B if not l.startswith("<!--")]
        d = [l for l in difflib.unified_diff(A, B, "pilot", "script", n=0, lineterm="") if l[:1] in "+-" and l[:3] not in ("+++", "---")]
        (rep["identical"] if not d else rep["different"].setdefault(name, [])).append(name) if not d else rep["different"].__setitem__(name, d)
    for f in sorted(os.listdir(os.path.join(out, "images"))):
        a = os.path.join(ROOT, "images", f)
        rep.setdefault("images", {})[f] = ("same bytes" if os.path.exists(a) and filecmp.cmp(a, os.path.join(out, "images", f), False)
                                           else ("different bytes" if os.path.exists(a) else "not in the pilot"))
    json.dump(rep, open(os.path.join(out, "phase0_compare.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(json.dumps(rep, ensure_ascii=False, indent=1)[:6000])


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    low_priority()
    a = sys.argv[1:]
    if a[:1] == ["phase0"]:
        phase0()
    elif a[:1] == ["build"]:
        w = 1
        if "--workers" in a:
            k = a.index("--workers"); w = int(a[k + 1]); del a[k:k + 2]
        # the parent never opens the PDF (only 3.4 GB RAM on this PC): chapter list from chapmap.json
        cm = json.load(open(os.path.join(ROOT, "tools", "chapmap.json"), encoding="utf-8"))["chapters"]
        resume = "--resume" in a
        chs = [c for c in a[1:] if not c.startswith("--")] or [o["number"] for o in cm]
        if resume:
            sf = os.path.join(ROOT, "_build", "chapters", "build_summary.jsonl")
            ok = set()
            if os.path.exists(sf):
                for l in open(sf, encoding="utf-8"):
                    x = json.loads(l)
                    if x.get("text_check") == "PASS":       # FAIL and ERROR chapters are built again
                        ok.add(x["chapter"])
            chs = [c for c in chs if c not in ok]
        build(chs, os.path.join(ROOT, "_build", "chapters"), w)
    else:
        print(__doc__)
