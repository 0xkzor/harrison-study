# crop1.py out page "text to find" h  -> strip of the page around that text (200 dpi), several triples
import sys; sys.path.insert(0,"C:/Users/ppriy/Downloads/harrison-study/tools"); import layout,pymupdf
from PIL import Image; import io
D=layout._pdf(); o=sys.argv[1]; A=sys.argv[2:]; ims=[]
for p,t,h in zip(A[::3],A[1::3],A[2::3]):
    pg=D[int(p)-1]; r=pg.search_for(t)
    if not r: print("no",t); continue
    r=r[0]; px=pg.get_pixmap(dpi=170,clip=pymupdf.Rect(30,r.y0-8,590,r.y0+float(h))); ims.append(Image.open(io.BytesIO(px.tobytes("png"))).convert("RGB"))
c=Image.new("RGB",(max(i.width for i in ims),sum(i.height+10 for i in ims)),"red"); y=0
for i in ims: c.paste(i,(0,y)); y+=i.height+10
c.save("look/"+o); print(c.size)
