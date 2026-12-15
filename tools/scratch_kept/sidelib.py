import sys,re,collections; sys.path.insert(0,"C:/Users/ppriy/Downloads/harrison-study/tools"); import layout
d=layout._pdf()
def spans(p):
    """rotated spans turned upright: x to the right, y down"""
    o=[]; pd=layout.load_page(p) if 0 else d[p-1].get_text("dict")
    for b in pd["blocks"]:
        for l in b.get("lines",[]):
            if round(l["dir"][1])!=-1: continue
            for s in l["spans"]:
                if not s["text"].strip(): continue
                x0,y0,x1,y1=s["bbox"]; o.append(dict(t=s["text"],x0=783-y1,x1=783-y0,y0=x0,y1=x1,base=s["origin"][0],size=s["size"],font=s["font"].split("+")[-1],color=s["color"]))
    return o
def rules(p):
    H=[];V=[]
    for g in d[p-1].get_drawings():
        for it in g["items"]:
            if it[0]=="re": r=it[1]
            elif it[0]=="l":
                a,b=it[1],it[2]; import pymupdf; r=pymupdf.Rect(min(a.x,b.x),min(a.y,b.y),max(a.x,b.x),max(a.y,b.y))
            else: continue
            X0,X1,Y0,Y1=783-r.y1,783-r.y0,r.x0,r.x1
            if X1-X0<1.6 and Y1-Y0>4: V.append((round((X0+X1)/2,1),round(Y0,1),round(Y1,1)))
            elif Y1-Y0<3.2 and X1-X0>8: H.append((round((Y0+Y1)/2,1),round(X0,1),round(X1,1)))
            elif X1-X0>=8 and Y1-Y0>=4: H.append((round(Y0,1),round(X0,1),round(X1,1),"f")); H.append((round(Y1,1),round(X0,1),round(X1,1),"f"))
    return sorted(set(H)),sorted(set(V))
P=[166,167,168,643,949,950,953,1448,1609,2045,2140,2181,2643,2644,2819,3147,3368,3371,3372,3395,3396,3397,3589,3725,3872,3922,3955]
if __name__=="__main__":
    for p in P:
        S=spans(p); H,V=rules(p); S.sort(key=lambda s:(round(s["base"]),s["x0"]))
        print(p,len(S),"H",len(H),"Vx",sorted({v[0] for v in V})[:14],"|"," ".join(s["t"].strip() for s in S)[:130])
