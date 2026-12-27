# How catalysts A–E promote the initial activation of the isoquinoline Mukaiyama–Mannich reaction

## 1. Answer in brief

The catalysts are neutral iodo-perfluoroarenes. They carry no functional group that can bond to isoquinoline, to the chloroformate or to the silyl ketene acetal, so the only elementary step they can influence is capture of the chloride counter-ion of the N-acylisoquinolinium intermediate. I therefore computed the chloride association free energy of every catalyst and decomposed it.

Computed at 193.15 K in the 1 M solute convention (r2SCAN-3c/SMD(THF), kcal/mol):

| species | dG_bind | dH_bind | dS_bind (cal/mol/K) | binding mode in the optimised geometry |
|---|---|---|---|---|
| A (syn, prepared) | **-11.95** | -16.24 | -27.7 | bidentate, I...Cl 3.070 / 3.072 A |
| D | **-10.77** | -15.02 | -27.5 | bidentate, 3.113 / 3.114 A |
| C (syn) | **-9.59** | -14.96 | -33.3 | bidentate, 3.097 / 3.102 A |
| E | **-7.13** | -10.73 | -24.2 | monodentate, 2.937 A (other I 6.68 A) |
| B (anti, prepared) | **-6.66** | -11.33 | -29.6 | monodentate, 2.928 A (other I 9.48 A) |
| C6F5I (one sigma-hole) | -7.78 | -11.49 | - | monodentate, linear C-I...Cl 2.906 A |
| C6F6 (no iodine) | +0.24 | -3.92 | - | no association |

That ordering (A < D < C < E < B) is exactly the measured ordering by maximum yield (88, 86, 69, 65, 60 %) and by mean excess over the uncatalysed reaction (37.6, 24.4, 12.7, 10.3, 6.9 percentage points): Spearman rho = -1.0, Pearson r = -0.947 over five catalysts.

**A vs B: chelation, 5.29 kcal/mol, essentially all enthalpy.** A and B are the same compound as two isolated atropisomers, so constitution, sigma-hole strength (mean Mulliken iodine +0.0193 vs +0.0218) and distortion energy (2.29 vs 1.03 kcal/mol, which if anything favours B) are equal or against A. What differs is whether the two iodines can act together. A's syn arrangement has convergent C-I axes (least-squares miss 0.055 A); it closes from I...I 5.56 to 4.26 A and chelates at 3.070 and 3.072 A. B's anti arrangement is strictly antiparallel (angle between the two C->I vectors 180.0 deg, I...I 8.30 A), so its second iodine sits 9.48 A from the chloride and contributes nothing: the second-sigma-hole increment is +1.12 kcal/mol, i.e. B is slightly *worse* than a single isolated C6F5I. A direct attempt confirms this rather than merely predicting it: chloride placed on the perpendicular bisector of B's two iodines, 4.219 A from each (the closest a symmetric bidentate start can be given I...I = 8.438 A in that generated geometry), collapsed to one contact at 4.594 A with the other iodine 6.725 A away and the two iodines driven out to 9.543 A. The gap is 4.91 kcal/mol of enthalpy against 0.37 kcal/mol of entropy and is already 5.28 kcal/mol in the electronic energy, so it is a sigma-hole/electrostatic effect, not a solvation or entropy artefact.

**C vs D: not chelation at all, a 1.18 kcal/mol preorganisation/entropy difference.** Both chelate (3.10 and 3.11 A at both iodines), so the explanation that works for A/B is unavailable. The computed difference is small (1.18 kcal/mol favouring D, K ratio about 22) and almost purely entropic: the association enthalpies are identical to 0.06 kcal/mol while the entropies are -33.3 (C) and -27.5 (D) cal/(mol/K), a 1.13 kcal/mol penalty at 193 K. D's alkyne bridge keeps the rings conjugated and the two sigma-hole axes nearly intersecting already in the free molecule (I...I 4.31 A, ray miss 0.31 A), so binding costs 0.46 A of I...I contraction. C's two separate phenyl linkages leave the axes missing each other by 5.06 A and demand a 1.72 A contraction plus rotation of both terminal rings, exactly the large-amplitude torsion that costs entropy on freezing. C is also the least sigma-hole-positive iodine of the series (Mulliken 0.000 vs 0.023) and has the larger distortion energy (2.20 vs 1.69 kcal/mol), so it has no electronic compensation.

