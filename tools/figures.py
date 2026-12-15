"""Crop every figure of a chapter from its page at 200 DPI, and name the
embedded images that sit inside each figure.

python tools/figures.py CHAPTER
Writes images/chNNN_pPPPP_figX-Y.png (the whole figure, from the page render,
so vector drawings are included) and renames embedded images inside a figure
to images/chNNN_pPPPP_figX-Y_embNN.png. Embedded images outside any figure
are named images/chNNN_pPPPP_other_embNN.png. Fragments (<32 px) stay in
images/_fragments/. manifest.json is updated with every file.
"""
import sys, os, json, shutil
import pymupdf
from layout import analyse, ROOT

DPI = 200


def main():
    ch = sys.argv[1]
    cfg = json.load(open(os.path.join(ROOT, "tools", "chapters.json"), encoding="utf-8"))[ch]
    pdf = json.load(open(os.path.join(ROOT, "tools", "config.json"), encoding="utf-8"))["pdf"]
    man = json.load(open(os.path.join(ROOT, "manifest.json"), encoding="utf-8"))
    doc = pymupdf.open(pdf)
    owned = cfg.get("page_owner", {})   # images on shared pages: which chapter owns them
    for pno in range(cfg["first_pdf_page"], cfg["last_pdf_page"] + 1):
        page = doc[pno - 1]
        order, _ = analyse(pno)
        ent = man["pages"][str(pno)]
        ent.setdefault("figures", {})
        figs = [it for it in order if it.kind == "figure"]
        drawings = [pymupdf.Rect(d["rect"]) for d in page.get_drawings()]
        regions = []
        for it in figs:
            cap = pymupdf.Rect(it.caption["bbox"])
            band = pymupdf.Rect(max(cap.x0 - 12, 36), it.top - 2, min(cap.x1 + 12, 576), cap.y0 - 0.5)  # 36..576 = text area (side tabs excluded)
            parts = [pymupdf.Rect(b["bbox"]) for b in it.labels]
            for im in ent["images"]:
                for r in im.get("rects", []):
                    rr = pymupdf.Rect(r)
                    if rr.intersects(band):
                        parts.append(rr & band)
            parts += [r & band for r in drawings if r.intersects(band) and (r & band).get_area() > 0]
            crop = pymupdf.Rect(parts[0])
            for r in parts[1:]:
                crop |= r
            crop = (crop + (-4, -4, 4, 4)) & page.rect
            name = f"images/ch{ch}_p{pno:04d}_fig{it.label}.png"
            if any(n == name for n, _ in regions):   # same figure number twice on a page
                name = name.replace(".png", f"_{len(regions)+1}.png")
            page.get_pixmap(dpi=DPI, clip=crop).save(os.path.join(ROOT, name))
            regions.append((name, crop))
            ent["figures"][it.label] = {"file": name, "crop_pt": [round(v, 1) for v in crop],
                                        "caption_pt": [round(v, 1) for v in cap]}
            print("figure", it.label, "p", pno, name, [round(v) for v in crop])
        # name the embedded images
        k = 0
        for im in ent["images"]:
            if not im.get("file") or im.get("fragment"):
                continue
            owner = owned.get(f"{pno}:{im['xref']}", ch)
            k += 1
            inside = None
            for name, crop in regions:
                if any(pymupdf.Rect(r).intersects(crop) for r in im["rects"]):
                    inside = os.path.basename(name)[:-4]
            new = f"images/{inside}_emb{k:02d}.png" if inside else f"images/ch{owner}_p{pno:04d}_other_emb{k:02d}.png"
            old = os.path.join(ROOT, im["file"])
            if os.path.exists(old):
                shutil.move(old, os.path.join(ROOT, new))
            elif not os.path.exists(os.path.join(ROOT, new)):
                raise SystemExit(f"missing image file {im['file']}")
            im["file"] = new
            im["in_figure"] = inside
    json.dump(man, open(os.path.join(ROOT, "manifest.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
