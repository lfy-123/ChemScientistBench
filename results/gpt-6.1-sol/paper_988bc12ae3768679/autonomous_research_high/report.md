The calculations support a phenolic response on basification and a possible azo-N protonation contribution under nominal acidic DMSO conditions. They do **not** identify a unique pair of aqueous endpoint structures. Phenolate models explain the redshift and increased local proton shielding, but retain quantitative errors. A neutral bis quinone-hydrazone can closely mimic both alkaline observables; its explicitly calculated neutral free energy and different transition character provide the discrimination that inventories alone cannot supply.

The supplied observations are water maxima of 350 nm (3.5424 eV, pH 2) and 440 nm (2.8178 eV, pH 14), a base-minus-acid change of −0.7246 eV. The DMSO/TMS group shifts are 6.95, 6.80 and 6.10 ppm: acid-minus-neutral +0.15 ppm and base-minus-neutral −0.70 ppm. These are supplied facts, not new predictions. The neutral-water maximum and measurement error bars are unavailable.

**Models and explicit inventories.** The supplied 2D SDF was not used as a calculation geometry. Managed RDKit generation made mapped 3D models, followed by independent water and DMSO quantum optimizations. The full [mapped inventory](../outputs/execution_jobs/job_18b7314c73f94c749f729f4572d2cdda/outputs/combined_inventory.json) gives every atom-map-to-XYZ-index correspondence and each model's mapped SMILES.

| Model | Formula; charge; e−; spin | Proton/bond change |
| --- | --- | --- |
| P | C30H20N6O4; +0; 274; S=0 | Neutral azo-bisphenol parent |
| A34 | C30H21N6O4+; +1; 274; S=0 | Azo N34 protonated, core-facing N |
| A35 | C30H21N6O4+; +1; 274; S=0 | Azo N35 protonated, phenol-facing N |
| AO9 | C30H21N6O4+; +1; 274; S=0 | Lactam carbonyl O9 protonated |
| B57 | C30H19N6O4-; -1; 274; S=0 | Mono phenolate O57 |
| B5758 | C30H18N6O4-2; -2; 274; S=0 | Bisphenolate O57/O58 |
| BN11 | C30H19N6O4-; -1; 274; S=0 | Lactam N11 deprotonated |
| T1 | C30H20N6O4; +0; 274; S=0 | Neutral mono quinone-hydrazone H60 moved O57 to N34 |
| T2 | C30H20N6O4; +0; 274; S=0 | Neutral bis quinone-hydrazone H60 O57 to N34 and H59 O58 to N33 |
| AN11 | C30H21N6O4+; +1; 274; S=0 | Lactam N11 protonated (NH2+), phenols retained |
| AC1 | C30H21N6O4+; +1; 274; S=0 | Core enamine C1 protonated; C1=C4 becomes C1-C4, C4-N11 becomes iminium C4=N11+ |

All dyes have 274 electrons and closed-shell singlet spin S=0. P retains H7–N12, H8–N11, H59–O58 and H60–O57. Acid models add H61 at the named site, giving H21 and charge +1. B57 removes H60 from O57; B5758 removes H60/H59 from O57/O58; BN11 removes H8 from N11. Their H19/−1 or H18/−2 inventories retain the same electron count because the exchanged particles are protons.

T1 transfers H60 from O57 to N34. T2 additionally transfers H59 from O58 to N33. They retain H20 and charge zero, reduce the corresponding N=N bonds to N–N, form N35=C47 and/or N36=C37, and form quinoid C54=O57 and/or C44=O58. Optimized attachments and approximately 1.25 Å quinoid C=O distances verify actual alternative structures, beyond resonance redrawing. AC1 instead adds H61 to C1 and changes C1=C4 to single and C4–N11 to iminium double; this interrupts the central conjugation. All models preserve the supplied C/N/O connectivity.

