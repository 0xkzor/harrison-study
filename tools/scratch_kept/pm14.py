import fitz,re,glob,unicodedata
N=lambda s:re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFKD',s.lower()))
import sys; sys.path.insert(0,"tools"); import layout
d=layout._pdf()
for x in "ch018_05:8 ch102_02:18 ch158_02:47 ch199_01:108 ch223_01:58 ch267_03:27 ch288_09:164 ch291_03:13 ch342_01:147 ch353_02:15 ch363_02:68 ch370_02:24 ch398_02:135 ch415_03:10".split():
    f,n=x.split(':');n=int(n);p=glob.glob(f'book/**/{f}_*.md',recursive=True)[0]
    L=open(p,encoding='utf8').read().split('\n')
    mk=None;infl=False;base=None
    for l in L[:n-1]:
        if '<!-- float -->' in l: base=mk
        for m in re.findall(r'\[p\. (\d+)\]',l): mk=int(m)
        if '/float' in l: mk=base
    t=L[n-1]; w=re.sub(r'\[p\. \d+\]','|',re.sub(r'<[^>]+>','',t)).split()
    chunks=[N(''.join(w[i:i+7])) for i in range(0,max(1,len(w)-6),7)]
    out=[]
    txt={q:N(d[q+43-1].get_text()) for q in range(mk-2,mk+4)}
    for c in chunks: out.append(''.join(str(q-mk)+',' for q in txt if c in txt[q]) or '?')
    print(x,'mark',mk,'inline',re.findall(r'\[p\. \d+\]',t),' | '.join(out)[:260])