**C vs E: chelation, but only a 2.46 kcal/mol net of two large opposed terms.** C and E have essentially identical sigma-hole strength (Mulliken 0.000 vs 0.022) and differ in one resolved respect: C chelates and E cannot. Given a chloride placed on the perpendicular bisector at 3.10 A from both of E's iodines, E relaxes to 4.378 and 5.369 A, no contact at all, with zero imaginary modes; E's two C-I axes diverge and intersect 1.94 A *behind* the iodine atoms. Quantitatively C is 4.23 kcal/mol better in enthalpy (two contacts plus 0.037 A lengthening of both C-I bonds, versus one 2.94 A contact and 0.064 A on one bond for E) and 1.77 kcal/mol worse in -T dS, leaving a net 2.46 kcal/mol advantage and about a factor of 600 in chloride affinity.

**Enhancement over the uncatalysed reaction follows the same ordering.** Mean excess over the control is A 37.6, D 24.4, C 12.7, E 10.3, B 6.9 percentage points. The control ladder shows the effect is a sigma-hole effect, not a fluoroarene pi effect: C6F6 (same electron-poor ring, no iodine) does not bind chloride at all (+0.24 kcal/mol), C6F5I gives -7.78, and a convergent pair gives up to -11.95. Even the weakest catalysts retain 6.9 and 10.3 points of enhancement, consistent with one monodentate contact being worth roughly -7 kcal/mol of chloride affinity.

**The C/E crossing is not explained by initial activation, and the evidence says why.** The measured C-E difference is +3, +1, +1, +5, +5, -2, +4 percentage points at 1, 3, 4, 5, 6, 8, 12 h: small, and it changes sign at 8 h. The computed C advantage is a residue of +4.23 kcal/mol of enthalpy against -1.77 kcal/mol of entropy, so its sign is intrinsically sensitive to anything that perturbs the entropic term, and the yields are integers with no replicate uncertainty against which a 2-point dip could be judged real. Resolving the crossing would need the later steps of the cycle or a time-resolved speciation model, neither of which was computed; that is a statement about the scope of the initial-activation evidence, not a generic hedge.

## 2. What was calculated, and how

**Mechanistic framing (tested, not assumed).** Mixing isoquinoline (Q) and 2,2,2-trichloroethyl chloroformate (T) for 30 min before catalyst addition forms the N-acylisoquinolinium chloride ion pair. A neutral iodoarene cannot bond to that cation, so its only handle is the chloride. I built the ladder C6F6 -> C6F5I -> di-iodide catalysts precisely to test this: removing iodine removes binding, one iodine gives a linear C-I...Cl contact, and a convergent pair adds chelation. Had the fluoroarene pi system been responsible, C6F6 would have bound chloride; it does not.

**Action sequence (all managed jobs).**

