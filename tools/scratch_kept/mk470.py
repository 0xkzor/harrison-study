import re,glob
P="C:/Users/ppriy/Downloads/harrison-study/tables/14-poisoning-drug-overdose-and-envenomation/ch470_table470-4%s.md"
SP={ # (part, first cell start) -> {col: text}
("","Sympathomimetics"):{1:"α<sub>1</sub>-Adrenergic agonists (decongestants): phenylephrine, phenylpropanolamine<br>β<sub>2</sub>-Adrenergic agonists (bronchodilators): albuterol, terbutaline<br>Nonspecific adrenergic agonists: amphetamines, cocaine, ephedrine"},
("_2","Mushrooms"):{1:"*Amanita muscaria* and *A. pantherina*, henbane, jimson weed, nightshade"},
("_3","β-Adrenergic"):{1:"Cardioselective (β<sub>1</sub>) blockers: atenolol, esmolol, metoprolol<br>Nonselective (β<sub>1</sub> and β<sub>2</sub>) blockers: nadolol, propranolol, timolol<br>Partial β agonists: acebutolol, pindolol<br>α<sub>1</sub> Antagonists: carvedilol, labetalol<br>Membrane-active agents: acebutolol, propranolol, sotalol"},
("_4","GABA"):{1:"γ-Hydroxybutyrate (sodium oxybate; GHB), γ-butyrolactone (GBL), 1,4-butanediol"},
("_6","Membrane"):{1:"Amantadine, antiarrhythmics (class I and III agents; some β blockers), antipsychotics (see above), antihistamines (particularly diphenhydramine), carbamazepine, local anesthetics (including cocaine), opioids (meperidine, propoxyphene), orphenadrine, quinoline antimalarials (chloroquine, hydroxychloroquine, quinine), cyclic antidepressants (see above)"},
("_3","Acetylcholinesterase"):{0:"Acetylcholinesterase inhibitors<br>Muscarinic agonists<br>Nicotinic agonists",
 1:"Carbamate insecticides (aldicarb, carbaryl, propoxur) and medicinals (neostigmine, physostigmine, tacrine); nerve gases (sarin, soman, tabun, VX); organophosphate insecticides (diazinon, chlorpyrifos-ethyl, malathion)<br>Bethanechol, mushrooms (*Boletus, Clitocybe, Inocybe* spp.), pilocarpine<br>Lobeline, nicotine (tobacco)"},
("_4","Anticonvulsants"):{0:"Anticonvulsants<br>Barbiturates<br>Benzodiazepines"}}
BRK={"_3":[" Stimulation of CNS and postganglionic"," Stimulation of preganglionic"],
"_4":[" Short-acting:"," Long-acting:"," Ultrashort-acting:"," Pharmacologically related"," Delayed absorption"," Myoclonus, seizures"," Tachyarrhythmias can also"," Hemodialysis and hemoperfusion may be"," See above and below for"]}
H={"Stimulated","Depressed","Discordant"}
for s in ("","_2","_3","_4","_5","_6"):
    out=[]
    for l in open(P%s,encoding="utf8").read().split("\n"):
        if not l.startswith("|") or l.startswith("|--"): continue
        c=[x.strip() for x in l.strip()[1:-1].split("|")]; ne=[x for x in c if x]
        first=not out
        if first: r=ne; assert len(r)==5
        elif len(ne)==1: r=[ne[0]]+[""]*4
        else:
            tail=c[-3:]; assert all(tail),(s,c[0]); mid=" ".join(x for x in c[1:-3] if x)
            r=[c[0],mid]+tail
            r=[x.replace("<br>"," ") for x in r]
            for k in BRK.get(s,[]):
                r=[x.replace(k,"<br>"+k[1:]) for x in r]
            r=[x.replace("nitro-and nitroso","nitro- and nitroso").replace("; either labetalol","; *either* labetalol").replace("activity, or phentolamine","activity, *or* phentolamine") for x in r]
            for (p,k),v in SP.items():
                if p==s and c[0].startswith(k):
                    for i,t in v.items(): r[i]=t
            if r[0]: r[0]="&emsp;"+r[0].replace("<br>","<br>&emsp;")
        out.append("| "+" | ".join(r)+" |")
        if first: out.append("|"+"---|"*5)
    open(f"n470{s}.md","w",encoding="utf8").write("\n".join(out))