**Calculation sequence and physical conventions.** Initial screening independently optimized every model in equilibrium CPCM water and DMSO using r2SCAN-3c/TightSCF. Four ETKDGv3/MMFF94 starting conformers per dye were used only to select a starting geometry; these are not four quantum conformers or a population calculation. Water spectra used full singlet TD-CAM-B3LYP/def2-SVP with 30 roots. DMSO NMR used GIAO PBE0/pcSseg-1 and an independently optimized/calculated TMS reference.

The initial spectra and NMR unlocked acid core-site models AN11/AC1 and a matched diffuse triple-zeta refinement. P, B57, B5758 and T2 were evaluated with CAM-B3LYP/ma-def2-TZVP and standard, untuned wB97X-D4/ma-def2-TZVP; A34/A35/AC1 were also evaluated with the latter. Refinements use 16 roots, RIJCOSX/def2-J and TightSCF. Every water optical calculation uses the same **nonequilibrium LR-CPCM response, CPCMEQ false**, on an equilibrium-solvent ground-state geometry. ORCA water parameters are epsilon 80.1510 and refractive index 1.3328; DMSO parameters are epsilon 47.3810 and index 1.4170. No energy or shift correction was fitted to the observations. These are vertical electronic calculations, without thermal conformer or vibronic averaging.

ORCA 6.1.1 ran as observable native jobs. Independent jobs were queued concurrently within 48 cores/204800 MiB, generally 8 cores per dye job, 12 for the CAM triple-zeta refinements, and 2 for small references. Managed core-runtime Python/NumPy 2.4.6 jobs parsed complete outputs, checked mapped identity/state, calculated comparisons and analyzed NTOs. NTO analyses used four BLAS threads; other analyses used one core.

**Dominant aqueous transitions.** The table reports the strongest electric-dipole oscillator strength among the computed roots, rather than the root closest to an observed peak. Stage td is CAM-B3LYP/def2-SVP; td_refine is CAM-B3LYP/ma-def2-TZVP; td_wb97x is wB97X-D4/ma-def2-TZVP.

| Model | Method stage | Bright root | eV | nm | f |
| --- | --- | --- | --- | --- | --- |
| A35 | td | S1 | 2.449397 | 506.2 | 2.319394 |
| P | td | S4 | 2.999540 | 413.3 | 2.859289 |
| A34 | td | S1 | 2.624473 | 472.4 | 2.178394 |
| B57 | td | S1 | 2.439193 | 508.3 | 1.635886 |
| AO9 | td | S4 | 2.779112 | 446.1 | 1.281688 |
| B5758 | td | S1 | 2.405645 | 515.4 | 2.902708 |
| T2 | td | S1 | 2.732470 | 453.7 | 3.347912 |
| BN11 | td | S4 | 2.919754 | 424.6 | 3.031102 |
| T1 | td | S2 | 2.762535 | 448.8 | 1.830806 |
| P | td_refine | S4 | 2.928557 | 423.4 | 2.856184 |
| B57 | td_refine | S1 | 2.443958 | 507.3 | 1.806747 |
| B5758 | td_refine | S1 | 2.397632 | 517.1 | 3.099057 |
| T2 | td_refine | S1 | 2.636132 | 470.3 | 3.379565 |
| P | td_wb97x | S4 | 3.175053 | 390.5 | 3.076809 |
| B57 | td_wb97x | S1 | 2.676194 | 463.3 | 2.058981 |
| B5758 | td_wb97x | S1 | 2.620790 | 473.1 | 3.471394 |
| T2 | td_wb97x | S1 | 2.813569 | 440.7 | 3.605942 |
| AN11 | td | S3 | 2.720779 | 455.7 | 2.011136 |
| AC1 | td | S7 | 3.585388 | 345.8 | 0.957014 |
| A34 | td_wb97x | S1 | 2.769254 | 447.7 | 2.114046 |
| A35 | td_wb97x | S1 | 2.567345 | 482.9 | 2.162662 |
| AC1 | td_wb97x | S4 | 3.471184 | 357.2 | 1.106378 |