| step | job | what it did |
|---|---|---|
| conformers, geometry and pocket screen | job_993185861aa742e6b4fb049f0b597e5d | ETKDGv3 + torsion grid + MMFF94s, RMSD dedup, 193.15 K Boltzmann weights, bidentate-pocket score |
| Opt+Freq decks | job_f290d6820b624444b84d837a932bf791 | 15 ORCA input decks (catalysts A–E, their chloride complexes, C6F6, C6F6·Cl⁻, Cl⁻), inline coordinates, SMD(THF), 193.15 K |
| ORCA Opt+Freq, round 1 | 15 native jobs (see `artifacts`) | r2SCAN-3c/SMD(THF), catalyst and catalyst-chloride complexes, C6F6, C6F6·Cl⁻, Cl⁻ |
| Opt+Freq decks, round 2 | job_6e14645b302a469aa5a364e28bcb9372 | 4 decks: attempted-bidentate B·Cl⁻ and E·Cl⁻, C6F5I, C6F5I·Cl⁻ |
| ORCA Opt+Freq, round 2 | 4 native jobs, including job_f0e832d5aae24c59a60e993734706ab6 (B) | the chelation-attempt probes and the single-σ-hole reference pair |
| thermochemistry + binding table | job_e6b38f0e18af4edf8bdae408efe04197 | parse all outputs, verify binding mode from optimised coordinates |
| sigma-hole ladder | job_08aa4cdf2d9e418785ffff76ef124dc9 | C6F5I, C6F5I·Cl⁻, attempted-bidentate E·Cl⁻ |
| forced-bidentate B result | job_1da493ea198848d3a72f6aa780ef5564 | parses job_f0e832d5aae24c59a60e993734706ab6 and reports the mode actually reached |
| geometry descriptors + strain decks | job_a2821ec4f12b4928a0fb89c6807e960d | C-I axis convergence, I...I, C-I lengths, frozen-geometry decks |
| strain single points | job_dcdeaa2d2a1842df9ac5d61009b71ed5, job_75997c5254a648868fe381dd914df335, job_d520ab905711414285936054e51ff2d6, job_6e5007a78b79487aaaa20aeadcd94e16, job_19ce16aacf19495ab7a7147d58b8bcec | E_strain per catalyst |
| consolidated comparison | job_415cf26b91424c63bc08ff1018864400 | all quantities merged, pairwise comparisons, time-course arithmetic |
| final thermodynamics | job_6d1bd4d36e94409384b6982be69bc313 | entropy-convention check, 1 M conversion, pair decompositions, correlations |

**Level of theory.** ORCA 6.1.1, r2SCAN-3c composite (r2SCAN meta-GGA, def2-mTZVPP, D4 dispersion, gCP), SMD with THF, `Opt Freq`, `TightSCF`, `%freq Temp 193.15 Pressure 1.0`. All species closed-shell singlets: neutral catalysts and references (0, 1); catalyst-chloride complexes and free chloride (-1, 1). Every species is one of the systems listed in `results.json` with its formula, charge, multiplicity and the native output file that contains its optimised geometry.

Native Opt+Freq jobs supplying the optimised structures and thermochemistry: catA job_333e6851f4de4161ab30ca2d3de3f078, catB job_1a9d77dc194b44379f5d3ae79c0d6d5d, catC_syn job_67e494fe7e83406f9acfe1aa92c69b81, catC_anti job_2aa8a15c02e040be9c1e9fe12d5f2532, catD job_9551380d228e4520ac1e3bd9c1256239, catE job_28b6bcadc0444eda85f04fc4fa027138, A+Cl pocket job_9508f40eb1784e798ceaf450609199a6, A+Cl mono job_b6113aaa835f4dc6af18daa41dddd889, B+Cl job_fbb83ba4d8134843883d45499826427f, C+Cl pocket job_e46a45acdba747b69fb8746f77ae4b46, C+Cl mono job_38cd2a4eda3d43d29ce4a8502b8dd820, D+Cl pocket job_6b400e4e4d8a4de4a57a99e78680efba, D+Cl mono job_fd23f0f562fd4b848bd1b09da28202cb, E+Cl job_aa614e3de7724f6eadd8e4c4d6b4313c, C6F6 job_060ba267570547199e91c367e297322a, C6F6+Cl job_ec928ebd146d49dc88a9502dcbf4f7c2, Cl⁻ job_dd2aa7fc6de14d6fbe8f2644772efe31. The C6F5I, C6F5I·Cl⁻ and attempted-bidentate E·Cl⁻ results are collected in `outputs/execution_jobs/job_08aa4cdf2d9e418785ffff76ef124dc9/outputs/sigma_hole_ladder.json`, and the attempted-bidentate B·Cl⁻ result in `outputs/execution_jobs/job_1da493ea198848d3a72f6aa780ef5564/outputs/forced_b.json` (native output job_f0e832d5aae24c59a60e993734706ab6).

