# python geo2.py OUT.tsv LABELS...|@file   -> geo/r_LABEL.json {old,new,summary} and one verdict line per table
# Rebuild a one-column table from the PDF: a printed line starts a new item when the gap above it is bigger
# than a wrap gap (or its edge is left of the item); level = left edge of the first visible letter.
# The md words are kept in their order; only rows are split/joined/indented, all-bold items get **.
import sys, os, re, glob, json, difflib
R = r"C:/Users/ppriy/Downloads/harrison-study"; T = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, R + "/tools")
import pymupdf
from layout import analyse
import auto_table as A
NW = ("Note", "Abbreviation", "Source", "Data from", "Adapted", "Reproduced", "Modified", "Key:", "Courtesy", "Based on")
TAG = re.compile(r"</?(?:sup|sub|br|i|b)>|&emsp;")
letters = lambda t: re.sub(r"[\s*\x00-\x1f\u00ad]", "", TAG.sub("", t))
class U(Exception): pass

BL = " \u2003\x07\t\u2002\u2009\xa0"
CH = {}
def firstx(sp, pno):
    # exact left edge of the first visible letter, from the page's single characters
    if pno not in CH:
        CH.clear()
        CH[pno] = [(c["origin"][1], c["bbox"][0]) for bl in A.doc()[pno - 1].get_text("rawdict")["blocks"] if bl["type"] == 0
                   for l in bl["lines"] for s in l["spans"] for c in s["chars"] if c["c"].strip(BL)]
    s0 = next(s for s in sp if s["text"].strip(BL))
    x0, x1 = s0["bbox"][0], s0["bbox"][2]
    c = [x for y, x in CH[pno] if abs(y - s0["origin"][1]) < 0.3 and x0 - 0.5 <= x <= x1]
    if not c: raise U("no letters found for a line")
    return min(c)