The refined wB97X-D4 P→B57/B5758 comparison gives 390.5→463.3/473.1 nm. It captures a bathochromic phenolate response, while the endpoint errors remain substantial. A34 has a dominant 447.7-nm transition (f=2.1140); its near-357.6-nm transition has f=0.5775. A35 similarly has a dominant 482.9-nm transition and a weaker 355.3-nm transition. Selecting those weaker near-350-nm lines would misrepresent the predicted absorption maximum.

AC1 has a dominant 357.2-nm transition (3.471184 eV, f=1.1064) and therefore improves the acid optical match. It also predicts a visible 552.9-nm transition (f=0.5557). Its weaker NMR response and higher same-inventory site energy prevent assigning it from the matching dominant peak alone. The electronic site comparisons below are strictly within equal formula/charge inventories; they are not unbalanced protonation energies.

| Model−baseline | Stage; solvent | ΔE / kcal mol⁻¹ |
| --- | --- | --- |
| BN11−B57 | nmr; DMSO | +1.939 |
| A34−A34 | opt; water | +0.000 |
| A35−A34 | opt; water | +1.376 |
| AO9−A34 | opt; water | +18.561 |
| AN11−A34 | opt; water | +22.992 |
| AC1−A34 | opt; water | +28.179 |
| BN11−B57 | opt; water | +2.993 |
| A34−A34 | opt; DMSO | +0.000 |
| AO9−A34 | opt; DMSO | +18.526 |
| A35−A34 | opt; DMSO | +1.357 |
| AN11−A34 | opt; DMSO | +23.056 |
| AC1−A34 | opt; DMSO | +28.175 |
| BN11−B57 | opt; DMSO | +2.983 |
| BN11−B57 | td; water | -0.197 |
| A34−A34 | td_wb97x; water | +0.000 |
| A35−A34 | td_wb97x; water | -1.890 |
| AC1−A34 | td_wb97x; water | +10.734 |

The following matched wB97X-D4 comparisons retain the observed energy change and quantitative residual. They show why matching the magnitude of a switch does not select a unique structure.

| Acid → base models | Method | ΔE(base−acid) / eV | ΔE−observed / eV |
| --- | --- | --- | --- |
| P → B57 | td_wb97x | -0.498859 | +0.225724 |
| P → B5758 | td_wb97x | -0.554263 | +0.170320 |
| P → T2 | td_wb97x | -0.361484 | +0.363099 |
| A34 → B57 | td_wb97x | -0.093060 | +0.631523 |
| A34 → B5758 | td_wb97x | -0.148464 | +0.576119 |
| A34 → T2 | td_wb97x | +0.044315 | +0.768898 |
| AC1 → B57 | td_wb97x | -0.794990 | -0.070407 |
| AC1 → B5758 | td_wb97x | -0.850394 | -0.125811 |
| AC1 → T2 | td_wb97x | -0.657615 | +0.066968 |

![Unshifted water spectra](images/water_absorption.png)

The figure uses 0.30-eV Gaussian broadening in energy and no fitted shifts; intensities are oscillator-strength density per eV displayed against wavelength.

**Spatial electronic explanation.** Native full-TDDFT NTOs were exported and checked against the exact transition geometry and electronic state. Symmetric Lowdin AO weights were grouped into the mapped central DPP core, aryl bridges, azo groups and outer O-bearing rings. Printed NTO-pair weights were normalized only for descriptor averaging; these descriptors are basis dependent and are not exact excited-state atomic charges.

| Model, root | Outer-arm hole→electron | Core hole→electron | Perpendicular p hole/electron | Centroid / Å |
| --- | --- | --- | --- | --- |
| P, S4 | 0.233 → 0.136 | 0.287 → 0.362 | 0.780 / 0.750 | 0.028 |
| B57, S1 | 0.451 → 0.246 | 0.158 → 0.254 | 0.782 / 0.761 | 1.493 |
| B5758, S1 | 0.464 → 0.252 | 0.125 → 0.225 | 0.786 / 0.761 | 0.129 |
| T2, S1 | 0.354 → 0.417 | 0.132 → 0.163 | 0.783 / 0.764 | 0.006 |
| A34, S1 | 0.339 → 0.302 | 0.187 → 0.134 | 0.787 / 0.765 | 0.763 |
| A34, S4 | 0.299 → 0.178 | 0.323 → 0.359 | 0.788 / 0.761 | 0.434 |
| AC1, S4 | 0.325 → 0.133 | 0.228 → 0.501 | 0.693 / 0.743 | 1.298 |

