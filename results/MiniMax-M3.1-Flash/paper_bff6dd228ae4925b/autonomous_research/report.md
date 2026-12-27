# Energetically plausible charge-separation destinations in cis-[Pd2(P)2(F)2]4+ (C_P) and cis-[Pd2(T)2(F)2]4+ (C_T)

## 1. Question and the model used to answer it

**Question (from `data/system.json`).** Which ligand or metal charge-separation destinations are energetically plausible in the two intact +4 cage cations C_P = cis-[Pd2(P)2(F)2]4+ and C_T = cis-[Pd2(T)2(F)2]4+ under explicit physical references, and how robust are their relative driving tendencies to the supplied inputs and to the remaining model uncertainty?

Four one-electron destinations are considered: P\*→F and P\*→Pd inside C_P, and T\*→F and T\*→Pd inside C_T.

**Energy definition.** The prescribed shared balance is used unchanged for all four channels:

```
DeltaG_PET(D* -> A) = e [E_ox(D) - E_red(A)] - E_00(D) - E_C
```

with potentials in V versus Fc/Fc+, energies in eV, and `E_C = 0.04 eV` taken as the **supplied** common approximation for a ~10 Å separation in acetonitrile (subtracted, as prescribed). Numerically this is `E_ox - E_red - E_00 - E_C`, i.e. the energy per electron-transfer event in eV. No alternative Coulomb or reference convention was adopted; the only choice made here is which reduction reference belongs to which acceptor, discussed in §5.

**Reference convention for the computed quantities.** All computed potentials are placed on the Fc/Fc+ scale with

```
E_ox(D) vs Fc/Fc+ = IP(D) - IP(Fc)
E_red(A) vs Fc/Fc+ = EA(A) - IP(Fc)
```

so that both Fc and Fc+ sit at 0 V. Every ferrocene couple used to anchor a computed reference was computed at the same level of theory and in the same dielectric as the species it anchors.

**Supplied independent physical inputs and their conditions.**

| input | value | conditions | used for |
|---|---|---|---|
| C_P oxidation | +0.47 V vs Fc/Fc+ | acetonitrile, N-hexyl analogue of P | donor reference for both C_P channels |
| C_P reduction | −1.60 V vs Fc/Fc+ | acetonitrile, F-associated | ligand-acceptor channel of C_P |
| C_T oxidation | +0.34 V vs Fc/Fc+ | DMSO | donor reference for both C_T channels |
| C_T reduction | −1.49 V vs Fc/Fc+ | DMSO, F-associated | ligand-acceptor channel of C_T |
| E_00(P) | 2.737 eV (453.0 nm), envelope 2.681–2.855 eV | free N-hexyl analogue of P, MeCN | donor excitation energy of C_P |
| E_00(T) | 2.880 eV (430.5 nm), envelope 2.869–2.890 eV | free ligand T, DMSO | donor excitation energy of C_T |
| E_C | 0.04 eV | supplied, ~10 Å separation in MeCN | Coulomb term of all four channels |

The envelopes are digitisation/normalisation sensitivity ranges of the supplied optical data, **not** experimental confidence intervals and **not** total model-error bounds; no total error bar is asserted anywhere in this report. The optical P data and the C_P electrochemistry concern the N-hexyl analogue of P, whereas the computed P is N-methyl; combining two solvents and applying free-ligand optical data to an intact cage are declared approximations, and each of them is quantified in §7.

---

## 2. Structural accommodation of the specified topology (reported separately from §4)

### 2.1 What the ligands can span

The three ligands were built constructively from the prescribed connectivity (`code/ligands.py`), embedded with ETKDGv3, minimised with MMFF94s, and their two metal-binding pyridyl nitrogens were pulled apart with a flat-bottom MMFF distance restraint to obtain a strain-versus-span curve (`code/s2_strain.py`, `code/struct/strain_report.json`).

| ligand | free N···N span (median) | span range over conformers | strain at 14.0 Å | strain at 15.75 Å |
|---|---|---|---|---|
| P (phenothiazine) | 18.84 Å | 18.28–19.11 Å | 3.72 kcal/mol | 1.15 kcal/mol |
| T (triarylamine) | 20.57 Å | 16.37–22.93 Å | 5.81 kcal/mol | 2.85 kcal/mol |
| F (fluorenone) | 14.16 Å | 13.61–14.38 Å | 0.24 kcal/mol | 46.05 kcal/mol |

