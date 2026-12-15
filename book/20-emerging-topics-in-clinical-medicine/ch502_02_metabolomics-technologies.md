<!-- Harrison's Principles of Internal Medicine, 22nd ed. Chapter 502: Metabolomics. Part 2 of 6. Book text only (see CLAUDE_INSTRUCTIONS.md). -->
<!-- continues from ch502_01_approaches-and-sampling-considerations.md -->

## METABOLOMICS TECHNOLOGIES

[p. 3976]

Metabolomics relies heavily on the intersection of instrumentation, software, and statistical and computational approaches for measurement of metabolite levels and downstream data analysis. While the development of new and emerging techniques to assess the metabolome is ongoing, the current, clinically applicable approaches can be separated into two broad categories: nuclear magnetic resonance (NMR)–based approaches and chromatography/mass spectrometry (MS)–based approaches. Each of these two approaches has its own set of advantages and disadvantages.

### NUCLEAR MAGNETIC RESONANCE

NMR is a technique that, at its core, exploits intrinsic magnetic properties of atomic nuclei to generate data. Nuclei with an odd total number of protons and neutrons (such as <sup>1</sup>H, <sup>13</sup>C, <sup>15</sup>N, and <sup>31</sup>P) have a non-zero spin, and this spin generates a magnetic field that can interact with externally applied electromagnetic fields. NMR places compounds into a magnetic field that induces the smaller magnetic fields to align with the larger one. Samples are then exposed to a perpendicular electromagnetic field; the frequency of electromagnetic radiation needed to flip the spin of a nucleus in the exact opposite direction represents the frequency at which an atom “resonates” and can be measured. The resonance frequency of a given atom is affected by adjacent atoms and is ultimately unique for a given arrangement of atoms (i.e., each metabolite). This distribution or “spectrum” of signals is measured and recorded in an NMR experiment.

With respect to clinical applications, the primary benefits of NMR-based approaches are that they are nondestructive and can be performed on living samples, such as patients, cells, or tissues. They are also highly reproducible and require minimal sample preparation. Measurements are necessarily quantitative as the signal measured directly reflects concentration. These features ensure that multiple, comparable measurements can be made in a given sample either at a single point in time or across time. In addition, given that spins of different elements require sufficiently disparate resonance-inducing radiofrequencies in order to be entirely distinguishable, multiple elements can be assessed in a sample; this feature allows multidimensional cross-referencing of signals such as hydrogen and carbon. In an untargeted analysis, these multidimensional data can then be used for definitive metabolite identification, with comparison of results to known databases in which spectra for many metabolites in the human metabolome have been systematically recorded.

<!-- float -->
[p. 3976]

![picture of TABLE 502-1](../../images/20-emerging-topics-in-clinical-medicine/ch502_p4019_table502-1.png)

**TABLE 502-1 Comparison of Nuclear Magnetic Resonance (NMR)-Based and Mass Spectrometry (MS)-Based Approaches to Metabolomic Analyses**

| FEATURE | NMR | MS |
|---|---|---|
| Reproducibility | High | Lower |
| Sensitivity | Low (low μM) | High (low nM) |
| Selectivity | Untargeted | Targeted >> untargeted |
| Sample preparation | Minimal | Complex |
| Sample measurement | Simple: single prep | Multiple preps |
| Metabolites per sample | 50–200 | >1000 |
| Identification | Easy, using one- or two-dimensional databases | Complex; need standards and additional analyses |
| Quantitation | Inherently quantitative; intensity proportional to concentration | Requires standards because of varying ionization efficiency |
| Sample recovery | Easy, nondestructive | No |
| Living samples | Yes | No |
<!-- /float -->

Despite all these benefits, the primary challenge of NMR-based approaches is a lack of sensitivity. Because the time required to detect a signal is proportional to concentration, assessment of less abundant species is impossible or impractical. For example, while a typical NMR-based metabolomics analysis will return data on up to a couple of hundred metabolites at concentrations of >1 μM, the MS-based approaches discussed below can distinguish more than 1000 metabolites at concentrations one to two orders of magnitude lower (Table 502-1).

### CHROMATOGRAPHY/MASS SPECTROMETRY

A distinguishing feature of chromatography/MS–based approaches is that a multistep process that destroys the material is necessary to generate a sample for analysis. In addition, each step of the sample preparation process involves decisions that influence the metabolites measured at the time of analysis. In general, once a sample to be analyzed is prepared, that material is subjected to a combined chemical and temporal separation of compounds via chromatography, with the output delivered to a device for performance of mass-based detection (technically, measurement of a mass-to-charge [m/z] ratio)—i.e., mass spectrometry. Finally, data collected by the mass spectrometer are analyzed (Fig. 502-3).

#### Sample Preparation

