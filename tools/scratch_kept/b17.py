import sys,glob; sys.path.insert(0,"C:/Users/ppriy/AppData/Local/Temp"); import rec
f=glob.glob(rec.R+"/tables/*/*table118-5.md")[0]; s=open(f,encoding="utf8").read(); L=s.split("\n")
i=next(i for i,l in enumerate(L) if l.startswith("| Fever")); j=next(i for i,l in enumerate(L) if l.startswith("| Rash | <2/3"))
L[j:j+1]=["| Rash | <2/3 of the body within 2–3 h | Minor allergy |","|  | >2/3 of the body during or within 2–3 h | Severe allergy |","|  | >2/3 of the body within 5 min<br>Associated with dyspnea and shock | Anaphylaxis |"]
L[i:i+1]=["| Fever (≥38°C) | +1–2°C within 4 h | FNHTR<br>Anti-HLA immunization and cognate Ag in the blood product<br>TRALI (with dyspnea at the forefront) |",
"|  | +1–2°C within 15 min +/–:<br>• Chills<br>• Dyspnea<br>• Hypotension<br>• Digestive disorders<br>• Disseminated intravascular coagulation<br>• Hemoglobinuria | Transfusion-transmitted bacterial infection<br>Hemolysis |",
"|  | >2°C | Transfusion-transmitted bacterial infection |"]
rec.record([(f,"118-5",s,"\n".join(L))],"one row per printed group (from the picture)","compared with the picture; fever and rash rows split as printed")
