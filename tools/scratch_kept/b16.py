import sys,glob; sys.path.insert(0,"C:/Users/ppriy/AppData/Local/Temp"); import rec
R=rec.R; V="compared with the picture by eye: every cell right"
def go(name,lab,reps,why):
    f=glob.glob(R+"/tables/*/"+name)[0]; s=n=open(f,encoding="utf8").read()
    for a,b in reps:
        assert n.count(a)==1,(lab,n.count(a),a[:60]); n=n.replace(a,b)
    rec.record([(f,lab,s,n)],why,V)
W="printed rows that were joined into one row split as printed"
go("ch118_table118-1_2.md","118-1",[
 ("plasma elective filtration<br>Pathogen reduction: Nucleic acid cross-linker and/or UV illumination or solvent detergent treatment (most often on pooled products)<br>Lyophilization<br>Irradiation (mandatory) | Reduction of fever and chills<br>Reduction of intracellular pathogens (including CMV)<br>Reduction of alloimmunization<br>Reduction of transfusion-transmitted infections<br>To facilitate transportation and storage, as well as immediate availability, in remote locations<br>Prevention of GVHD | ≤650 mL<br>≤2.10<sup>10</sup> granulocytes | Room temperature<br>≤24 h after the end of collection |",
  "plasma elective filtration | Reduction of fever and chills<br>Reduction of intracellular pathogens (including CMV)<br>Reduction of alloimmunization | ≤650 mL<br>≤2.10<sup>10</sup> granulocytes | Room temperature<br>≤24 h after the end of collection |\n|  |  | Pathogen reduction: Nucleic acid cross-linker and/or UV illumination or solvent detergent treatment (most often on pooled products) | Reduction of transfusion-transmitted infections |  |  |\n|  |  | Lyophilization | To facilitate transportation and storage, as well as immediate availability, in remote locations |  |  |\n|  |  | Irradiation (mandatory) | Prevention of GVHD |  |  |")],W)
go("ch107_table107-2.md","107-2",[
 ("| PRCA (see Table 107-4)<br>Neutropenia/agranulocytosis<br>Idiopathic<br>Drugs, toxins<br>LGL<br>Pure white cell aplasia (+/– thymoma)<br>Thrombocytopenia<br>Drugs, toxins<br>Acquired amegakaryocytic thrombocytopenia | Congenital PRCA (Diamond-Blackfan anemia)<br>Kostmann syndrome<br>Shwachman-Diamond syndrome<br>Reticular dysgenesis<br>Amegakaryocytic thrombocytopenia<br>Thrombocytopenia with absent radii<br>Other rare germline mutations |",
 "| PRCA (see Table 107-4) | Congenital PRCA (Diamond-Blackfan anemia) |\n| Neutropenia/agranulocytosis |  |\n| &emsp;Idiopathic | Kostmann syndrome |\n| &emsp;Drugs, toxins | Shwachman-Diamond syndrome |\n| &emsp;LGL | Reticular dysgenesis |\n| &emsp;Pure white cell aplasia (+/– thymoma) |  |\n| Thrombocytopenia |  |\n| &emsp;Drugs, toxins | Amegakaryocytic thrombocytopenia |\n| &emsp;Acquired amegakaryocytic thrombocytopenia | Thrombocytopenia with absent radii |\n|  | Other rare germline mutations |")]
 +[("| &emsp;%s"%x,"| &emsp;&emsp;%s"%x) for x in ["Regular effects","Idiosyncratic reactions","Epstein-Barr virus","Hepatitis (non-A","Parvovirus B19","HIV-1 (AIDS)","Eosinophilic fasciitis","Hypoimmuno","Large granular","Thymoma/thymic","Graft-versus-host"]],W+"; levels as printed")
go("ch085_table85-2.md","85-2",[
 ("| II | T1N2M0<br>T2N1M0<br>T3N0M0 | Node positive; invasion beyond mucosa but within wall<br>or<br>Node negative; extension through wall | 17 | 29 |","| II | T1N2M0<br>T2N1M0 | Node positive; invasion beyond mucosa but within wall<br>or | 17 | 29 |\n|  | T3N0M0 | Node negative; extension through wall |  |  |"),
 ("| IV | T4N2M0<br>T1-4N0-2M1 | Node positive; adherence to surrounding tissue<br>or<br>Distant metastases | 30 | 3 |","| IV | T4N2M0 | Node positive; adherence to surrounding tissue<br>or | 30 | 3 |\n|  | T1-4N0-2M1 | Distant metastases |  |  |")],W)
go("ch116_table116-3.md","116-3",[
 ("| DNA sequencing or<br>FISH if sequencing not available | t(11;14)<br>del(13)<br>Hyperdiploidy | del(17p) (20% cutoff) and/or TP53 mut<br>t(4;14)/t(14;16)/t(14;20) with 1q gain and/or 1p del<br>Del 1p + 1q gain or biallelic del 1p |",
  "| DNA sequencing or FISH if sequencing not available | t(11;14) | del(17p) (20% cutoff) and/or TP53 mut |\n|  | del(13) | t(4;14)/t(14;16)/t(14;20) with 1q gain and/or 1p del |\n|  | Hyperdiploidy | Del 1p + 1q gain or biallelic del 1p |")],W)
go("ch083_table83-6.md","83-6",[
 ("|  |  |  |  |  |  |\n|---|---|---|---|---|---|\n| T/M | Subcategory | N0 | N1 | N2 | N3 |\n","| T/M | Subcategory | N0 | N1 | N2 | N3 |\n|---|---|---|---|---|---|\n"),
 ("| T1<br><br> | T1a<br>T1b<br>T1c | IA1<br>IA2<br>IA3 | IIB<br>IIB<br>IIB | IIIA<br>IIIA<br>IIIA | IIIB IIIB IIIB |","| T1 | T1a | IA1 | IIB | IIIA | IIIB |\n|  | T1b | IA2 | IIB | IIIA | IIIB |\n|  | T1c | IA3 | IIB | IIIA | IIIB |"),
 ("| T2 | T2a<br>T2b | IB<br>IIA | IIB<br>IIB | IIIA<br>IIIA | IIIB<br>IIIB |","| T2 | T2a | IB | IIB | IIIA | IIIB |\n|  | T2b | IIA | IIB | IIIA | IIIB |"),
 ("| M1 | M1a<br>M1b<br>M1c | IVA<br>IVA<br>IVB | IVA<br>IVA<br>IVB | IVA<br>IVA<br>IVB | IVA<br>IVA<br>IVB |","| M1 | M1a | IVA | IVA | IVA | IVA |\n|  | M1b | IVA | IVA | IVA | IVA |\n|  | M1c | IVB | IVB | IVB | IVB |")],W)
d="• • • • • • • "; e="• • • • • • • • • "
go("ch407_table407-2.md","407-2",[
 (f"Age ≥60 years<br>{d}OR<br>{d}Menopause onset >10 years prior<br>{d}OR<br>{d}Moderate",f"Age ≥60 years<br>{d}OR {d}<br>Menopause onset >10 years prior<br>{d}OR {d}<br>Moderate"),
 (f"{e}OR<br>{e}Age ≥60",f"{e}OR {e}<br>Age ≥60")],"the dotted line around OR put back on its own line")
