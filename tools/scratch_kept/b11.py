import sys; sys.path.insert(0,"C:/Users/ppriy/AppData/Local/Temp")
from b7 import *
def pairs(s): return "\n".join("| "+" | ".join(x.strip() for x in l.split("=",1))+" |" if "=" in l else "| **"+l.strip()+"** |  |" for l in s.strip().split("\n"))
A=pairs("""Cell- or Organ-Specific Autoimmunity
Acetylcholine receptor=Myasthenia gravis
Actin=Chronic active hepatitis, primary biliary cirrhosis
Adenine nucleotide translator (ANT)=Dilated cardiomyopathy, myocarditis
β-Adrenoreceptor=Dilated cardiomyopathy
Aromatic l-amino acid decarboxylase=Autoimmune polyendocrine syndrome type 1 (APS-1)
Asialoglycoprotein receptor=Autoimmune hepatitis
Bactericidal/permeability-increasing protein (Bpi)=Cystic fibrosis vasculitides
Calcium-sensing receptor=Acquired hypoparathyroidism
Cholesterol side-chain cleavage enzyme (CYP11a)=Autoimmune polyglandular syndrome 1
Citrullinated proteins=Rheumatoid arthritis
Collagen type IV-α3-chain=Goodpasture’s syndrome
Cytochrome P450 2D6 (CYP2D6)=Autoimmune hepatitis
Desmin=Crohn’s disease, coronary artery disease
Desmoglein 1=Pemphigus foliaceus
Desmoglein 3=Pemphigus vulgaris
F-actin=Autoimmune hepatitis
GM gangliosides=Guillain-Barré syndrome
Glutamate decarboxylase (GAD65)=Type 1 diabetes, stiff-person syndrome
Glutamate receptor (GLUR)=Rasmussen encephalitis
H/K ATPase=Autoimmune gastritis
17-α-Hydroxylase (CYP17)=Autoimmune polyglandular syndrome 1
21-Hydroxylase (CYP21)=Addison’s disease
IA-2 (ICA512)=Type 1 diabetes
Insulin=Type 1 diabetes, insulin hypoglycemic syndrome (Hirata’s disease)
Insulin receptor=Type B insulin resistance, acanthosis, systemic lupus erythematosus
Intrinsic factor type 1=Pernicious anemia
Leukocyte function-associated antigen (LFA-1)=Treatment-resistant Lyme arthritis
Myelin-associated glycoprotein (MAG)=Polyneuropathy
Myelin-basic protein=Multiple sclerosis, demyelinating diseases
Myelin oligodendrocyte glycoprotein (MOG)=Multiple sclerosis
Myosin=Rheumatic fever
p-80-Collin=Atopic dermatitis
Pyruvate dehydrogenase complex-E2 (PDC-E2)=Primary biliary cirrhosis
Sodium iodide symporter (NIS)=Graves’ disease, autoimmune hypothyroidism
SOX-10=Vitiligo
Thyroid and eye muscle shared protein=Thyroid-associated ophthalmopathy
Thyroglobulin=Autoimmune thyroiditis
Thyroid peroxidase=Autoimmune Hashimoto’s thyroiditis
Thyrotropin receptor=Graves’ disease
Tissue transglutaminase=Celiac disease
Transcription coactivator p75=Atopic dermatitis
Tryptophan hydroxylase=Autoimmune polyglandular syndrome 1
Tyrosinase=Vitiligo, metastatic melanoma
Tyrosine hydroxylase=Autoimmune polyglandular syndrome 1
Systemic Autoimmunity
Adrenocorticotropic hormone (ACTH)=ACTH deficiency
Aminoacyl-tRNA histidyl synthetase=Myositis, dermatomyositis
AUTOANTIGEN *(added: the right half of the printed table starts here)*=AUTOIMMUNE DISEASES
Aminoacyl-tRNA synthetase (several)=Polymyositis, dermatomyositis
Cardiolipin=Systemic lupus erythematosus, antiphospholipid syndrome
Carbonic anhydrase II=Systemic lupus erythematosus, Sjögren’s syndrome, systemic sclerosis
Collagen (multiple types)=Rheumatoid arthritis, systemic lupus erythematosus, progressive systemic sclerosis
Centromere-associated proteins=Systemic sclerosis
DNA-dependent nucleoside-stimulated ATPase=Dermatomyositis
Fibrillarin=Scleroderma
Fibronectin=Systemic lupus erythematosus, rheumatoid arthritis, morphea
Glucose-6-phosphate isomerase=Rheumatoid arthritis
β2-Glycoprotein I (B2-GPI)=Primary antiphospholipid syndrome
Golgin (95, 97, 160, 180) heat shock protein=Sjögren’s syndrome, systemic lupus erythematosus, rheumatoid arthritis, various immune-related disorders
Hemidesmosomal protein 180=Bullous pemphigoid, herpes gestationis, cicatricial pemphigoid
Histone H2A-H2B-DNA=Systemic lupus erythematosus
IgE receptor=Chronic idiopathic urticaria
Keratin-8=Rheumatoid arthritis
Ku-DNA-protein kinase=Systemic lupus erythematosus
Ku-nucleoprotein La phosphoprotein (La 55-B)=Connective tissue syndrome Sjögren’s syndrome
Myeloperoxidase=Necrotizing and crescentic glomerulonephritis, systemic vasculitis
Proteinase 3 (PR3)=Granulomatosis with polyangiitis (Wegener’s), Churg-Strauss syndrome
RNA polymerase I–III (RNP)=Systemic sclerosis, systemic lupus erythematosus
Signal recognition protein (SRP54)=Polymyositis
Topoisomerase-1 (Scl-70)=Scleroderma, Raynaud’s syndrome
Tublin=Chronic liver disease, visceral leishmaniasis
Vimentin=Systemic autoimmune disease
Plasma Protein and Cytokine Autoimmunity
C1 inhibitor=Autoimmune C1 deficiency
C1q=Systemic lupus erythematosus, membrane proliferative glomerulonephritis
Cytokines (IL-1α, IL-1β, IL-6, TNF-α, IFN-γ IL17A, IL-17F, GM-CSF)=IL-1α, IL-1β: rheumatoid arthritis, systemic sclerosis, systemic lupus erythematosus; IL-6: bacterial infections; IFN-γ: bacterial infections, varicella-zoster virus reactivation; IL-17A, IL-17F: chronic mucocutaneous candidiasis; GM-CSF: pulmonary alveolar proteinosis, fungal infections
Factor II, factor V, factor VII, factor VIII, factor IX, factor X, factor XI, thrombin vWF=Prolonged coagulation time
Glycoprotein IIb/IIIg and Ib/IX=Autoimmune thrombocytopenia purpura
IgA=Immunodeficiency associated with systemic lupus erythematosus, pernicious anemia, thyroiditis, Sjögren’s syndrome, and chronic active hepatitis
Oxidized LDL (OxLDL)=Atherosclerosis
Cancer and Paraneoplastic Autoimmunity
Amphiphysin=Neuropathy, small-cell lung cancer
Cyclin B1=Hepatocellular carcinoma
DNA topoisomerase II=Liver cancer""")
B=pairs("""Desmoplakin=Paraneoplastic pemphigus
Gephyrin=Paraneoplastic stiff-person syndrome
Hu proteins=Paraneoplastic encephalomyelitis
Neuronal nicotinic acetylcholine receptor=Subacute autonomic neuropathy, cancer
p53=Cancer, systemic lupus erythematosus
p62 (IGF-II mRNA-binding protein)=Hepatocellular carcinoma (China)
AUTOANTIGEN *(added: the right half of the printed table starts here)*=AUTOIMMUNE DISEASES
Recoverin=Cancer-associated retinopathy
Ri protein=Paraneoplastic opsoclonus myoclonus ataxia
βIV spectrin=Lower motor neuron syndrome
Synaptotagmin=Lambert-Eaton myasthenic syndrome
Voltage-gated calcium channels=Lambert-Eaton myasthenic syndrome
Yo protein=Paraneoplastic cerebellar degeneration""")
H="| AUTOANTIGEN | AUTOIMMUNE DISEASES |\n|---|---|\n"
Y="wrapped lines had been stored as separate rows and two independent lists stood side by side; one row per autoantigen, left half first, then right half, under the printed group headings (compared with the picture)"
def whole(lab,n,first,last,new,why,tit=None,check=True):
    f=F(lab,n); o=open(f,encoding="utf8").read(); L=o.split("\n")
    a=[i for i,l in enumerate(L) if l.startswith(first)]; b=[i for i,l in enumerate(L) if l.startswith(last)]
    assert len(a)==1 and len(b)==1,(lab,a,b)
    t="\n".join(L[:a[0]]+new.split("\n")+L[b[0]+1:])
    if tit: assert t.count(tit[0])==1; t=t.replace(*tit)
    x,y=Counter("".join(rec.W(o))),Counter("".join(rec.W(t))); print("##",lab,n,"-",dict(x-y),"+",dict(y-x))
    if W: rec.record([(f,lab,o,t)],why,V,check)
