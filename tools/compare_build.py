"""compare_build.py OLD NEW: what a light rebuild changed (book/*.md): characters, floats, paragraphs."""
import sys, glob, re, os, collections
old, new = sys.argv[1:3]
F = re.compile(r"<!-- float -->.*?<!-- /float -->|<!-- added: footnote.*?<!-- /float -->", re.S)
bare = lambda t: re.sub(r"\s|\[p\. \w+\]|^#+ |<!--.*?-->", "", t, flags=re.M)
ch = collections.defaultdict(lambda: ["", ""])
for k, d in enumerate((old, new)):
    for f in sorted(glob.glob(d + "/book/*.md")):
        ch[re.match(r"ch(\w+?)_", os.path.basename(f))[1]][k] += open(f, encoding="utf8").read() + "\n\n"
names = [{os.path.basename(f) for f in glob.glob(d + "/book/*.md")} for d in (old, new)]
print("files only old", sorted(names[0] - names[1]), "only new", sorted(names[1] - names[0]))
c = collections.Counter()
for k, (a, b) in ch.items():
    ca, cb = collections.Counter(bare(a)), collections.Counter(bare(b))
    if ca != cb: c["chars"] += 1; print("CHARS", k, dict(ca - cb), dict(cb - ca))
    fa, fb = collections.Counter(bare(x) for x in F.findall(a)), collections.Counter(bare(x) for x in F.findall(b))
    if fa != fb:
        c["floats"] += 1; print("FLOATS", k, [x[:90] for x in (fa - fb)], "=>", [x[:90] for x in (fb - fa)])
    ra, rb = bare(F.sub("", a)), bare(F.sub("", b))
    if ra != rb: c["text order"] += 1; print("ORDER", k, next(ra[max(0,i-30):i+40] for i in range(len(ra)) if ra[i:i+1] != rb[i:i+1]))
print(dict(c), len(ch), "chapters")
