import sys; sys.path.insert(0,"C:/Users/ppriy/AppData/Local/Temp"); from b2 import *
A="ALL"
go("463-1",para=True,starts={"Fluoxetine":A,"Amitriptyline":A,"Venlafaxine":A,"Bupropion":A,"Phenelzine":A})
go("441-4",para=True,wk=1.2,starts={"Ergotamine":A,"Opioids":A,"Naproxen":A,"Metoclopramide":A})
G=" *(added: printed once for the rows down to %s)*"
edit("463-1",0,[("akathisia rare |","akathisia rare"+G%"Escitalopram"+" |"),("sedation; weight gain |","sedation; weight gain"+G%"Desipramine"+" |")],"note which rows the shared text covers")
