"""Stage 'visual': apply the results of the visual table check to the placed files (run after place).

_build/table_visual.csv  chapter,table,verdict,note,checked
    verdict OK     : the table matches its picture -> its "Check (added):" line is removed (picture link kept)
    verdict FIXED  : corrected by hand (tools/table_fixes.json) and then matches -> Check line removed
    verdict MEASURED: not compared by eye; every cell, row and column proved from the measured text positions in the PDF
                      (tools/scratch_kept/prove.py) -> Check line removed
    verdict WRONG  : does not match and is not fixed -> Check line kept (reader is told to use the picture)
tools/table_fixes.json  [{"table": "14-1", "old": "...", "new": "...", "why": "..."}]
    every "old" must be found in the table file AND in the chapter file that carries the table;
    if not, nothing is written for that table and the stage reports it (never guesses).
Idempotent: a fix whose "new" text is already there is skipped."""
import csv, glob, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8")


def table_files(lab):
    ch = lab.split("-")[0]
    pats = [f"ch{ch}_table{lab}.md", f"ch{int(ch):03d}_table{lab}.md",
            f"ch{ch}_table{lab}_*.md", f"ch{int(ch):03d}_table{lab}_*.md"]
    tf = [f for p in pats for f in glob.glob(os.path.join(ROOT, "tables", "*", p))]
    bf = []
    for p in (f"ch{ch}_*.md", f"ch{int(ch):03d}_*.md"):
        for f in glob.glob(os.path.join(ROOT, "book", "*", p)):
            if f"![picture of TABLE {lab}]" in open(f, encoding="utf-8").read():
                bf.append(f)
    return sorted(set(tf)), sorted(set(bf))


# letters whose accent the PDF prints as a separate sign (virus names in ch 215); exact forms only
TEXT_FIXES = [("Tˇahynˇ a", "Ťahyňa"), ("Taˇchéng", "Tǎchéng"), ("Tribecˇ", "Tribeč"), ("Tribeˇc", "Tribeč"),
              ("Cˇalovo", "Čalovo"), ("So<sup>–</sup>nglıˇng", "Sōnglǐng"), ("Go<sup>–</sup>u", "Gōu"),
              ("go<sup>–</sup>u", "gōu"), ("Meˇnglà", "Měnglà")]


def text_fixes():
    n = 0
    for f in glob.glob(os.path.join(ROOT, "book", "*", "*.md")) + glob.glob(os.path.join(ROOT, "tables", "*", "*.md")):
        s = open(f, encoding="utf-8").read()
        s2 = s
        for a, b in TEXT_FIXES:
            s2 = s2.replace(a, b)
        if s2 != s:
            n += sum(s.count(a) for a, _ in TEXT_FIXES)
            open(f, "w", encoding="utf-8", newline="\n").write(s2)
    return n


