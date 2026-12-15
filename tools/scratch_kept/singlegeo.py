# python singlegeo.py LABEL [--write out.md]
# For a one-column table: read every printed line's left edge, bold font and spacing from the PDF,
# group lines into items (a new item = bigger gap than a wrap, or a different left edge),
# and rebuild the md grid with levels (&emsp;) from the left edges and ** for all-bold items.
# The md text itself is kept (only split / indented / bolded). Prints a verdict line.
import sys, os, re, glob, json
R = r"C:/Users/ppriy/Downloads/harrison-study"
sys.path.insert(0, R + "/tools")
import pymupdf
from layout import analyse
import auto_table as A

lab = sys.argv[1]
ch = int(lab.split("-")[0])
f = glob.glob(f"{R}/tables/*/ch{ch:03d}_table{lab}.md")[0]
pics = glob.glob(f"{R}/images/*/ch{ch:03d}_p*_table{lab}.png")
L = open(f, encoding="utf-8").read().split("\n")
i0 = next(i for i, l in enumerate(L) if l.startswith("|")); i1 = i0
while i1 < len(L) and L[i1].startswith("|"): i1 += 1
rest = [l for l in L[i1:] if l.startswith("|")]
rows = []
for l in L[i0:i1]:
    c = l.strip().strip("|").strip()
    if c and not set(c) <= set("-| "):
        rows.append(c)
notes = []
while rows and any(re.sub(r"^\*+","",rows[-1]).startswith(w) for w in ("Note", "Abbreviation", "Source", "Data from", "Adapted", "Reproduced", "Modified", "Key:", "Courtesy", "Based on")):
    notes.insert(0, rows.pop())
def letters(t):
    t = re.sub(r"<[^>]+>|&emsp;|\*\*|\s", "", t)
    return t
def firstx(sp):
    # left edge of the first visible character (indents are drawn with blank em-space spans)
    s0 = next(s for s in sp if s["text"].strip())
    n = len(s0["text"]) - len(s0["text"].lstrip())
    return s0["bbox"][0] + (s0["bbox"][2] - s0["bbox"][0]) * n / len(s0["text"])
def say(v, why):
    print(f"{lab}\t{v}\t{why}"); sys.exit(0)
if len(pics) != 1 or rest:
    say("UNSURE", f"{len(pics)} pictures / {len(rest)} extra grid lines")
pno = int(re.search(r"_p(\d+)_", pics[0]).group(1))
order, _ = analyse(pno)
it = None
for x in order:
    if x.kind == "table":
        cap = " ".join(s["text"] for l in x.blocks[0]["lines"] for s in l["spans"])
        if re.search(r"TABLE\s+" + re.escape(lab) + r"\b", cap):
            it = x
if it is None:
    say("UNSURE", "table not found on its page")
own = A.page_lines(pno, pymupdf.Rect(-1e4, -1e4, 1e4, 1e4), it.blocks[1:])
base = lambda sp: max(sp, key=lambda s: s["size"])["origin"][1]
own.sort(key=lambda sp: (round(base(sp), 1), sp[0]["bbox"][0]))
body = []
for sp in own:
    t = "".join(s["text"] for s in sp).strip()
    if not t: continue
    if any(t.startswith(w) for w in A.NOTE_WORDS) or re.match(r"^[a-z*†‡§]\s?[A-Z]", t) and sp[0]["size"] < 8:
        break
    body.append(dict(t=t, x=firstx(sp), blank=not sp[0]["text"].strip(), y=base(sp), size=max(s["size"] for s in sp), bold=A._bold(sp)))
# lines of the body must cover exactly the rows' letters
allr = letters("".join(rows)); allb = letters("".join(b["t"] for b in body))
if allr != allb:
    if allb.startswith(allr):
        body2 = []; acc = ""
        for b in body:
            if len(letters(acc)) >= len(allr): break
            body2.append(b); acc += b["t"]
        body = body2
        if letters("".join(b["t"] for b in body)) != allr:
            say("UNSURE", "PDF lines and rows differ")
    else:
        import difflib
        sm = difflib.SequenceMatcher(None, allr, allb, autojunk=False)
        say("UNSURE", "PDF lines and rows differ " + str([(allr[a:b][:60], allb[c:d][:60]) for o, a, b, c, d in sm.get_opcodes() if o != "equal"][:4]))