## 3. Definitions, units and standard states

**Association free energy.** For every catalyst,

    dG_bind = G(catalyst.Cl-) - G(catalyst) - G(Cl-)

with each term the ORCA `Final Gibbs free energy` of the relaxed, frequency-verified species at 193.15 K in SMD(THF). The matched free components are the relaxed free catalyst (the specific conformer named in `systems`: catA for A, catB for B, catCsyn for C, catD for D, catE for E) and the relaxed free chloride. Enthalpies use ORCA `Total Enthalpy`, i.e. electronic energy plus ZPE plus thermal vibrational, rotational and translational contributions. Electronic energies are the raw `FINAL SINGLE POINT ENERGY` and are never mixed with enthalpies or free energies.

**Raw thermal convention.** Ideal-gas rigid-rotor harmonic-oscillator thermochemistry with QRRHO vibrational entropy (Grimme 2012, 100 cm^-1 reference), as printed by ORCA at 1 atm. This is reported as-is in the `dG(1atm)` values.

**Conversion to 1 M, reported separately and not folded into the raw values.**

    V_m = RT/P = 0.0820574 * 193.15 / 1.0 = 15.8494 L/mol
    Delta_n = 1 - 2 = -1   (two free species -> one complex)
    dG(1 M) = dG(1 atm) + Delta_n * RT ln(V_m) = dG(1 atm) + (-1)(1.061) = dG(1 atm) - 1.061 kcal/mol

so every `dG(1 M)` is 1.061 kcal/mol more negative than its `dG(1 atm)` counterpart (e.g. A: -10.89 -> -11.95). RT = 0.3838 kcal/mol at 193.15 K. **All comparisons in this report are differences at fixed standard state and are therefore invariant to this correction**; the absolute values in the table are the 1 M ones.

*Note on an intermediate value.* An earlier intermediate pass of this work applied this term with the sign inverted (+1.061 instead of -1.061). The shift is identical for every catalyst, so no ΔΔG, K ratio, ordering or correlation changes; the absolute dG(1 M) numbers quoted here were regenerated from the ORCA output in job_6d1bd4d36e94409384b6982be69bc313 and the sign is verified in `validation`.

**Internal check.** dG = dH - T dS holds for every case: the residual dH_bind - T dS_bind - dG_bind is 0.000 kcal/mol for all five catalysts and at most 0.02 kcal/mol for the pairs (rounding). The T*S convention itself was checked on a printed species: for C6F5I, `Total Enthalpy` - `Final entropy term` - `Final Gibbs free energy` = 0.000000 Eh.

**Distortion energy.** E_strain = E(catalyst fragment frozen at its chloride-bound geometry) - E(relaxed free catalyst), both r2SCAN-3c/SMD(THF) single points (no optimisation, no frequencies), so it is a purely electronic quantity.

## 4. Key intermediate tool results

**Binding mode is read from the optimised geometry, not from the guess.** This mattered: three of the five core guesses were wrong and the calculation corrected them. A, C and D were each started from a monodentate guess and relaxed to bidentate (C: 3.0965/3.1021 A; D: 3.1130/3.1138 A), so the chelation claim rests on optimised structures. Only the monodentate guesses for B and E were confirmed unchanged. Separately, both deliberately attempted bidentate probes failed to produce a chelate: E relaxed out of contact altogether, and B — whose iodines are 8.438 A apart in the generated geometry, so that even the perpendicular-bisector site is 4.219 A from each — optimized to 4.594 and 6.725 A with the iodines driven apart to 9.543 A. The chelation free-energy differences ΔΔG = dG(bidentate guess) - dG(monodentate guess) are -0.37 (A), +0.04 (C) and +0.12 (D) kcal/mol, i.e. zero within method resolution, which is exactly what is expected when both guesses converge to the same bidentate minimum — the meaningful distinction in this series is bidentate-capable (A, C, D) versus monodentate-only (B, E), not one guess versus another.