Although occasionally a part of NMR-based metabolite detection protocols, MS-based approaches almost uniformly require an initial sample-preparation phase called extraction. This technique destroys the original sample by partitioning metabolites into distinct immiscible phases, such as polar and nonpolar. These [p. 3977] phases are then mechanically separated and processed further for analysis. Given the nature of this extraction process, it is critical to determine in advance the general class of metabolites to be measured. This information will help to determine the optimal extraction protocol for specific types of metabolites of interest and to shape further downstream decisions regarding the chromatography/MS technique that also influences metabolite detection. In addition, depending on the metabolites to be analyzed and the method of separation and/or analysis used, extracted samples sometimes are processed further in a preparative step called derivatization: extracted metabolites are chemically modified by the addition or substitution of distinct, known chemical moieties that facilitate separation or detection of types of metabolites. By changing the chemical properties of metabolites, derivatization may improve stability, solubility, or volatility or facilitate separation from closely related compounds, enhancing measurement of specific metabolites.

<!-- float -->
[p. 3976]

![FIGURE 502-3](../../images/20-emerging-topics-in-clinical-medicine/ch502_p4019_fig502-3.png)

FIGURE 502-3 Metabolite measurement by chromatography/mass spectrometry–based approaches involves multiple steps, and decisions made at each step influence what is measured. First, metabolites are extracted from a biological sample in a manner that is destructive of the original sample. This process stops biochemical activity and creates metabolite samples that can be analyzed, sometimes after a chemical derivatization step that alters a subset of metabolites in a manner that facilitates their downstream analysis. Second, metabolites in the sample are separated via chromatography. Finally, the chromatographically separated compounds are analyzed by mass spectrometry. Each signal detected corresponds to a metabolite’s characteristic mass per unit charge while the amplitude of that signal reflects the abundance.

Description (added): none written. Open the picture to see the figure.
<!-- /float -->

[p. 3977]

#### Chromatography

Chromatography is a ubiquitous approach used in chemistry for the separation of complex mixtures. The mixture of interest in a mobile phase is passed over a stationary phase such that compounds in the mixture interact with the stationary phase and transit through that stationary phase at different speeds, allowing their consequent separation. Two general types of chromatography are typically used in metabolomics.

#### LIQUID CHROMATOGRAPHY

Liquid chromatography–mass spectrometry (LC-MS) is the most commonly used approach in MS-based metabolomics. In this case, chromatography is characterized by a mobile phase that is a liquid and a stationary phase that is a solid. In liquid chromatography in particular, the choice of the solid and liquid phases can dramatically influence the types of compounds separated for input into the mass spectrometer. In general, LC-MS metabolomics is highly sensitive and versatile in allowing detection of a broad range of metabolites. A downside, however, is variability in exact separation timing, especially between different instruments; which metabolites are measured is impacted by the chromatography used and how well molecules are separated.

#### GAS CHROMATOGRAPHY

Gas chromatography–mass spectrometry (GC-MS) involves chromatography in which the mobile phase is a gas. In contrast to LC-MS, GC-based approaches have a narrower range of applications because only volatile metabolites that enter a gaseous phase are separated. When combined with appropriate derivatization, GC-MS is a robust way to detect many organic acids, including amino acids, and molecules of low polarity, such as lipids. GC-MS is more reproducible than LC-MS across platforms and requires less expensive instrumentation and less specialized training, but it also typically measures a much more restricted range of metabolites in a sample than does LC-MS.

#### Mass Spectrometry

Once the metabolites in a sample have been separated by chromatography, they are sent into the mass spectrometer for analysis and measurement. The first step in this stage of the process is to generate charged ions, as mass spectrometers measure compounds on the basis of their m/z ratio. Charge can be imparted through various techniques, although most commonly it is attained by either applying a high voltage to a sample or striking it with a laser.

A number of different types of mass spectrometer can be employed for metabolomics. Three of the most commonly available types are discussed below.

#### TANDEM MASS SPECTROMETRY

Tandem MS relies on three sets of quadrupole magnets arranged in series. The power of this arrangement lies in its specificity through two sequential mass analyses of the same starting compound. In the first quadrupole, the “parent” or full ion is measured before being bombarded by an inert gas in the second quadrupole; this process fragments the compound into characteristic smaller “daughter” ions. The third quadrupole then measures these daughter ions.

#### TIME-OF-FLIGHT MASS SPECTROMETRY

While there are multiple types of time-of-flight (TOF) mass spectrometers, they all operate on similar principles. Most simply, lighter metabolites travel faster and heavier metabolites travel more slowly. TOF machines have high mass accuracy and sensitivity while also acquiring data quickly.

#### ION TRAP MASS SPECTROMETRY

Ion trap mass spectrometers, of which the orbital trap is a subtype, offer perhaps the highest degree of flexibility when it comes to MS-based metabolomics. In general, these machines can select for a specific mass range of metabolites at multiple levels, first by filtering with a single quadrupole and then by trapping and accumulating metabolites of a particular mass or range of masses. This accumulation can be applied to low-abundance compounds, allowing increased sensitivity. It also allows repeated fragmentation of metabolites (called MS<sup>n</sup>) to produce characteristic “daughter” ions, increasing the specificity of the analysis. Given this versatility coupled with high mass accuracy, the development of these machines is advancing rapidly; however, access to the latest versions can often be limited by cost.