# group lines into items
xs = A.merge([b["x"] for b in body], 4.5)
lvl = lambda x: min(range(len(xs)), key=lambda i: abs(xs[i] - x))
if len(xs) > 1 and max(b - a for a, b in zip(xs, xs[1:])) > 30:
    say("UNSURE", "left edges far apart (second column?) " + str([round(v) for v in xs]))
items = []
for i, b in enumerate(body):
    if items:
        p = body[i - 1]
        gap = b["y"] - p["y"]
        wrap = not (b["blank"] and lvl(b["x"]) > 0 and gap >= 1.22 * b["size"]) and gap < 1.3 * b["size"] and lvl(b["x"]) >= lvl(items[-1]["x"]) and b["bold"] == items[-1]["bold"]
        if wrap:
            items[-1]["t"] += " " + b["t"]; items[-1]["n"] += 1
            continue
    items.append(dict(t=b["t"], x=b["x"], bold=b["bold"], n=1))
# hanging wrap: a continuation printed deeper than its first line counts as a wrap (handled above)
# map items onto the md text by letter counts
mdtxt = " \x00 ".join(rows)  # \x00 = row boundary
out = []; pos = 0
flat = letters(" ".join(rows))
cuts = []; acc = 0
for itm in items:
    acc += len(letters(itm["t"])); cuts.append(acc)
# walk the md rows, cutting text at item boundaries
segs = []
rowcuts = []; acc = 0
for r in rows:
    acc += len(letters(r)); rowcuts.append(acc)
if not set(rowcuts) <= set(cuts):
    say("UNSURE", "a printed item is split over two md rows")
# split each row into its items
def split_at(text, n):
    k = 0
    for j, ch_ in enumerate(text):
        if k == n:
            return text[:j].rstrip(), text[j:].lstrip()
        if letters(ch_) and not re.match(r"<|&|\*", ch_):
            pass
    return None
newrows = []
ci = 0; startc = 0
for r, rc in zip(rows, rowcuts):
    parts = []; cur = r; base_c = startc
    while ci < len(cuts) and cuts[ci] < rc:
        need = cuts[ci] - base_c
        # cut cur after `need` letters, at a space
        k = 0; j = 0; tag = False
        while j < len(cur) and k < need:
            if cur[j] == "<": tag = True
            if not tag and not cur[j].isspace() and cur[j] != "*" and cur.startswith("&emsp;", j) is False: k += 1
            if cur[j] == ">": tag = False
            j += 1
        # include closing tags right after
        m = re.match(r"(</[^>]+>)+", cur[j:])
        if m: j += m.end()
        if j < len(cur) and not cur[j].isspace() and not cur.startswith("<br>", j):
            say("UNSURE", "item boundary falls inside a word")
        parts.append(cur[:j].strip()); cur = re.sub(r"^(\s|<br>)+", "", cur[j:]); base_c = cuts[ci]; ci += 1
    parts.append(cur.strip()); ci += 1; startc = rc
    newrows += [re.sub(r"(<br>|\s)+$", "", p_) for p_ in parts]
assert len(newrows) == len(items), (len(newrows), len(items))
grid = ["|  |", "|---|"]
nlev = nbold = 0
for t, itm in zip(newrows, items):
    d = lvl(itm["x"]); nlev += d > 0
    if itm["bold"] and not t.startswith("**"):
        t = "**" + t + "**"; nbold += 1
    grid.append("| " + "&emsp;" * d + t + " |")
nsplit = len(items) - len(rows)
if notes: grid += [""] + notes
if nlev == 0 and nbold == 0 and nsplit == 0 and not notes:
    say("SAME", f"{len(rows)} rows, one left edge, no bold change")
if "--write" in sys.argv:
    open(sys.argv[sys.argv.index("--write") + 1], "w", encoding="utf-8", newline="\n").write("\n".join(grid) + "\n")
say("CHANGE", f"left edges {[round(v) for v in xs]} levels {len(xs)} ({nlev} indented), bold {nbold}, splits {nsplit}, notes out {len(notes)}")