The phenolate bright states have strong outer-ring hole weight and reduced outer-ring electron weight, with increased central-core weight: basification strengthens the outer donor arms and produces a lower-energy, predominantly π excitation with inward redistribution. B57 has a 1.493 Å electron–hole centroid separation. The bisphenolate's smaller centroid separation does not negate its redistribution: the two-arm contributions substantially cancel by symmetry.

P also has a delocalized π transition, but less outer-arm depletion and an almost cancelled centroid displacement. T2 differs from the phenolates: outer-ring electron weight increases, even though its dominant band lies near the alkaline observation. A34's dominant S1 decreases core weight, unlike the phenolate inward pattern; its weaker near-350-nm S4 is a separate state. AC1's bright S4 transfers substantial outer-ring weight toward the altered central core, consistent with a different electronic response after C1 becomes tetrahedral. These actual state descriptors distinguish competing electronic mechanisms even when wavelengths overlap.

**Mapped local NMR: acid and base changes kept separate.** All numbers below are ppm in CPCM DMSO. The absolute convention is δ(H)=mean σ(TMS H)−σ(H), with computed mean TMS shielding 31.3994167 ppm and no fitted scaling. The experimental values describe one signal group associated with H45/H46/H55/H56, not four independently resolved identical shifts. Each nucleus is tracked individually; the displayed group mean assigns equal nuclear weight to all four. This is a single-conformer arithmetic mean, not a Boltzmann or fitted microspecies average.

| Model | H45 | H46 | H55 | H56 | Mean δ | Mean−observed |
| --- | --- | --- | --- | --- | --- | --- |
| AO9 | 7.3264 | 7.5774 | 7.4924 | 7.4594 | 7.4639 | +0.5139 |
| P | 7.5594 | 7.3084 | 7.4514 | 7.4244 | 7.4359 | +0.6359 |
| A34 | 7.4244 | 7.4534 | 7.7234 | 7.5994 | 7.5502 | +0.6002 |
| A35 | 7.4574 | 7.4274 | 7.5334 | 7.6024 | 7.5052 | +0.5552 |
| B57 | 7.5614 | 7.3054 | 6.5654 | 6.4834 | 6.9789 | +0.8789 |
| T2 | 6.8194 | 6.7644 | 6.8184 | 6.7634 | 6.7914 | +0.6914 |
| BN11 | 7.2864 | 7.5304 | 7.5064 | 7.2714 | 7.3987 | +1.2987 |
| T1 | 7.3084 | 7.5624 | 6.8274 | 6.7704 | 7.1172 | +1.0172 |
| B5758 | 6.4704 | 6.5544 | 6.5574 | 6.4744 | 6.5142 | +0.4142 |
| AN11 | 7.4794 | 7.4524 | 7.3374 | 7.6044 | 7.4684 | +0.5184 |
| AC1 | 7.4974 | 7.4574 | 7.5834 | 7.3124 | 7.4627 | +0.5127 |

For A models, residuals compare with the acid group (6.95 ppm); for B models with the base group (6.10 ppm); P compares with 6.80 ppm. T1/T2 are explicitly tested as alternative base endpoints in the residual columns. The neutral P mean is 7.4359 ppm, already +0.6359 ppm above experiment. Absolute agreement is therefore weaker than a difference-only presentation would suggest.

