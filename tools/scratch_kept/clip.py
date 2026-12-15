from PIL import Image; import glob,re,collections
for f in sorted(glob.glob("C:/Users/ppriy/Downloads/harrison-study/images/*/*_table*.png")):
    i=Image.open(f).convert("RGB"); w,h=i.size; px=i.load()
    def ink(xs): return sum(1 for y in range(0,h,2) if min(min(px[x,y]) for x in xs)<235)/(h/2)
    r=ink([w-1]); l=ink([0])
    if r>.02 or l>.02: print(re.search(r"ch\d+_p\d+_table\S+",f)[0],w,h,"R%.2f L%.2f"%(r,l))