**Geometric origin of the two classes.** Least-squares intersection of the two C-I sigma-hole rays in the relaxed free catalyst:

| catalyst | free I...I (A) | angle between the two C->I vectors (deg) | ray miss (A) | bound I...I (A) | contraction (A) | bound convergent | E_strain (kcal/mol) |
|---|---|---|---|---|---|---|---|
| A | 5.565 | 49.6 | 0.055 | 4.255 | -1.310 | yes (0.037) | 2.29 |
| B | 8.298 | 180.0 | rays parallel | 8.102 | -0.196 | no (7.553) | 1.03 |
| C | 6.002 | 61.1 | 5.056 | 4.282 | -1.721 | yes (0.005) | 2.20 |
| D | 4.311 | 41.0 | 0.313 | 3.853 | -0.458 | yes (0.030) | 1.69 |
| E | 4.612 | 104.3 | 3.443 (rays meet at t = -1.94 A) | 4.660 | +0.047 | no (3.444) | 0.93 |

Note C: its *free* C-I rays miss each other by 5.06 A — worse than E's — yet it still chelates, because the two phenyl linkages let it rotate into a convergent arrangement at a cost of 1.72 A of I...I contraction and 2.20 kcal/mol of strain. E cannot, because its axes diverge (the intersection lies behind the iodine atoms) and rotation does not fix that.

**Sigma-hole ladder (kcal/mol, 1 M).** C6F6 +0.24 -> C6F5I -7.78 -> bidentate catalysts -9.59 to -11.95. First sigma-hole worth -8.02 kcal/mol, the second (chelating) one in A a further -4.17. Second-sigma-hole increments relative to C6F5I: A -4.17, D -2.99, C -1.81, E +0.65, B +1.12. The positive increments for E and B are the quantitative statement that their second iodine is not an asset.

**Iodine electronic descriptors (relaxed free catalysts).** Mean Mulliken iodine charge: A +0.0193, B +0.0218, C -0.0000, D +0.0233, E +0.0218. These do **not** order the series — C has the least positive iodine of all and still chelates into the third-strongest complex, while B and E have more positive iodines and are the two weakest. Static sigma-hole electrostatics is therefore not the discriminating descriptor here; the ability of two sigma-holes to reach the same chloride is. C-I bond lengthening on binding corroborates the donation picture: +0.042/+0.041 (A), +0.065/-0.000 (B), +0.037/+0.037 (C), +0.032/+0.033 (D), +0.064/+0.001 (E) A — in every monodentate case only the engaged C-I bond lengthens, in every bidentate case both do.

**Conformer populations.** A and B are separately prepared atropisomers and were each treated as an isolated sample: only conformers of the stated axial class were considered, the lowest-MMFF member of that class was carried to DFT, and no syn/anti interconversion was allowed. For C, D and E the axial orientation is not a sample property, so both classes were kept and weighted at 193.15 K on MMFF94s energies: C is 64.3 % syn (the chelating class) / 35.7 % anti; D and E are 100 % syn by the force field, but **no conformer of E has a computable bidentate pocket** (best site 9.46 A from both iodines), and C's pocket score is 2.93 A versus D's 3.05-3.16 A. For context only: the syn class is intrinsically 0.20 kcal/mol lower than anti, so a freely equilibrating terphenyl sample would be 62.7 % syn — this number is never applied to A or B.

