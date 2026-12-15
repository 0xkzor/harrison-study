import json,glob
t=open(glob.glob('tables/*/ch129_table129-1.md')[0],encoding='utf8').read()
a=t.index('| CONDITION | TARGET'); b=t.index('2017.',t.index('Source: Adapted'))+5
rows=[("CONDITION","TARGET POPULATION(S) FOR ROUTINE USE"),("---","---"),("Pertussis","Children, adolescents, adults"),("Diphtheria","Children, adolescents, adults"),("Tetanus","Children, adolescents, adults"),("Poliomyelitis","Children"),("Measles","Children"),("Mumps","Children"),("Rubella, congenital rubella syndrome","Children"),("Hepatitis B","Children and high-risk adults"),
("Haemophilus influenzae type b infection","Children and high-risk adults"),("Hepatitis A","Children and high-risk adults"),
("Influenza","Children, adolescents, adults"),("Varicella","Children"),
("Pneumococcal disease","Children, older adults, and high-risk adults<sup>a</sup>"),
("Serogroups A, C, W, Y meningococcal disease","Adolescents and high-risk children and adults"),
("Serogroup B meningococcal disease","High-risk children and adults<sup>a</sup>"),("Rotavirus infection","Infants"),
("Human papillomavirus infection, cervical and anogenital cancers","Adolescents and young adults<sup>a</sup>"),
("Zoster","Older adults and high-risk adults"),("Respiratory syncytial virus","Infants, high-risk children, pregnant persons<sup>a</sup>"),
("COVID-19","Children, adolescents, adults"),
("Dengue","High-risk children (i.e., those living in endemic areas and with laboratory confirmation of prior infection)"),
("Mpox","High-risk adults")]
new="\n".join(f"|{x}|{y}|" if x=="---" else f"| {x} | {y} |" for x,y in rows)+"\n\n<sup>a</sup>Others in certain age groups may be vaccinated based on shared clinical decision-making."
notes=("<sup>a</sup>2023 reported cases unless otherwise specified (provisional as of February 2024). <sup>b</sup>An additional 12 type b infections are estimated to have occurred among 257 reports of H. influenzae infection caused by unknown types among children <5 years of age. "
"<sup>c</sup>Data from the CDC’s Viral Hepatitis Surveillance, 2021. <sup>d</sup>Unpublished data from the CDC’s Active Bacterial Core Surveillance, 2020. "
"<sup>e</sup>Data from the CDC’s New Vaccine Surveillance Network, 2021; U.S. rotavirus disease now has a biennial pattern. <sup>f</sup>Data from CDC’s varicella program, 2021.\n\n"
"Source: Adapted from SW Roush et al: JAMA 298:2155, 2007 and Morb Mortal Wkly Rep 65:924, 2017.")
to_old="| Varicella | 4,085,120 | 26,919<sup>f</sup> | 99 |"
fx=json.load(open('tools/table_fixes.json',encoding='utf8'))
fx.append({"table":"129-1","old":t[a:b],"new":new,"to":"129-2","to_old":to_old,"to_new":to_old+"\n\n"+notes,
 "why":"side-by-side with 129-2: 129-2's footnotes a-f and source were read into 129-1's last rows; 129-1 rows one per condition, notes + source moved to 129-2 (picture p. 1045)"})
json.dump(fx,open('tools/table_fixes.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print(repr(t[a:b][-400:]))
