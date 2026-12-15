# index.md - what is in this repo

Source: *Harrison's Principles of Internal Medicine*, 22nd edition (PDF file
`Harrison's_Principles_of_İnternal_Medicine_22nd_edition_2_compressed.pdf`,
SHA-256 in manifest.json). Pages below are PRINTED page numbers (as in `[p. N]`).

**Chapter 102 (pilot)** has a checked word-for-word copy in `book/` and `tables/`
(details below). **Every other chapter of the book** is read straight from the PDF
with `tools/find.py` (where is it printed?) and `tools/page.py` (read the page) -
see CLAUDE_INSTRUCTIONS.md, "Every other chapter". The book's table of contents
(parts, sections, chapters, first pages) is in `tools/contents.json`.

The "Search words" lines were added to help searching (synonyms, abbreviations,
spellings). They are not book text. Abbreviations marked (book) are defined in
the chapter itself.

---

## PART 4 Oncology and Hematology

### Chapter 102 - Iron Deficiency and Other Acquired Anemias Due to Decreased Erythrocyte Production
Printed pp. 762–769 (PDF pp. 805–812). Authors: Clara Camaschella, Domenico Girelli.
The chapter starts halfway down p. 762 (after the end of Chapter 101) and ends
halfway down p. 769 (Chapter 103 starts there).

| Topic | Subtopics (headings in the file) | File | Printed pages |
|---|---|---|---|
| Introduction + IRON METABOLISM | Introduction; REGULATION OF IRON HOMEOSTASIS; Intestinal Iron Absorption; Macrophage Iron Recycling; Iron Utilization | book/ch102_01_iron-metabolism.md | 762–763 |
| IRON DEFICIENCY AND IRON-DEFICIENCY ANEMIA | PATHOPHYSIOLOGY; CAUSES OF IRON DEFICIENCY; EPIDEMIOLOGY; CLINICAL PRESENTATION; Laboratory Iron Studies; TREATMENT; PREVENTION | book/ch102_02_iron-deficiency-and-iron-deficiency-anemia.md | 763–767 |
| ANEMIA OF INFLAMMATION | PATHOPHYSIOLOGY; CLINICAL FINDINGS AND DIAGNOSIS; TREATMENT | book/ch102_03_anemia-of-inflammation.md | 767–769 |
| ANEMIA OF AGING | (text); FURTHER READING (reference list for the whole chapter) | book/ch102_04_anemia-of-aging.md | 769 |

Note: PATHOPHYSIOLOGY and TREATMENT each appear twice in this chapter - once
for iron deficiency (file 02) and once for anemia of inflammation (file 03).

**Figures**

| Figure | Caption starts | Image | Inside book file | Printed page |
|---|---|---|---|---|
| FIGURE 102-1 | The iron cycle. | images/ch102_p0806_fig102-1.png | ch102_01 | 763 |
| FIGURE 102-2 A | Molecular regulation of hepcidin in iron deficiency. In steady state… | images/ch102_p0807_fig102-2.png | ch102_02 | 764 |
| FIGURE 102-2 B | Molecular regulation of hepcidin in iron deficiency. In iron deficiency… | images/ch102_p0808_fig102-2.png | ch102_02 | 765 |
| FIGURE 102-3 | Pathophysiology of anemia of inflammation. | images/ch102_p0811_fig102-3.png | ch102_03 | 768 |

**Tables**

| Table | Title | File (also inside the book file) | Printed page |
|---|---|---|---|
| TABLE 102-1 | Daily Iron Requirements (mg) According to Age and Gender | tables/ch102_table102-1.md (in ch102_02) | 765 |
| TABLE 102-2 | Causes of Absolute Iron Deficiency With or Without Anemia | tables/ch102_table102-2.md (in ch102_02) | 766 |
| TABLE 102-3 | Laboratory Biomarkers for Differential Diagnosis of Iron Deficiency | tables/ch102_table102-3.md (in ch102_02) | 767 |
| TABLE 102-4 | Iron Preparations for Replacement Therapy (oral and intravenous; doses) | tables/ch102_table102-4.md (in ch102_02) | 767 |

**Search words (added)**
- Iron deficiency: iron-deficiency anemia, iron deficiency anemia, IDA, microcytic anemia, hypochromic, absolute iron deficiency, functional iron deficiency, isolated iron deficiency, low iron, iron stores, sideropenic.
- Iron treatment: iron replacement, iron supplementation, oral iron, iron tablets, iron pills, iron salts, iron sulfate (also spelled sulphate / ferrous sulfate), iron gluconate, iron fumarate, sucrosomial iron, polysaccharide iron, ferric maltol, ferric citrate, alternate-day, intravenous iron, IV iron, parenteral iron, iron sucrose, low-molecular-weight dextran, iron dextran, iron carboxymaltose (ferric carboxymaltose), iron derisomaltose (ferric derisomaltose), ferumoxytol, hypophosphatemia, transfusion, dose, dosage.
- Lab tests: ferritin, serum iron, transferrin saturation (TSAT), total iron-binding capacity (TIBC), MCV (book: mean corpuscular volume), RDW (book: red cell distribution width), sTfR (book: soluble transferrin receptor), sTfR/log ferritin, CHr (book: hemoglobin content of reticulocytes), % HYPO (book: percentage of hypochromic red blood cells), Zn-PP (book: zinc protoporphyrins), hepcidin, bone marrow iron stain, NA (book: not assessed).
- Regulation: hepcidin (HAMP), ferroportin, transferrin, transferrin receptor (TfR1, TFR1, TfR2, TFR2), HFE, hemojuvelin (HJV), BMP (book: bone morphogenetic protein), SMAD, IL-6, STAT3, TMPRSS6, erythroferrone (ERFE), DMT1 (book: divalent metal transporter 1), DCYTB (book: duodenal cytochrome B), hephaestin, HIF-2α (book: hypoxia-inducible factor), IRPs (book: iron regulatory proteins), NTBI (book: non-transferrin-bound-iron), FGL1 (book: fibrinogen-like protein 1), LSEC (book: liver sinusoidal endothelial cells), ferritinophagy.
- Causes / conditions: IRIDA (book: iron-refractory iron-deficiency anemia), CKD (book: chronic kidney disease), CHF (book: chronic heart failure), ESA (book: erythrocyte-stimulating agents), PNH (book: paroxysmal nocturnal hemoglobinuria), Helicobacter pylori, celiac disease, bariatric surgery, heavy menstrual bleeding, menorrhagia, hookworms, pregnancy, blood donors, Munchausen's syndrome, Plummer-Vinson syndrome.
- Symptoms / signs: pica, koilonychia, cheilosis, atrophic glossitis, dysphagia, esophageal webs, restless legs syndrome, fatigue, hair loss, nail fragility, thrombocytosis.
- Anemia of inflammation: anemia of chronic disease(s), ACD, AI, inflammatory anemia, hypoferremia, cancer-related anemia, anemia in CKD, anemia in CHF, ICU anemia, athletes, TNF-α, IFN-γ, IL-1β (the Figure 102-3 label is printed IL1-β), erythropoietin, Epo, erythrophagocytosis.
- Anemia of aging: elderly, older adults, unexplained anemia, CHIP (book: clonal hematopoiesis of indeterminate potential), myelodysplasia.

---

## Not yet in this repo
All other chapters of the book (1–101, 103–505 and the Index), pending the owner's
approval of this pilot.