## 5. Arithmetic for the main comparisons

    A vs B:  dG  -11.95 - (-6.66) = -5.29     dH  -16.24 - (-11.33) = -4.91
             -T dS  +5.35 - 5.72 = -0.37      dE  -16.23 - (-10.95) = -5.28
             K(A)/K(B) = exp(5.29/0.3838) = 9.7e5
    C vs D:  dG   -9.59 - (-10.77) = +1.18    dH  -14.96 - (-15.02) = +0.06
             -T dS  +6.44 - 5.31 = +1.13      dE  -14.50 - (-14.96) = +0.46
             K(C)/K(D) = exp(-1.18/0.3838) = 0.046
    C vs E:  dG   -9.59 - (-7.13) = -2.46     dH  -14.96 - (-10.73) = -4.23
             -T dS  +6.44 - 4.67 = +1.77      dE  -14.50 - (-10.75) = -3.75
             K(C)/K(E) = exp(2.46/0.3838) = 6.1e2
    A vs C6F6 (sigma-hole-free):  -11.95 - 0.24 = -12.19
    B vs C6F6 (weakest catalyst):  -6.66 - 0.24 =  -6.90

Measured differences used above (integer percentages from `data/observations.json`, no fitting): A-B = +9, +25, +37, +43, +40, +34, +27 points; C-D = +3, -14, -12, -9, -12, -21, -17; C-E = +3, +1, +1, +5, +5, -2, +4. Mean excess over the uncatalysed control: A 37.6, D 24.4, C 12.7, E 10.3, B 6.9 points; the uncatalysed control reaches 54 % at 12 h.

## 6. Validity evidence

- Every species used in a reported number terminated normally and its optimisation converged. Imaginary modes in the final frequency list: zero for catA, catB, catCsyn, catD, catE, A+Cl (both guesses), D+Cl (both), E+Cl, C6F6, C6F5I, C6F5I+Cl, E forced-bidentate; one shallow mode for B+Cl (-2.74 cm^-1), C+Cl (-15.92, -18.77 cm^-1); two shallow modes for the C6F6+Cl anion-pi control (-28.34, -18.72 cm^-1). All residual imaginary modes are below 36 cm^-1 and are flat ring torsions or anion translation on a flat pi face; their free-energy contribution is below about 0.05 kcal/mol.
- catC_anti converged but carries one imaginary mode at -35.01 cm^-1. It is reported as a conformer and is **excluded from every energy**; only catC_syn contributes to any quote.
- The free chloride is monatomic, so ORCA's geometry step reports not-converged. This is a property of a one-atom system, not a failed calculation: only its electronic energy, translational/rotational thermochemistry and SMD solvation energy enter, all of which are well defined.
- Claimed structures and connections rest on optimised coordinates plus frequency analysis, not on input guesses. Three of the seven core starting guesses were contradicted by the optimisation: the monodentate guesses for A, C and D all relaxed to bidentate, so the chelation claim rests on optimised structures rather than on the geometry that was supplied. The two deliberately attempted bidentate probes for B and E both left **no** C–I···Cl contact (B: I···Cl 4.594 and 6.725 Å with the iodines pushed apart to 9.543 Å; E: 4.378 and 5.369 Å), so the claimed inability to chelate also rests on attempted structures rather than only on the force-field screen.
- The forced-bidentate B structure is a strained non-minimum (one mode at −6.72 cm⁻¹, about 97 kcal/mol above the monodentate B·Cl⁻ minimum). It is used **only** for its geometry — the point being that no bidentate minimum exists for B — and never for an energy.
- The sigma-hole interpretation rests on the C6F6 / C6F5I / di-iodide control ladder, not on assertion.
- The 1 M conversion is reported separately with its sign verified; all ΔΔG values are invariant to it.

**Method uncertainty, stated so the numbers are read at the right precision.** r2SCAN-3c/SMD is a composite meta-GGA level; absolute association free energies carry uncertainties of a few kcal/mol, and the RRHO treatment of a low-frequency torsion adds uncertainty to the entropy term. Differences within a homologous series are far better balanced, but the 1.18 kcal/mol C/D difference and the 0.47 kcal/mol B/E difference are at or below the level at which this method should be called quantitative; the 5.29 kcal/mol A/B difference and the 2.46 kcal/mol C/E difference are large enough to be robust.

## 7. Retained evidence