def main():
    nt = text_fixes()
    print(f"visual: {nt} accented letters restored (TEXT_FIXES)")
    verdicts = {}
    vf = os.path.join(ROOT, "_build", "table_visual.csv")
    if os.path.exists(vf):
        for r in csv.DictReader(open(vf, encoding="utf-8")):
            verdicts[r["table"]] = r["verdict"].strip().upper()
    fixes = json.load(open(os.path.join(ROOT, "tools", "table_fixes.json"), encoding="utf-8")) \
        if os.path.exists(os.path.join(ROOT, "tools", "table_fixes.json")) else []
    problems, applied, removed = [], 0, 0
    # same text = the same letters and signs (markup, cell bars and spaces ignored)
    W = lambda t: sorted(re.sub(r"<br>|&emsp;|<u>|</u>|<sup>|</sup>|<sub>|</sub>|\*|\||---|\s", "", t))
    for fx in fixes:
        if fx.get("to"):
            # move text from one table to another (side-by-side tables): both edits or none
            if W(fx["old"] + fx["to_old"]) != W(fx["new"] + fx["to_new"]):
                problems.append(f"{fx['table']} -> {fx['to']}: move changes the text (refused)"); continue
            ok_all, plan = True, []
            for lab_, o_, n_ in ((fx["table"], fx["old"], fx["new"]), (fx["to"], fx["to_old"], fx["to_new"])):
                tf_, bf_ = table_files(lab_)
                for f in tf_ + bf_:
                    t_ = open(f, encoding="utf-8").read()
                    if n_ in t_ and (o_ not in t_ or o_ in n_):  # already done (also when the new text contains the old)
                        continue
                    if t_.count(o_) == 1:
                        plan.append((f, o_, n_))
                    elif any(o_ in open(g, encoding="utf-8").read() for g in tf_ + bf_ if g != f) and o_ not in t_:
                        continue
                    else:
                        ok_all = False
            if not ok_all:
                problems.append(f"{fx['table']} -> {fx['to']}: text not found exactly once"); continue
            for f, o_, n_ in plan:
                t_ = open(f, encoding="utf-8").read()
                open(f, "w", encoding="utf-8", newline="\n").write(t_.replace(o_, n_)); applied += 1
            continue
        if fx.get("equation"):
            print(f"  equation rewritten from the picture: TABLE {fx['table']} ({fx['why']})")
        elif W(fx["old"]) != W(re.sub(r"\s*\*\(added: [^)]*\)\*", "", fx["new"])):
            problems.append(f"{fx['table']}: fix changes the words (refused)"); continue
        tf, bf = table_files(fx["table"])
        files = tf + bf
        if not tf or not bf:
            problems.append(f"{fx['table']}: table or chapter file not found"); continue
        texts = {f: open(f, encoding="utf-8").read() for f in files}
        done = [f for f in files if fx["new"] in texts[f] and (fx["old"] not in texts[f] or fx["old"] in fx["new"])]
        todo = [f for f in files if fx["old"] in texts[f] and f not in done]
        if any(texts[f].count(fx["old"]) > 1 for f in todo):
            problems.append(f"{fx['table']}: old text found more than once in a file"); continue
        if not todo and not done:
            problems.append(f"{fx['table']}: old text not found"); continue
        if todo and not (any(f in tf for f in todo + done) and any(f in bf for f in todo + done)):
            problems.append(f"{fx['table']}: old text found in the table file or the chapter, not both"); continue
        for f in todo:
            open(f, "w", encoding="utf-8", newline="\n").write(texts[f].replace(fx["old"], fx["new"]))
            applied += 1
    bad_fix = {p.split(":")[0] for p in problems}
    for lab, v in verdicts.items():
        if v not in ("OK", "FIXED", "MEASURED") or lab in bad_fix:
            continue
        _, bf = table_files(lab)
        for f in bf:
            s = open(f, encoding="utf-8").read()
            out, pos, changed = [], 0, False
            for m in re.finditer(re.escape(f"![picture of TABLE {lab}]"), s):
                k = m.start()
                end = s.find("<!-- /float -->", k)
                seg = s[k:end]
                seg2 = re.sub(r"\n\nCheck \(added\): this table's (grid|layout) was made automatically[^\n]*", "", seg)
                out.append(s[pos:k] + seg2); pos = end
                if seg2 != seg:
                    changed = True; removed += 1
            if changed:
                open(f, "w", encoding="utf-8", newline="\n").write("".join(out) + s[pos:])
    print(f"visual: {sum(1 for v in verdicts.values() if v != 'MEASURED')} tables with a by-hand verdict, {sum(1 for v in verdicts.values() if v == 'MEASURED')} proved by measured positions "
          f"({sum(1 for v in verdicts.values() if v == 'OK')} OK, {sum(1 for v in verdicts.values() if v == 'FIXED')} fixed, "
          f"{sum(1 for v in verdicts.values() if v == 'WRONG')} wrong); {applied} fix edits written; "
          f"{removed} Check lines removed; problems: {len(problems)}")
    for p in problems:
        print("  PROBLEM", p)


if __name__ == "__main__":
    main()