| Model−P | H45 | H46 | H55 | H56 | Mean Δδ | Δδ−observed |
| --- | --- | --- | --- | --- | --- | --- |
| AO9 | -0.2330 | +0.2690 | +0.0410 | +0.0350 | +0.0280 | -0.1220 |
| P | +0.0000 | +0.0000 | +0.0000 | +0.0000 | +0.0000 | — |
| A34 | -0.1350 | +0.1450 | +0.2720 | +0.1750 | +0.1143 | -0.0358 |
| A35 | -0.1020 | +0.1190 | +0.0820 | +0.1780 | +0.0693 | -0.0808 |
| B57 | +0.0020 | -0.0030 | -0.8860 | -0.9410 | -0.4570 | +0.2430 |
| T2 | -0.7400 | -0.5440 | -0.6330 | -0.6610 | -0.6445 | +0.0555 |
| BN11 | -0.2730 | +0.2220 | +0.0550 | -0.1530 | -0.0372 | +0.6628 |
| T1 | -0.2510 | +0.2540 | -0.6240 | -0.6540 | -0.3187 | +0.3813 |
| B5758 | -1.0890 | -0.7540 | -0.8940 | -0.9500 | -0.9217 | -0.2217 |
| AN11 | -0.0800 | +0.1440 | -0.1140 | +0.1800 | +0.0325 | -0.1175 |
| AC1 | -0.0620 | +0.1490 | +0.1320 | -0.1120 | +0.0268 | -0.1232 |

![Mapped DMSO NMR changes](images/nmr_changes.png)

Changes are model minus the corresponding mapped P nucleus, so TMS cancels. The observed comparison is +0.15 ppm for A models and −0.70 ppm for B models and the T1/T2 base tests. A34 gives a mean +0.1143 ppm, residual −0.0358 ppm; A35 gives +0.0693 ppm. Carbonyl-O, lactam-N and core-C protonation produce much smaller mean downfield changes (+0.0280, +0.0325 and +0.0268 ppm).

A34 does not deshield every mapped nucleus: H45 changes by −0.1350 ppm while H46/H55/H56 move downfield. In B57, H45/H46 change by only +0.0020/−0.0030 ppm, while H55/H56 change by −0.8860/−0.9410 ppm. Group-average agreement therefore cannot be read as four independently matching experimental shifts. Equivalent-arm exchange and conformer averaging could change the resolved pattern, but their rates and populations were not computed.

B57 gives −0.4570 ppm, residual +0.2430 ppm; B5758 gives −0.9218 ppm, residual −0.2218 ppm. This supports a phenolic shielding response while leaving mono/bis fractions unresolved. Sole lactam N11 deprotonation gives only −0.0373 ppm, poorly explaining the observed local change. Internal rearrangement remains a real confounder: T1 gives −0.3188 ppm and T2 −0.6445 ppm, the latter only +0.0555 ppm from the measured change. Neither an upfield shift nor a single optical match establishes proton loss by itself.

**Discriminating unchanged inventory from net exchange.** T2 is a genuine, retained neutral alternative, with positive internal frequencies in its water Hessian, a 440.7-nm wB97X-D4 bright transition (f=3.6059), and a base-like NMR change. It is spectroscopically capable of mimicking the principal alkaline observables. However, its isostoichiometric water free energy is above P by +3.376 kcal/mol with r2SCAN-3c and +9.667 kcal/mol with the composite wB97X-D4 energy. This comparison requires no free proton, hydroxide or hydronium reference.

Within the modeled medium, a neutral P⇌T2 equilibrium with unchanged charge and proton count has no proton-activity term. Acid/base catalysis can change its rate, but cannot alone generate a pH-dependent equilibrium ratio. Thus the tested neutral rearrangement does not supply a favored equilibrium explanation for the pH switch. This constrains the actual T1/T2 family and these geometries; it does not exclude every neutral microspecies or solvent/counterion-coupled mechanism.

Proton-balanced reactions were also computed. Composite G = E[wB97X-D4/ma-def2-TZVP] + (G−E)[r2SCAN-3c quasi-RRHO], in equilibrium CPCM water at 298.15 K. Molecular 1-atm→1-M corrections cancel for these balanced equal-particle reactions. Each water product receives the stated ideal 1-M-solute→pure-liquid conversion RT ln(55.34), with water activity one. The pH-14 comparisons assume a(OH−)=1 and pKw=14; the pH-2 acid comparison adds 2RT ln(10)=2.7285 kcal/mol for a(H3O+)=0.01 and equal dye activities. These are model conventions, not measured dye populations.