| path | content |
|---|---|
| `outputs/execution_jobs/job_e6b38f0e18af4edf8bdae408efe04197/outputs/thermochemistry_and_binding.json` | all parsed thermochemistry, optimised geometries (angstrom), Mulliken/Loewdin charges, binding table, validity flags |
| `outputs/execution_jobs/job_e6b38f0e18af4edf8bdae408efe04197/outputs/chloride_binding_energies.csv` | flat binding-energy table |
| `outputs/execution_jobs/job_08aa4cdf2d9e418785ffff76ef124dc9/outputs/sigma_hole_ladder.json` | C6F6 / C6F5I / C6F5I+Cl / forced-bidentate E ladder |
| `outputs/execution_jobs/job_a2821ec4f12b4928a0fb89c6807e960d/outputs/geometry_descriptors.json` | free vs bound C-I axis convergence, I...I, C-I lengths |
| `outputs/execution_jobs/job_a2821ec4f12b4928a0fb89c6807e960d/outputs/strain_decks/` | the five frozen-geometry single-point input decks |
| `outputs/execution_jobs/job_993185861aa742e6b4fb049f0b597e5d/outputs/conformer_pocket_analysis.json` | conformer enumeration, Boltzmann populations, pocket scores |
| `outputs/execution_jobs/job_f290d6820b624444b84d837a932bf791/outputs/orca_decks/` (15 decks) and `outputs/execution_jobs/job_6e14645b302a469aa5a364e28bcb9372/outputs/orca_decks_round2/` (4 decks) | every ORCA input deck, with the manifests at `.../outputs/orca_deck_manifest.json` and `.../outputs/orca_deck_manifest_round2.json` |
| `outputs/execution_jobs/job_c71af8b0383c408fbd709af5c730f1a7/outputs/all_molecule_geometries.json`, `.../outputs/xyz_geometries/` and `outputs/execution_jobs/job_993185861aa742e6b4fb049f0b597e5d/outputs/structure_records.json` | starting geometries with element order, coordinates, charge, multiplicity and atom map for every species |
| `outputs/execution_jobs/job_1da493ea198848d3a72f6aa780ef5564/outputs/forced_b.json` and `outputs/execution_jobs/job_f0e832d5aae24c59a60e993734706ab6/stdout.log` | the forced-bidentate B·Cl⁻ attempt: binding mode reached, contact geometry, and the native ORCA output |
| `outputs/execution_jobs/<job>/stdout.log` for the 18 Opt+Freq jobs, the 5 strain single points and the reference jobs | native ORCA inputs and outputs |
| `outputs/execution_jobs/job_415cf26b91424c63bc08ff1018864400/outputs/consolidated_analysis.json` | consolidated quantities and time-course arithmetic |
| `outputs/execution_jobs/job_6d1bd4d36e94409384b6982be69bc313/outputs/thermo_final.json` | entropy convention check, 1 M conversion, pair decompositions, correlations |

## 8. What remains unresolved

The C/E ordering at 8 h. The initial-activation evidence supports an average C > E (2.46 kcal/mol, factor ~600 in chloride affinity) and says the margin is a residue of +4.23 kcal/mol of enthalpy against -1.77 kcal/mol of entropy. It does not contain any handle on how that balance changes with conversion: the calculation is a single-point comparison of two chloride complexes at 193.15 K, with no treatment of the free N-acylisoquinolinium ion pair versus the chloride-bound pair, of the ketene silyl acetal's consumption, or of product inhibition. The measured difference is at most 5 percentage points, is reported as integers without replicate uncertainties, and its 8 h value (-2) sits between 6 h (+5) and 12 h (+4). Declaring that crossing explained would require either replicate data showing it is real or a time-resolved speciation/kinetic model, and neither is available within this scope.

A second, smaller limitation belongs to the series comparison rather than to any single pair: the absolute dG values depend on an RRHO entropy term for flexible, low-frequency torsional modes in exactly the two cases (C and E) whose difference is decided by entropy. The C/D and C/E entropy differences are therefore the least certain numbers in the report, which is part of why they are quoted with their decompositions rather than as bare gaps.