if __name__=="__main__":
    whole("361-4",0,"| AUTOANTIGEN","| Aminoacyl-tRNA histidyl",H+A,Y+"; the title words were missing and were put back",("**TABLE 361-4**","**TABLE 361-4 Recombinant or Purified Autoantigens Recognized by Autoantibodies Associated with Human Autoimmune Disorders**"),False)
    whole("361-4",1,"| AUTOANTIGEN","| p62",H+B,Y)
    u="wrapped lines of one regimen had been stored as separate rows; one regimen per bullet, and the authors’ printed underlining put back with <u> (compared with the picture)"
    whole("154-1",0,"| Endovascular","|  | • Fosfomycin","""| Endovascular infections (including endocarditis) | • <u>Ampicillin<sup>b</sup> (12 g/d IV in divided doses q4h) plus ceftriaxone (2 g IV q12h)</u><br>• <u>Ampicillin<sup>b</sup> (12 g/d IV in divided doses q4h or by continuous infusion) or penicillin (18–30 mU/d IV in divided doses q4h or by continuous infusion) *plus* an aminoglycoside<sup>c</sup></u><br>• Vancomycin<sup>d</sup> (15 mg/kg IV per dose) plus an aminoglycoside<sup>c</sup><br>• High-dose daptomycin<sup>e</sup> ± another active agent<sup>f</sup><br>• Ampicillin<sup>b</sup> plus imipenem |
| Nonendovascular bacteremia<sup>g</sup> | • <u>Ampicillin<sup>b</sup> (12 g/d IV in divided doses q4h) or penicillin (18 mU/d IV in divided doses q4h) ± an aminoglycoside<sup>c</sup> or ceftriaxone</u><br>• Vancomycin<sup>d</sup> (15 mg/kg IV per dose)<br>• High-dose daptomycin<sup>e</sup> ± another active agent<sup>f</sup><br>• Linezolid (600 mg IV/PO q12h) |
| Meningitis | • <u>Ampicillin (20–24 g/d IV in divided doses q4h) or penicillin (24 mU/d IV in divided doses q4h) *plus* an aminoglycoside<sup>c,h</sup> and consider adding ceftriaxone (2 g IV q12h)</u><br>• Vancomycin (500–750 mg IV q6h)<sup>d</sup> *plus* an aminoglycoside<sup>c</sup> or rifampin<br>• Linezolid<br>• High-dose daptomycin<sup>e</sup> (plus intrathecal daptomycin) ± another active agent<sup>f</sup> |
| Urinary tract infections (uncomplicated) | • <u>Amoxicillin (500 mg PO q8h)</u><br>• Fosfomycin (3 g PO, one dose)<sup>i</sup><br>• Ampicillin (500 mg IV or PO q6h)<br>• Nitrofurantoin (100 mg PO q6h) |""",u)
    whole("154-2",0,"| Endovascular","|  | • Nitrofurantoin","""| Endovascular infections (including endocarditis) | • <u>High-dose daptomycin<sup>b</sup> plus another agent<sup>c</sup> ± an aminoglycoside<sup>d</sup></u><br>• Linezolid (600 mg IV q12h)<br>• High-dose ampicillin (if MIC is ≤64 μg/mL) ± an aminoglycoside<sup>d</sup> |
| Nonendovascular bacteremia<sup>e</sup> | • <u>High-dose daptomycin<sup>b</sup> ± another agent<sup>c</sup> ± an aminoglycoside<sup>d</sup></u><br>• Linezolid (600 mg IV q12h) |
| Meningitis | • <u>Linezolid (600 mg IV q12h) ± another CSF-penetrating active agent<sup>f</sup></u><br>• High-dose daptomycin<sup>b</sup> (plus intraventricular daptomycin) ± another CSF-penetrating active agent<sup>f,g</sup> |
| Urinary tract infections | • <u>Fosfomycin (3 g PO, one dose)<sup>h</sup></u><br>• Nitrofurantoin (100 mg PO q6h)<br>• Ampicillin or amoxicillin (2 g IV/PO q4–6h)<sup>i</sup> |""",u)