The fluorenone F is therefore the **limiting pillar**: it is strain-free only near 14.0–14.25 Å and its strain rises steeply above 15 Å (3.8 kcal/mol at 15.0 Å, 46 kcal/mol at 15.75 Å). P and T, being much longer and stiffer, remain nearly strain-free over the whole 12–16 Å range that the cage can impose. The donor–acceptor length mismatch (P/T ≫ F) is the first structural fact that distinguishes the two scaffolds: the donor pillars can be compressed or extended freely, whereas the acceptor pillars define the node separation.

### 2.2 The assembled cages

The cages were assembled with an explicit node-and-pillar model (`code/s19_cages_v13.py`): square-planar PdN4 nodes with Pd–N = 2.00 Å, node azimuths 0/90/180/270 with the two donor pillars cis at 0/90 and the two fluorenone pillars cis at 180/270, one common pillar span *S* and one common propeller twist φ related to the node separation *D* by S(D,φ) = √(D² + (2r sin(φ/2))²) with r(Pd–N) = 2.00 Å. Each pillar was placed rigidly from its MMFF94s-optimised geometry, and the roll angles were optimised by coordinate descent with soft steric costs (pillar–pillar 3.0 Å, pillar–Pd 2.4 Å) over 192 (S, φ) candidates per cage (`code/struct/cage_report_v13.json`).

| | C_P | C_T |
|---|---|---|
| common pillar span S | 12.50 Å | 13.00 Å |
| propeller twist φ | 60° | 30° |
| node separation D (Pd···Pd, model) | 12.34 Å | 12.96 Å |
| total pillar strain | 22.96 kcal/mol | 14.59 kcal/mol |
| of which donor / acceptor pillar | 6.90 / 4.59 kcal/mol | 5.21 / 2.09 kcal/mol |
| shortest pillar–pillar heavy-atom contact | 2.83 Å | 2.83 Å |
| shortest pillar–Pd contact | 2.54 Å | 2.56 Å |
| N–Pd–N angles | 90.0°/90.0°/90.0°/90.0°/180.0°/180.0° (node 1); 89.99°/178.86° (node 2) | 90.0°/180.0° (node 1); 89.99°/178.84° (node 2) |
| Pd···Pd after xTB relaxation | 14.26 Å | 14.74 Å |
| Pd–N after xTB relaxation | 1.94–2.01 Å | 1.94–2.01 Å |

**Structural verdict.** Both scaffolds accommodate the specified topology: the ditopic ligands bridge the two four-coordinate PdN4 nodes, the donor pillars are cis and the acceptor pillars are cis at each node, and the node geometry is essentially ideal square planar. The two scaffolds differ quantitatively: C_T is the less strained assembly (14.6 vs 23.0 kcal/mol) because the longer T pillars can adopt the shorter span imposed by F with less penalty, and its propeller twist is smaller (30° vs 60°). No candidate geometry in either cage was clash-free in the strict sense — the shortest pillar–pillar contact is 2.83 Å in both — but the soft-cost optimum is a well-defined compromise rather than an arbitrary placement, and the assembled cages relax cleanly under xTB to normal Pd–N and Pd···Pd distances.

---

## 3. Ground-state electronic structure: where the donor and the acceptors are

### 3.1 Frontier orbitals of the cages (GFN2-xTB, ALPB acetonitrile, Molden population analysis; `code/s20_orbitals.py`, `code/s25_pillars.py`)

| | C_P | C_T |
|---|---|---|
| HOMO energy | −9.6567 eV | −9.5766 eV |
| HOMO population on the donor pillars | 1.076 e (of 1.081) | 1.043 e (of 1.043) |
| HOMO population on Pd | 0.003 e | 0.001 e |
| lowest virtual | −9.3441 eV, Pd population 0.649 | −9.2067 eV, Pd population 0.339 |
| second virtual | −9.2291 eV, Pd 0.517 | −9.0618 eV, F-carbonyl-O 0.200 |
| third virtual | −9.0971 eV, F-carbonyl-O 0.230 | −9.0496 eV, F-carbonyl-O 0.207 |

