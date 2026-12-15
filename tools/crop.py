"""Crop part of a page render (coords in PDF points) for visual checking.
python tools/crop.py PDFPAGE x0 y0 x1 y1 OUT.png [zoom]"""
import sys, os, json, pymupdf
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
pdf=json.load(open(os.path.join(ROOT,"tools","config.json"),encoding="utf-8"))["pdf"]
p=int(sys.argv[1]); r=pymupdf.Rect(*map(float,sys.argv[2:6])); out=sys.argv[6]
z=float(sys.argv[7]) if len(sys.argv)>7 else 300/72
d=pymupdf.open(pdf); d[p-1].get_pixmap(matrix=pymupdf.Matrix(z,z),clip=r).save(out); print(out)
