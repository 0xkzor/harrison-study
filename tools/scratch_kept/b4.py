import sys; sys.path.insert(0,"C:/Users/ppriy/AppData/Local/Temp"); from b2 import *
A="ALL"; K=dict(para=True,auto=False)
go("124-5",starts={"Pneumonia":["Pneumonia","Inpatient, non","Inpatient, ICU","Hospital"],"Complicated intra":["Complicated","High-risk"]},**K)