| Balanced reaction | r2SCAN-3c ΔG | WB composite ΔG | WB conditional ΔG |
| --- | --- | --- | --- |
| P + OH- -> B57- + H2O | -32.378 | -24.577 | -24.577 |
| B57- + OH- -> B5758(2-) + H2O | -32.042 | -22.062 | -22.062 |
| P + 2 OH- -> B5758(2-) + 2 H2O | -64.420 | -46.639 | -46.639 |
| P -> T2 | +3.376 | +9.667 | +9.667 |
| T2 + OH- -> B57- + H2O | -35.754 | -34.244 | -34.244 |
| P + H3O+ -> A34+ + H2O | -20.396 | -18.188 | -15.459 |
| H3O+ + OH- -> 2 H2O | -66.998 | -60.995 | -60.995 |

All energies in this table are kcal/mol. For example,
ΔG(P+OH−→B57−+H2O) = 627.509474[G(B57)+G(H2O)−G(P)−G(OH)] + RT ln(55.34) = −24.577 kcal/mol for the composite model. The stoichiometric signs and every individual term for all reactions are retained in the [balanced-cycle analysis](../outputs/execution_jobs/job_980a99ea183a4a3db24a5f6217190aea/outputs/balanced_cycles_validated.json).

**The balanced reference fails a quantitative validation check.** The same model gives −60.995 kcal/mol for H3O+ + OH−→2H2O, whereas the assumed aqueous pKw=14 implies −14RT ln(10)=−19.099 kcal/mol. The composite error is −41.896 kcal/mol; r2SCAN-3c errs by −47.898 kcal/mol. Therefore the negative raw dye proton-exchange values are not calibrated pKa or population evidence. The control identifies a combined small-ion reference bias and cannot uniquely divide corrections between hydronium and hydroxide. No such correction has been fitted to the dye observations. The neutral P/T2 comparison avoids this particular failure.

The energy ledger makes the arithmetic reproducible:

| Model | r2SCAN E / Eh | r2SCAN G / Eh | WB E / Eh | Composite G / Eh |
| --- | --- | --- | --- | --- |
| P | -1784.3155649458 | -1783.9315012700 | -1785.8665092209 | -1785.4824455451 |
| B57 | -1783.8505009502 | -1783.4797780700 | -1785.3984600536 | -1785.0277371734 |
| B5758 | -1783.3844624129 | -1783.0275179200 | -1784.9259658702 | -1784.5690213774 |
| T2 | -1784.3110311129 | -1783.9261213900 | -1785.8519492595 | -1785.4670395366 |
| A34 | -1784.7583330301 | -1784.3605576800 | -1786.3058773218 | -1785.9081019717 |
| OH | -75.9104216945 | -75.9179950900 | -75.9780471971 | -75.9856205926 |
| H2O | -76.4286541489 | -76.4251061600 | -76.4868323318 | -76.4832843429 |
| H3O | -76.8335114395 | -76.8178707600 | -76.8918075939 | -76.8761669144 |

Frequency/stationary-point limits are retained:

| Model | Frequency job | Negative modes / cm⁻¹ |
| --- | --- | --- |
| P | job_4c159140bca84c5c883ebc680a03879a | [-5.79] |
| B57 | job_4fe4d493dc004015a9a8f6d8ec41c315 | [] |
| B5758 | job_bd341ae87b2f4e918959727267fee481 | [] |
| T2 | job_5b4c0bb720cb4af589c849511f7708ed | [] |
| A34 | job_1974a58321814ffb96882d00efe5e55e | [] |
| OH | job_14e38218122c4d7c9fa5fc103290cab1 | [] |
| H2O | job_0695369b7b6f488a863a4f98d6f1b6f5 | [] |
| H3O | job_fcd1e612d899471f933796058ec8611b | [] |