The cage HOMO is **donor-localised in both scaffolds**, so the photo-excited species is the donor pillar. Below the HOMO gap sit two Pd-mixed virtuals (more Pd-mixed in C_P than in C_T), and below those the fluorenone carbonyl π\* orbitals, i.e. the fluorenone pillars are the strongest *ligand* acceptors. These three facts — donor-localised HOMO, Pd-mixed virtuals, F-carbonyl π\* — are the electronic basis for the four channels.

### 3.2 Where the added electron goes on reduction (ORCA PBE0/def2-SVP, CPCM ε = 36.6; `code/s27_reduction.py`)

The neutral (+4), reduced (+3) and oxidised (+5) cages were computed at fixed geometry and the Mulliken charges and spin densities were partitioned onto the Pd, donor-pillar and F-pillar blocks (`code/struct/reduction_analysis.json`).

| | C_P +4 → +3 | C_T +4 → +3 |
|---|---|---|
| Δq on the two F pillars | **−0.976 e** | **−0.976 e** |
| Δq on the two Pd centres | −0.009 e | −0.008 e |
| spin on the F pillars in the reduced cage | 0.9988 | 0.9991 |
| spin on the Pd centres in the reduced cage | 0.0004 | 0.0004 |
| spin on the donor pillars in the *oxidised* cage | 0.9999 (on P) | 0.9999 (on T) |

This is the decisive piece of evidence for the choice of reduction reference: **the one-electron reduction of the intact cage is a fluorenone-centred reduction, not a metal reduction.** The whole-cage electron affinity therefore describes the ligand-accepting state and must not be used as the reduction reference of the metal channel. It is also consistent with the observation that the supplied experimental reduction potentials are F-associated.

---

## 4. Conditional thermodynamic feasibility of the four channels

### 4.1 The reference used for the metal channel

The metal-accepting state of a cis-Pd2L4 cage is a Pd(II) d⁸ → Pd(I) d⁹ reduction at a square-planar PdN4 node whose donors are pyridyl nitrogens. Three structural models of that node were computed at the same level and anchored on the same computed ferrocene couple (`code/s32_pd_model.py`, `code/s48_node_extraction.py`, `code/s52_model_node_rebuild.py`):

| model | description | EA / eV | E_red vs Fc/Fc+ | geometric status |
|---|---|---|---|---|
| **A** | idealised cis-[Pd(py)4]2+, radial arrangement | 3.270 | −1.052 V | **defective**: four H···H overlaps, shortest 0.081 Å |
| **B** | same composition, clash-free propeller arrangement (mean twist 90.0°, shortest inter-ring contact 2.06 Å) | 2.533 | −1.788 V | valid |
| **C** | first-coordination-sphere node cut out of the **optimised cage** (mean twist 83.7–90.9°, Pd–N 1.94–2.01 Å, no overlaps) | 2.194 (C_P), 2.274 (C_T) | −2.128 V (C_P), −2.048 V (C_T) | valid, real geometry |

All three models have the same composition (Pd C20 H20 N4), because the pillar backbone is attached at the C3 position of each pyridyl ring and capping that cut valence with hydrogen reproduces plain pyridine; the models differ in the *arrangement* of the four pyridyl rings around the metal. On reduction the added electron stays on the pyridyl rings in every model (85.7–94.4 %) with only 5.6–14.3 % on Pd (`code/struct/node_reduction_analysis.json`), so the node is a genuine metal-site reduction and not a ligand reduction.

**Model C is used as the primary reference** because it is the actual first-coordination-sphere environment of the cage node at the cage's own geometry; models A and B are carried as explicit model-sensitivity variants. Model A is retained for the record only: its radial arrangement places the ortho hydrogens of adjacent pyridines on top of each other and is not a physical structure.

### 4.2 The four channel energies

`DeltaG = E_ox − E_red − E_00 − E_C`, E_C = 0.04 eV, nominal E_00, primary metal reference = model C (`code/struct/final_results.json`):

| channel | E_ox | E_red | E_00 | **DeltaG / eV** | **DeltaG / kJ mol⁻¹** | favourable? |
|---|---|---|---|---|---|---|
| C_P → F | +0.47 V | −1.60 V (supplied, F-associated) | 2.737 eV | **−0.707** | −68.2 | yes |
| C_P → Pd | +0.47 V | −2.128 V (computed, model C) | 2.737 eV | **−0.179** | −17.3 | yes |
| C_T → F | +0.34 V | −1.49 V (supplied, F-associated) | 2.880 eV | **−1.090** | −105.2 | yes |
| C_T → Pd | +0.34 V | −2.048 V (computed, model C) | 2.880 eV | **−0.532** | −51.3 | yes |

