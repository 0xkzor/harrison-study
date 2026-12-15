import sys; sys.path.insert(0,"C:/Users/ppriy/AppData/Local/Temp")
import resplit as R, glob
w="--write" in sys.argv; F=R.R+"/tables/05-infectious-diseases/ch229_table229-1"
E1=[40,140,240,364,474,531,582]; E2=[30,125,225,349,460,516,572]
for suf,p,e in (("",1784,E1),("_2",1785,E2),("_3",1786,E1),("_4",1787,E2),("_5",1788,E1),("_6",1789,E2)):
    print("=====",p); R.run(F+suf+".md","229-1",p,e,None,745,write=w,skip=("Amphotericin",),starts={"Folate antagonists":["Folate antagonists","Dihydrofolate","Pyrimethamine","Proguanil and","Trimethoprim","Dihydropteroate","Dapsone"]})