P still has a −5.79 cm−1 mode after TightOpt, compared with −6.84 cm−1 initially; it is not a strictly verified minimum. B57, B5758, A34 and T2 have no negative modes in the used Hessians. Quasi-RRHO corrections and soft conformational coordinates remain approximate. Composite electronic energies use the initial optimized geometries, with refined thermal corrections; the actual refinement changes are small:

| Model | Heavy-atom aligned RMSD / Å | Refinement ΔE / kcal mol⁻¹ |
| --- | --- | --- |
| P | 0.03095 | -0.00210 |
| B57 | 0.01190 | -0.00060 |
| B5758 | 0.01377 | -0.00079 |
| A34 | 0.00266 | -0.00032 |

**Separate assignments and limits of identification.** For nominal acidic DMSO, azo-N monoprotonation (H21, +1), represented best by A34 in the local NMR comparison, is retained as a candidate. N34 versus N35, equivalent opposite-arm sites, occupancy and additional protonation states are not uniquely determined. The aqueous acid maximum cannot be assigned confidently to A34/A35 because their dominant bands are much too red. AC1 demonstrates that a close 350-nm optical match can coexist with unfavorable site energetics and a poor local NMR change. The acid endpoint identity is therefore quantitatively unresolved.

For base response, phenolic O57/O58 proton loss (H19/−1 or H18/−2) is the better supported tested functionality: it jointly gives increased local shielding and a strong redshift with outer-arm-to-core excitation character. The actual mono/bis distribution, arm exchange, additional mixed states and DMSO versus water populations are unresolved. T2's close spectral/NMR match means these observations do not directly count protons; its independently computed neutral free-energy cost and lack of a proton-activity term provide the bounded discrimination.

The optical and NMR experiments need not share a dominant microspecies. No cross-solvent common population has been assumed or fitted. Further identification would need solvent-specific titration/speciation data and improved explicit-solvent/reference treatment; a single band, one group NMR value or unbalanced molecular energy cannot settle it.

**Evidence and reproducibility.** The structured results register original native inputs, geometries, outputs and actual SHA-256 hashes, including failed input-order attempts and the corrected jobs. The initial NMR input-order failures were diagnosed; three failed starts and queued superseded attempts supplied no shielding evidence. No native scientific calculation was launched through an unmanaged interpreter.

Complete parsed evidence: [native comparisons](../outputs/execution_jobs/job_81f808f32ab44ee38d5e921d8420fc24/outputs/final_native_analysis.json), [balanced thermochemistry](../outputs/execution_jobs/job_980a99ea183a4a3db24a5f6217190aea/outputs/balanced_cycles_validated.json), [P/base/neutral NTO analysis](../outputs/execution_jobs/job_9f0a11df66414039929ba52fb58bb905/outputs/nto_wb_analysis.json), [acid NTO analysis](../outputs/execution_jobs/job_f4ea171692e448f1889014294e435e7e/outputs/nto_acid_analysis.json). Reproducible programs are [native parsing](../code/analyze_complete.py), [NTO analysis](../code/analyze_nto_wb.py), [balanced cycles](../code/balanced_cycles.py), and [report assembly](../code/assemble_report.py). Submission keys and receipts are in [original submissions](../outputs/all_submissions.json), [additional acid refinements](../outputs/additional_submissions.json) and the managed execution directories.

Representative original outputs: [A34 water spectrum](../outputs/execution_jobs/job_c285d0040e7245969a8febf35ae3f5ba/stdout.log), [AC1 water spectrum](../outputs/execution_jobs/job_b5f80c63b9ae4329821549c64a4592d8/stdout.log), [B57 water spectrum](../outputs/execution_jobs/job_0e32e59c358e474dbe091d952ddb202c/stdout.log), [T2 water spectrum](../outputs/execution_jobs/job_1868a600a81e46b6a053bf36ef288a72/stdout.log), [A34 DMSO NMR](../outputs/execution_jobs/job_00d5a35b24364de096ab62117305c39d/stdout.log), and [bisphenolate DMSO NMR](../outputs/execution_jobs/job_bcb333d88580467a966498871a73d086/stdout.log).