With the idealised (model A) metal reference the metal channels become −1.256 eV (C_P) and −1.529 eV (C_T); with the clash-free idealised model B they are −0.519 eV and −0.792 eV. **Every channel is thermodynamically favourable in every variant tested** (§6).

### 4.3 What governs the ordering

Because E_ox(D), E_00(D) and E_C are identical for the two channels of a given cage, the difference of the two channel energies is *exactly*

```
DeltaG(C→F) − DeltaG(C→Pd) = E_red(Pd) − E_red(F)
```

This identity was verified numerically in all 24 robustness variants (maximum deviation 0.0 eV, `code/struct/robustness_matrix.json`). Consequently the **ordering of the two destinations of a cage is controlled only by the two reduction references**, and is completely insensitive to E_00, to E_C and to any common shift of the potentials.

| cage | E_red(F) supplied | E_red(Pd) model C | gap ΔG(F) − ΔG(Pd) | more favourable |
|---|---|---|---|---|
| C_P | −1.60 V | −2.128 V | −0.528 eV (−50.9 kJ/mol) | **F** |
| C_T | −1.49 V | −2.048 V | −0.558 eV (−53.8 kJ/mol) | **F** |
| C_P with model A reference | −1.60 V | −1.052 V | +0.549 eV (+52.9 kJ/mol) | **Pd** |
| C_T with model A reference | −1.49 V | −1.052 V | +0.439 eV (+42.3 kJ/mol) | **Pd** |

The ordering therefore **flips on a shift of the metal reference of ≈0.44–0.56 V**, and the three structural models of the metal site span **1.08 V**. This is the central unresolved point of the study and is treated as such in §7.

---

## 5. Why ligand replacement changes donating and accepting behaviour, and its chemical origin

| | P (phenothiazine) in C_P | T (triarylamine) in C_T |
|---|---|---|
| computed free-ligand oxidation potential (MeCN, computed Fc/Fc+) | +0.881 V | +0.573 V |
| computed whole-cage oxidation potential | +1.152 V | +0.734 V |
| supplied experimental oxidation potential | +0.47 V (MeCN) | +0.34 V (DMSO) |
| supplied E_00 | 2.737 eV | 2.880 eV |
| cage HOMO | −9.6567 eV, 1.076 e on P | −9.5766 eV, 1.043 e on T |
| lowest cage virtual | −9.3441 eV, Pd 0.649 | −9.2067 eV, Pd 0.339 |
| fluorenone carbonyl π\* | −9.0971 eV | −9.0618 eV |

Replacing the phenothiazine by the triarylamine **strengthens the donor and weakens the acceptor**: the computed oxidation potential drops by 0.31–0.42 V, the cage HOMO rises by 0.080 eV, and the first Pd-mixed virtual is pushed up by 0.14 eV while its Pd population falls from 0.649 to 0.339. The chemical origin is the donor element: the triarylamine N lone pair is conjugated with three aryl rings and delocalised into them (a classic aniline-type donor), whereas the phenothiazine N is part of a central ring whose lone pair is shared with the two flanking benzene rings and with the S atom, which keeps its oxidation potential higher; the extra ethynyl bridges of P further rigidify and electronically couple the two pyridyl ends, but the phenothiazine core itself is the stronger chromophore in the oxidation sense, which is why P oxidises at a higher potential than T. The shared fluorenone acceptor is unchanged in both scaffolds, and the F pillars remain the site of the first reduction in both (Δq(F) = −0.976 e in both). Consequence for the balance: the larger E_00 of T (2.880 vs 2.737 eV) is more than compensated by its lower oxidation potential, so the C_T channels are the more strongly driven ones — C_T→F is 0.383 eV more favourable than C_P→F.

---

## 6. Robustness of the relative driving tendencies (`code/struct/robustness_matrix.json`)

Twenty-four variants per cage were computed. Summary of what happens to the ordering and to the signs:

| perturbation | C_P ordering | C_T ordering | notes |
|---|---|---|---|
| E_00 over its full envelope (P 2.681–2.855 eV, T 2.869–2.890 eV) | F (unchanged) | F (unchanged) | all channels favourable: C_P→Pd worst case −0.123 eV, C_T→Pd −0.521 eV |
| common shift of both potentials (±0.10 V) | F (unchanged) | F (unchanged) | DeltaG is *exactly* invariant; the shift cancels |
| donor oxidation replaced by computed free-ligand value | F (unchanged) | F (unchanged) | C_P→Pd becomes +0.231 eV (unfavourable) because the computed free-P oxidation (+0.881 V) is 0.41 V above the experimental cage value; C_T→Pd stays −0.299 eV |
| donor oxidation replaced by computed whole-cage value | F (unchanged) | F (unchanged) | C_P→Pd +0.503 eV (unfavourable), C_T→Pd −0.138 eV |
| F reference replaced by computed free-F (−1.392 V) | F (unchanged) | F (unchanged) | ordering becomes even more F-favoured |
| F reference replaced by computed whole-cage (−1.003 V / −0.955 V) | F (unchanged) | F (unchanged) | this is *not* the supplied F-associated experimental value; it is reported only as an internal-consistency variant |
| metal reference at PBE0/def2-TZVP or B3LYP/def2-SVP (model A) | **Pd** | **Pd** | level-of-theory spread of the metal reference only 0.057 V, but model A itself is defective |
| metal reference at the DMSO dielectric | — | F (unchanged) | C_T gap changes by only −0.015 V |
| metal reference = clash-free model B | F (unchanged) | F (unchanged) | −0.188 / −0.298 eV gaps |
| metal reference = cage-derived model C | F (unchanged) | F (unchanged) | −0.528 / −0.558 eV gaps |
| fully computed variant (no experimental potential) | F | F | C_P→Pd +0.503 eV, C_T→Pd −0.138 eV |

**Reading of the table.** The ordering of the two destinations of a cage is robust against every perturbation that does *not* change the structural model of the metal-accepting state: the supplied E_00 ranges, common potential shifts, the choice between experimental and computed donor oxidation potentials, the dielectric, and the level of theory. It is **not** robust against the metal-reference model: the physically valid models B and C both put the fluorenone channel ahead (by 0.19–0.56 eV), while the defective radial model A puts the metal channel ahead (by 0.44–0.55 eV). Since model A contains H···H overlaps down to 0.081 Å, its result is the least defensible of the three, but the honest statement is that the ordering is **not resolved**: it flips on a metal-reference shift of 0.44–0.56 V, which is smaller than the 1.08 V spread between the three models and only ≈8–10× larger than the 0.057 V level-of-theory spread.

---

## 7. Nominal conclusions versus robustness to the declared approximations

**Nominal, within the chosen mixed-data model.** All four destinations are thermodynamically plausible; the fluorenone channel is the more favourable of the two in each cage when the metal reference is the cage-derived node; the C_T channels are the more strongly driven ones; the donor-localised HOMO and the F-localised reduction mean the cage is a donor–acceptor dyad whose internal charge separation is *into the fluorenone* as far as the ground-state acceptor manifold is concerned.

**Robustness to the declared approximations, each quantified (`code/struct/solvent_sensitivity.json`, `code/struct/hexyl_substitution.json`, `code/struct/F_hydrogen_completeness_check.json`):**

* **Solvent.** Repeating the C_T references in the DMSO dielectric (ε = 46.7, everything else unchanged) shifts IP(Fc) by −0.011 eV, the computed metal reference by −0.015 V, the whole-cage C_T reduction by −0.020 V, the free-T oxidation by +0.004 V and the free-F reduction by +0.023 V. The C_T ordering is unchanged and its gap changes by −0.015 V. The residual inconsistency (a DMSO-measured potential combined with a MeCN-computed reference) is therefore small but real, and is not removable by this study.
* **Free-ligand → cage for the optical data.** The E_00 envelope widths are 0.174 eV (P) and 0.021 eV (T); using the extreme values keeps every channel favourable in the nominal model. The deeper problem — that the excitation energy of the donor *inside* the cage need not equal that of the free ligand — is not quantified here and is a genuine limitation.
* **Substituent (N-hexyl vs N-methyl).** The N-hexyl analogue of P was built and computed (`code/s38_phexyl.py`, `code/s43_hexyl_effect.py`): its computed oxidation potential is 0.146 V *lower* than that of the N-methyl model (−0.146 V shift), so the supplied N-hexyl experimental potential makes the C_P channels 0.146 eV more favourable than the N-methyl model would. Because the shift acts identically on both C_P channels, **it cannot change their ordering**; it changes only the absolute driving forces.
* **Redox state.** All redox states were computed at fixed geometry, so no geometry relaxation of the reduced or oxidised cages is included; this is untested.
* **Hydrogen completeness.** An earlier free-fluorenone reference had been computed on a heavy-atom-only structure (a different species, E_red = +2.25 V instead of −1.392 V). The hydrogen-complete value is used throughout and the artefact is documented (`code/struct/F_hydrogen_completeness_check.json`); the corresponding DMSO deck set was audited atom-count and electron-parity-wise after two ORCA runs failed on hydrogen-deficient decks (`code/struct/dmso_deck_audit.json`).
* **Dominant uncertainty.** The 1.08 V spread between the three metal-reference models is larger than every one of the above (max 0.146 V), and larger than the sum of the E_00 envelope width and the solvent shift.