def do(lab):
    ch = int(lab.split("-")[0])
    f = glob.glob(f"{R}/tables/*/ch{ch:03d}_table{lab}.md")[0]
    pics = glob.glob(f"{R}/images/*/ch{ch:03d}_p*_table{lab}.png")
    if len(pics) != 1: raise U(f"{len(pics)} pictures")
    L = open(f, encoding="utf-8").read().split("\n")
    ti = next(i for i, l in enumerate(L) if l.startswith("**TABLE"))
    last = max(i for i, l in enumerate(L) if l.startswith("|"))
    old = "\n".join(L[ti:last + 1]); rows = []
    for l in L[ti + 1:last + 1]:
        c = l.strip()
        if c.startswith("|"):
            cs = [x.strip() for x in c.strip("|").split("|")]
            if len([x for x in cs if x]) > 1 and not set(c) <= set("-| "): raise U("more than one column")
            c = re.sub(r"^(&emsp;)+", "", " ".join(x for x in cs if x))
        if c and not set(c) <= set("-| "): rows.append(c)
    pno = int(re.search(r"_p(\d+)_", pics[0]).group(1))
    it = None
    for x in analyse(pno)[0]:
        if x.kind == "table" and re.search(r"TABLE\s+" + re.escape(lab) + r"(?!\d)", " ".join(s["text"] for l in x.blocks[0]["lines"] for s in l["spans"])): it = x
    if it is None: raise U("table not found on its page")
    own = [sp for sp in A.page_lines(pno, pymupdf.Rect(-1e4, -1e4, 1e4, 1e4), it.blocks[1:]) if letters("".join(s["text"] for s in sp))]
    base = lambda sp: max(sp, key=lambda s: s["size"])["origin"][1]
    own.sort(key=lambda sp: (round(base(sp), 1), sp[0]["bbox"][0]))
    B = [dict(t="".join(s["text"] for s in sp).strip(), x=firstx(sp, pno), x1=max(s["bbox"][2] for s in sp), y=base(sp),
              size=max(s["size"] for s in sp), bold=A._bold(sp)) for sp in own]
    main = min(8.06, max(b["size"] for b in B))
    # keep PDF lines until the rows' words are used up; trailing rows that are notes leave the grid
    allr = letters("".join(rows)); body = []; acc = ""
    for b in B:
        if len(acc) >= len(allr): break
        body.append(b); acc += letters(b["t"])
    if acc != allr:
        sm = difflib.SequenceMatcher(None, allr, acc, autojunk=False)
        raise U("words differ " + str([(allr[a:b][:50], acc[c:d][:50]) for o, a, b, c, d in sm.get_opcodes() if o != "equal"][:3]))
    k = len(body)
    for i, b in enumerate(body):
        if b["size"] < main - 0.4 or b["t"].startswith(NW) and b["size"] < main - 0.1: k = i; break
    for i, b in enumerate(body):   # same size as body but a note word near the end
        if i < k and b["t"].startswith(("Abbreviation", "Source:", "Note:")): k = i; break
    notes_n = len(letters("".join(b["t"] for b in body[k:])))
    body, nb = body[:k], body[k:]
    if not body: raise U("no body")
    items = []; flags = []
    for i, b in enumerate(body):
        if items:
            p = body[i - 1]; q = items[-1]; g = (b["y"] - p["y"]) / b["size"]
            if g < 0.35 and b["x"] - p["x1"] > 14: flags.append("second column at: " + b["t"][:30])
            if 1.24 < g < 1.38: flags.append(f"gap {g:.2f} at: {b['t'][:30]}")
            if g <= 1.3 and b["x"] >= q["x"] - 4 and b["bold"] == p["bold"]:
                q["t"] += b["t"]; q["n"] += 1; continue
            if g <= 1.22 and b["bold"] == p["bold"]: flags.append("tight gap: " + b["t"][:30])
        items.append(dict(t=b["t"], x=b["x"], bold=b["bold"], n=1))
    xs = A.merge([q["x"] for q in items], 4.5)
    lvl = lambda x: min(range(len(xs)), key=lambda i: abs(xs[i] - x))
    if any(b_ - a_ > 16 for a_, b_ in zip(xs, xs[1:])): flags.append("edges far apart " + str([round(v) for v in xs]))
    prev = 0
    for q in items:
        q["d"] = lvl(q["x"])
        if q["d"] > prev + 1: flags.append("level jump: " + q["t"][:30])
        prev = q["d"]
    # cut the md stream at the item ends (\x00 = md row boundary, dropped or turned into a space)
    stream = "\x00".join(rows); cuts = []; n = 0
    for q in items: n += len(letters(q["t"])); cuts.append(n)
    total = n; segs = []; cur = 0; cnt = 0; j = 0; ci = 0
    while j < len(stream) and ci < len(cuts):
        m = TAG.match(stream, j)
        if m: j = m.end(); continue
        if letters(stream[j]): cnt += 1
        j += 1
        if cnt == cuts[ci]:
            while True:
                m = re.compile(r"</(?:sup|sub|i|b)>|\*\*(?=\s|\x00|$)").match(stream, j)
                if not m: break
                j = m.end()
            if j < len(stream) and not re.match(r"\s|\x00|<br>", stream[j:]): raise U("item ends inside a word: " + stream[max(0, j - 20):j + 10])
            segs.append(stream[cur:j]); cur = j; ci += 1
    tail = stream[cur:]
    joins = 0; out = []
    for s in segs:
        s = re.sub(r"^(?:\s|\x00|<br>)+|(?:\s|\x00|<br>)+$", "", s)
        for m in re.finditer(r"(\S*)(\x00|<br>)\s*(\S*)", s):
            if m.group(2) == "\x00": joins += 1
            if m.group(1).endswith("-"): flags.append(f"hyphen join {m.group(1)} {m.group(3)}")
        s = re.sub(r"\s*(?:\x00|<br>)\s*", " ", s)
        if s.count("**") % 2: raise U("odd ** in: " + s[:40])
        out.append(s)
    if len(out) != len(items): raise U(f"{len(out)} pieces for {len(items)} items")
    grid = []; nb_ = nl = 0
    for s, q in zip(out, items):
        bold0 = "**" in s
        if q["bold"]: s = "**" + s.replace("**", "") + "**"; nb_ += not bold0
        nl += q["d"] > 0
        grid.append("| " + "&emsp;" * q["d"] + s + " |")
    notes = [x for x in re.split(r"\x00", tail.strip("\x00 ")) if x.strip()]
    if len(letters("".join(notes))) != notes_n: raise U("note words do not line up")
    new = L[ti] + "\n\n|  |\n|---|\n" + "\n".join(grid) + ("\n\n" + "\n".join(notes) if notes else "")
    if letters(new.replace("|", "").replace("---", "")) != letters(old.replace("|", "").replace("---", "")): raise U("letter order changed")
    nsplit = len(items) - (len(rows) - len(notes)) + joins
    same = not (nl or nb_ or joins or nsplit or notes or len([1 for a in L[ti+1:last+1] if a.startswith("**")]))
    json.dump(dict(old=old, new=new, flags=flags, same=same, nl=nl, nb=nb_, joins=joins, nsplit=nsplit, notes=len(notes), xs=xs), open(f"{T}/geo_old/r_{lab}.json", "w", encoding="utf-8"), ensure_ascii=False)
    return ("FLAG" if flags else "SAME" if same else "CHANGE", f"edges {[round(v) for v in xs]} indented {nl} bold+ {nb_} splits {nsplit} joins {joins} notes {len(notes)} {' ; '.join(flags[:4])}")

if __name__ == "__main__":
    labs = sys.argv[2:]
    if labs and labs[0][0] == "@": labs = open(labs[0][1:]).read().split()
    os.makedirs(T + "/geo", exist_ok=True)
    with open(sys.argv[1], "w", encoding="utf-8", newline="\n") as o:
        for t in labs:
            try: v, w = do(t)
            except U as e: v, w = "UNSURE", str(e)
            except Exception as e: v, w = "ERROR", f"{type(e).__name__}: {e}"
            o.write(f"{t}\t{v}\t{w}\n"); o.flush()
