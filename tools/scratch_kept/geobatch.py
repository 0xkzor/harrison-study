import sys,os,runpy,io,contextlib,traceback
T=os.path.dirname(os.path.abspath(__file__)); os.makedirs(T+"/geo",exist_ok=True)
labs=sys.argv[2:] or open(T+"/single_todo.txt").read().split()
with open(sys.argv[1],"a",encoding="utf-8",newline="\n") as o:
    for t in labs:
        sys.argv=["singlegeo.py",t,"--write",f"{T}/geo/g_{t}.md"]; b=io.StringIO()
        try:
            with contextlib.redirect_stdout(b): runpy.run_path(T+"/singlegeo.py",run_name="__main__")
        except SystemExit: pass
        except Exception as e: b.write(f"{t}\tERROR\t{type(e).__name__}: {e}\n")
        o.write(b.getvalue()); o.flush()