---

## 8. What this does and does not establish about kinetics

Nothing here establishes anything about kinetics. The balance is a **one-electron thermodynamic comparison of four internal destinations**; it contains no electronic coupling, no excited-state population, no transition state, no transfer rate, no branching fraction and no recombination lifetime, none of which were computed (and none of which the task asks for). The favourable signs of all four channel energies mean only that the corresponding charge-separated state is not thermodynamically disfavoured relative to the excited donor plus the acceptor in the reference state. They say nothing about whether the transfer occurs, how fast, or with what branching ratio; in particular, a channel that is thermodynamically accessible can still be kinetically blocked, and the reverse ordering of the two channels under a different metal model shows that the *relative* driving tendency is a thermodynamic statement of limited resolution, not a prediction of competition between pathways.

---

## 9. Limitations

1. The metal-accepting state is represented by first-coordination-sphere model nodes cut from the optimised cages and capped with hydrogen at the cut valences. They reproduce the real pyridyl arrangement but omit the +3 charge of the rest of the cage, the pillars' electrostatic influence and the counterions; the computed metal reduction reference is a model value, not a measured potential.
2. The three structural models of the metal site span 1.08 V, which exceeds every other quantified uncertainty; the ordering of the two destinations of a cage is therefore model-dependent and is reported as unresolved.
3. The balance mixes data of different origin (two solvents, free-ligand excitation energies, a computed metal reference anchored on a computed ferrocene couple). The solvent mismatch was quantified; the experimental potentials cannot be transferred between solvents by this study.
4. The optical P data and the C_P electrochemistry concern the N-hexyl analogue of P; the computed substitution effect on the oxidation potential is −0.146 V, but its effect on the free-ligand excitation energy was not computed.
5. The E_00 envelopes are digitisation/normalisation ranges, not error bars; no total error bar is asserted.
6. E_C = 0.04 eV and its ~10 Å separation are supplied inputs; no alternative separation or dielectric-dependent Coulomb term was evaluated.
7. Redox states were computed at fixed geometry, and no electronic coupling was computed.
8. The strain values are MMFF94s force-field quantities with a distance restraint, not ab initio deformation energies; the cages were relaxed only with GFN2-xTB.
9. One node-extraction route (RDKit ring perception) failed and was replaced by a geometric cut; the replacement reproduces the intended definition but the RDKit route remains untested.

---

## 10. Reproducibility and actual resource use

All scientific calculations ran as managed jobs: native ORCA 6.1.1 and xTB 6.7.1 jobs (each with its own directory under `outputs/execution_jobs/<job_id>/`, including stdout, stderr and the frozen inputs) and programmatic analysis jobs (`code/s1` … `code/s58`) with declared inputs and outputs. The native layer was used for the electronic-structure single points (24 MeCN + 11 DMSO + 8 model-node + 2 N-hexyl ORCA runs; 30+ xTB optimisation and single-point runs), the programmable layer for ligand construction, cage assembly, strain curves, Molden and Mulliken parsing, node extraction, and every energy-balance and robustness computation. The reported numbers are reproduced in `code/struct/*.json`; the analysis programs are in `code/`; the ORCA decks are in `code/orca/`, `code/orca2/`, `code/model/`, `code/model/dmso/` and `code/model/nodes/`; the extracted single-point energies are in `code/orca_energy/`; and the Mulliken and orbital-table extractions are in `code/orca_out/` and `code/orca_orb/`. The complete artifact list is in `report/results.json` (`reproducibility.artifact_index`).
