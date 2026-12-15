# whole.py TABLE specfile "note" [--dry]: replace the table from its title line to its last grid line
# with title + a one-column grid built from the spec ("depth text" per line). Letters must match.
import sys,glob,re,subprocess
lab,spec,note=sys.argv[1:4]; dry="--dry" in sys.argv
ROOT="C:/Users/ppriy/Downloads/harrison-study"
ch=int(lab.split('-')[0]); f=glob.glob(ROOT+'/tables/*/ch%03d_table%s.md'%(ch,lab))[0]
L=open(f,encoding='utf8').read().split('\n')
ti=next(i for i,l in enumerate(L) if l.startswith('**TABLE '+lab+' '))
last=max(i for i,l in enumerate(L) if l.startswith('|'))
old="\n".join(L[ti:last+1])
new=[L[ti],"","|  |","|---|"]
for l in open(spec,encoding='utf8').read().strip().split("\n"):
    d,t=l.split(" ",1); new.append("| "+"&emsp;"*int(d)+t+" |")
new="\n".join(new)
W=lambda t: __import__('collections').Counter(re.sub(r"<br>|&emsp;|<sup>|</sup>|<sub>|</sub>|\*\*|\||---|\s|\*\(added:[^)]*\)\*","",t))
a,b=W(old),W(new)
if a!=b: print("LETTERS DIFFER: only old",dict(a-b),"only new",dict(b-a)); sys.exit(1)
print("ok")
if not dry: subprocess.run([sys.executable,"-I","-X","utf8",ROOT+"/tools/addfix.py",lab,"FIXED",note,old,new],check=True,cwd=ROOT)
