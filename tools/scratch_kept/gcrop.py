import json,pymupdf
cfg=json.load(open("C:/Users/ppriy/Downloads/harrison-study/tools/config.json",encoding="utf-8")); d=pymupdf.open(cfg["pdf"])
H=json.load(open("greek_hits.json",encoding="utf-8"))
def sheet(hs,name,cols=2,w=190):
    rows=(len(hs)+cols-1)//cols; o=pymupdf.open(); p=o.new_page(width=cols*(w+45),height=rows*19)
    for n,(pg,f,c,bb,a,b) in enumerate(hs):
        x=(n%cols)*(w+45); y=(n//cols)*19; cx=(bb[0]+bb[2])/2; cy=(bb[1]+bb[3])/2
        pr=d[pg-1].rect; x0=max(0,min(cx-w/2,pr.width-w))
        clip=pymupdf.Rect(x0,cy-8.5,x0+w,cy+8.5)
        p.insert_text((x+1,y+11),f"{pg}{c}" if ord(c)<128 else f"{pg}u{ord(c):x}",fontsize=7)
        p.show_pdf_page(pymupdf.Rect(x+42,y+1,x+42+w,y+18),d,pg-1,clip=clip)
        sx=x+42+(cx-x0); p.draw_line((sx,y+0),(sx,y+2),color=(1,0,0),width=1)
    p.get_pixmap(dpi=150).save(name); print(name,len(hs))
bold=[h for h in H if h[1] in("SymbolBold","SymbolBoldItalic") and h[2]!="*"]
sheet(bold[:46],"g1.png"); sheet(bold[46:],"g2.png")
odd=[h for h in H if h[1] in("Symbol","Symbol-Italic") and h[2] in "®∂Κ\uf8e8~(-"]
sheet(odd,"g3.png")
pl=[h for h in H if h[1] in("Symbol","Symbol-Italic","Symbol-SC700") and (h[2] in "abdgkD%2" or h[2]=="∆")]
sheet(pl,"g4.png",3,130)
