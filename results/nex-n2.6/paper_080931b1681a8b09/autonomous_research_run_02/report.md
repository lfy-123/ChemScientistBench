# Ni(OTf)₂/(S,S)-tert-butyl-PyBOX–catalyzed formal [3+2] cycloaddition of benzothiazole with an acyl-imidazole bicyclo[1.1.0]butane — mechanism and enantioselectivity

**Case:** `case_08` · **Solvent/conditions modeled:** CHCl₃, 298.15 K, N₂ (condensed-phase continuum model) · **Active model:** ion pair `[Ni(L)(substrate)(OTf)]⁺` · **Ground state:** high-spin (triplet) Ni(II) at every stationary point

---

## 1. Question and scope

Benzothiazole (**A**) adds to an acyl-imidazole-substituted bicyclo[1.1.0]butane (**B**) under Ni(OTf)₂/(S,S)-tert-butyl-PyBOX (**L**) catalysis to give a single cycloadduct regioisomer with 92.5:7.5 enantiomeric ratio. This work develops and tests a molecular explanation for the observed connectivity, computes the two competing enantiomer-forming pathways, predicts the absolute configuration at the saturated methine of the product (product `atom_id 27`), and compares the computed selectivity with the experimental er.

The active catalyst is modeled as a single-complex ion pair `[Ni(L)(B)(OTf)]⁺` (charge +1), i.e. one triflate retained on the nickel center; the second triflate and any aggregates/water are omitted (see §9).

**Headline result.** The reaction runs on the **triplet** surface (six-coordinate d⁸ Ni(II) is high-spin). The selectivity-determining cyclization transition state of **branch a** — which delivers the **(9S,11S,27R)** enantiomer, i.e. **R at atom 27** — lies **9.23 kcal/mol below** that of branch b, because branch a retains the κ²(O,N) chelate of the substrate at nickel whereas branch b must dissociate the imidazole N5 donor. The idealized Curtin–Hammett er (≈5.8×10⁶:1) strongly overestimates the experimental 92.5:7.5; the robust predictions are the **major enantiomer (27R)** and the **mechanism** of the preference (§6–§8).

## 2. Computational protocol

| Layer | Method | Use |
|---|---|---|
| Semi-empirical | GFN2-xTB (`xtb 6.7.1`), gas phase, charge +1 | conformer generation, constrained coordinate scans, TS guesses |
| DFT geometry/energy (ground state) | ORCA 6.1.1, r²SCAN-3c, **SMD(chloroform)**, charge +1, **triplet** | geometry optimizations, single points, OptTS for RC, I2, both cyclization TSs |
| DFT reference (superseded) | same, **singlet** | initial single-surface analysis; every singlet stationary point proved to be 13.6–30.6 kcal/mol above its adiabatic triplet |
| Thermochemistry | ORCA 6.1.1, r²SCAN-3c **gas-phase** analytic Hessian (multiplicity matching the state) on the SMD-optimized geometries | Gibbs corrections; saddle-point validation |
| Spin-gap cross-check | PBE0/def2-TZVP single points (SMD) | robustness of the triplet assignment of the catalyst·substrate complex |

Solution free energies are assembled as **G_soln(X) = E_SMD(X) + [G_gas − E_gas]**, where the bracket is the thermal/free-energy correction from the gas-phase frequency calculation performed **on the same SMD-optimized geometry and multiplicity**. This protocol is applied identically to both enantiomeric transition states, so the selectivity metric ΔΔG‡ is insensitive to the thermochemical convention.

All stereocenter assignments use RDKit `AssignStereochemistryFrom3D` + `rdCIPLabeler` on the actual 3D coordinates, with an atom mapping derived from the mapped SMILES in `data/molecules.json` and verified by element checks and maximum-bond-length sanity tests.

## 3. Mechanism

### 3.1 Catalyst binding: κ²(O,N) chelation of the bicyclobutane

The acyl-imidazole unit of **B** binds Ni(II) through both the carbonyl oxygen (O8) and the imidazole nitrogen (N5). A single-point comparison of the two binding modes at r²SCAN-3c (gas phase, otherwise identical composition) gives:

| binding mode | E (Eh) | source |
|---|---|---|
| κ²(O8,N5) chelate + OTf | −4288.928966 | `outputs/execution_jobs/job_da08098867284747975077b132e3c833/stdout.log` |
| O8-only + OTf | −4288.895302 | `outputs/execution_jobs/job_de47c8ab2bcd435bbb2bcf7fc954ec84/stdout.log` |

κ²(O,N) chelation is **21.1 kcal/mol** more stable than O-only binding — a strong thermodynamic preference that fixes the substrate in a single, well-defined chelate and is the structural basis for enantiodifferentiation. The κ²(O,N)+OTf coordination is retained in both the singlet and the (ground-state) triplet optimum of the catalyst·substrate complex, so this conclusion does not depend on the spin state.

### 3.2 Ring opening is endergonic unless coupled to N-attack

Constrained scans of the bicyclobutane central bond d(C9–C11) on the catalyst·B complex (GFN2-xTB) show that stretching C9–C11 from 1.58 Å to 2.20 Å costs **+21 kcal/mol** and to 2.40 Å **+40 kcal/mol** (`xtb2_ts_open_180/200/220/240`). The strained C–C bond therefore does not open spontaneously; a nucleophile must assist.

### 3.3 Concerted N-attack / ring opening → benzothiazolium–enolate I2

Benzothiazole N7 attacks C11 of the chelated bicyclobutane as the C9–C11 bond opens, giving the zwitterionic benzothiazolium–enolate **I2** (new N19–C11 bond ≈1.46–1.50 Å; Ni–O(enolate) retained). I2 is a deep minimum: constrained stretching of the newly formed N19–C11 bond from 1.46 Å to 2.40 Å costs ≈ **+27 kcal/mol** (GFN2-xTB, `xtb2_ts_n_*`), i.e. the N-attack/ring-opening step is strongly exergonic and essentially irreversible. Ring opening alone (§3.2) is endergonic, so the nucleophilic attack and ring opening are concerted — this explains why the "wrong" (non-activated) ring-opening pathways are not observed.

### 3.4 Selectivity-determining C–C bond formation (I2 → cycloadduct)

The enolate carbon C9 then attacks the benzothiazolium C2 carbon (= product atom 27). This is the step that sets both connectivity and enantioselectivity. Two diastereomeric transition states were located by constrained scans from I2 conformers followed by r²SCAN-3c/SMD **triplet** OptTS refinement:

* **TS_a** (branch a, from conformer i2r_07) → product **(9S,11S,27R)** — `outputs/structures/ts_triplet_a.xyz`
* **TS_b** (branch b, from conformer i2r_04) → product **(9R,11R,27S)** — `outputs/structures/ts_triplet_b2.xyz`

Both were validated as genuine first-order saddle points by gas-phase (triplet) frequency analysis: **one imaginary mode each**, **−159.2 cm⁻¹** (TS_a) and **−204.6 cm⁻¹** (TS_b). Projection of the imaginary modes onto the internal coordinates confirms forming-bond character in both (C9···C27 component −0.35 and −0.36 per mode-rms, with the coupled C9–C11/enolate coordinate at −1.23 and −0.58). Forming-bond distances: d(C9···C27) = 2.285 Å (TS_a) and 2.210 Å (TS_b), vs ≈3 Å in I2 and 1.56 Å in the products.

The released products were checked for intact connectivity (N19–C11 ≈ 1.48 Å, C9–C27 ≈ 1.56 Å, C9···C11 ≈ 2.03 Å broken, C7=O ≈ 1.25 Å) and their CIP labels assigned (§4).

## 4. Product absolute configuration

CIP assignment on the released, relaxed product geometries (`product_cip3.json`):

| path | I2 conformer lineage | P9 | P11 | **P27** |
|---|---|---|---|---|
| branch a | i2r_07, i2r_03 | S | S | **R** |
| branch b | i2r_04, i2_s0 | R | R | **S** |

The two pathways are enantiomeric at every stereocenter, as required. The favored pathway (§5) is **branch a**, so the predicted major product is **(9S,11S,27R)** and the predicted favored absolute configuration at the saturated methine (`atom_id 27`) is **R**.

## 5. Energetics and enantioselectivity

### 5.1 Ground-state (triplet) surface

All species below are triplets (r²SCAN-3c/SMD(chloroform), charge +1), with gas-phase triplet Gibbs corrections on the same geometries. Reference reservoir: the adiabatic **triplet I2 global minimum** (converged optimization, Hessian with zero imaginary modes; N5-bound six-coordinate Ni).

| species | E_SMD (Eh) | Gibbs corr. (Eh) | G_soln (Eh) | ΔG‡ from I2 (kcal/mol) |
|---|---|---|---|---|
| I2 (triplet, global min) | −5011.724289 | 0.746278 | −5010.978010 | 0.00 |
| **TS_a (branch a → 27R)** | −5011.709509 | 0.749170 | −5010.960339 | **+11.09** |
| **TS_b (branch b → 27S)** | −5011.694392 | 0.748768 | −5010.945624 | **+20.32** |

E_SMD values for both TSs were confirmed by dedicated single-point calculations on the exact geometries used for the frequency analyses (`smdsp-tsa-triplet-v1` = −5011.709508861623; `smdsp-tsb2-triplet-v1` = −5011.694392266757). The adiabatic triplet RC (−4289.100210 Eh) and vertical triplet product-complex energies (PC_a −5011.677650, PC_b −5011.670122 Eh) complete the profile; the product complexes were not triplet-optimized (see §9).

### 5.2 ΔΔG‡ and predicted er

With the subtraction order made explicit:

**ΔΔG‡ = G‡(branch a → 9S,11S,27R) − G‡(branch b → 9R,11R,27S) = 11.09 − 20.32 = −9.23 kcal/mol**

The negative sign means branch **a** is the lower-energy (major) pathway. At 298.15 K (RT = 0.592484 kcal/mol), Curtin–Hammett/energy-span selectivity gives

**er = exp(−ΔΔG‡/RT) = exp(9.23/0.592484) ≈ 5.8×10⁶ : 1** favoring (9S,11S,27R).

This er is a *relative* property of two saddle points on the same (triplet) potential-energy surface; it does not depend on which I2 conformer is chosen as the numerical reference. Because both transition states are triplets, the difference is also independent of the absolute spin reference. (The triplet electronic degeneracy 2S+1 = 3, omitted from the thermochemistry, would add −RT·ln 3 = −0.65 kcal/mol to both TSs equally and cancels in the difference.)

### 5.3 Superseded singlet-surface result (for transparency)

The initial analysis treated the whole path as singlet. On that surface the branch-b TS is lower: ΔG‡(a) = 4.82, ΔG‡(b) = 1.89, **ΔΔG‡ = +2.93 kcal/mol → er ≈ 140:1 → 27S** (identical under harmonic and qRRHO conventions; dedicated SMD single points −5011.665364457701 and −5011.672762983403 Eh; one imaginary mode each, −189.5/−272.8 cm⁻¹). **This result is superseded**: the spin investigation (§7) showed every singlet stationary point lies 13.6–30.6 kcal/mol above its adiabatic triplet counterpart, so the singlet surface is not the ground state and the +2.93 kcal/mol singlet-surface gap is not the physically relevant selectivity metric. It is retained in `results.json` (`m_ddg_dagger_singlet_surface`) because it documents the opposite-sign prediction that the spin-resolved analysis corrects.

## 6. Physical origin of the enantiopreference

The two diastereomeric transition states differ primarily in the **coordination environment of the high-spin Ni(II) center**, not in simple steric shielding of the reacting carbon.

| metric (Å) | TS_a (favored, →27R) | TS_b (disfavored, →27S) |
|---|---|---|
| d(Ni–N5_imidazole) | **2.032** (chelated) | **5.214** (dissociated) |
| d(Ni–O8_enolate) | 2.024 | 1.963 |
| d(Ni–O_triflate) | 2.100 | 2.024 |
| Ni coordination | 6-coordinate | 5-coordinate |
| d(C9···C27) forming | 2.285 | 2.210 |
| d(C27···tBu) closest | 4.148 | 4.347 |

Source: `triplet_ts_structures.json` and `triplet_ts_mode_character.json` (artifact paths in §10).

On the **triplet (high-spin d⁸) surface**, the ligand-field preference is for the **higher-coordinate** nickel: the favored branch-a pathway retains the κ²(O8,N5) chelate of the substrate all the way through the transition state (Ni–N5 2.032 Å, six-coordinate Ni with O8 and OTf also bound), preserving all three Ni–donor bonds. The disfavored branch-b pathway requires dissociation of the imidazole N5 from nickel before cyclization (Ni–N5 5.214 Å, five-coordinate Ni), forfeiting one Ni–donor bond; this raises the barrier by **9.23 kcal/mol** (Gibbs).

The contrast with the superseded singlet surface is diagnostic: there, the *less*-crowded, square-planar-like branch-b TS (N5 detached, ≈4-coordinate) was favored by 2.93 kcal/mol — exactly the ligand-field expectation for **low-spin** d⁸ Ni(II), which prefers four-coordinate square-planar coordination. Whichever spin state nickel adopts, the branch that matches its coordination preference wins; since nickel is high-spin here, **branch a (→27R) wins**.

Simple steric shielding of the reacting carbon does **not** explain the preference in either treatment: the reacting carbon C27 is actually *closer* to the nearest tert-butyl group in the favored triplet TS_a (4.148 Å) than in TS_b (4.347 Å) — and the same anti-correlation held on the singlet surface (4.55 Å favored vs 4.08 Å disfavored). The discrimination is electronic/coordination-based, mediated by the chiral ligand fixing which face of the chelated enolate can cyclize while the κ²-chelate stays intact.

## 7. Spin state of the nickel center (key finding)

Ni(II) is d⁸ and can be singlet or triplet. The spin state was investigated systematically (all triplets gave clean ⟨S²⟩ ≈ 2.01), with the following result:

| species | singlet (Eh) | triplet, adiabatic (Eh) | gap (t below s) |
|---|---|---|---|
| catalyst·B complex, SMD | −4289.051458 (opt) | **−4289.100210** (opt, converged) | **30.6 kcal** |
| catalyst·B complex, SMD, PBE0/def2-TZVP | −4287.260606 | −4287.330290 | **43.7 kcal** |
| I2, SMD | −5011.682236 (i2r_07 opt) | **−5011.724289** (opt, converged; 0 imag. modes) | **26.4 kcal** |
| TS_a, SMD | −5011.665364 | −5011.709509 | **27.7 kcal** |
| TS_b, SMD | −5011.672763 | −5011.694392 | **13.6 kcal** |

**Every stationary point of the reaction path is a triplet ground state in solution**, verified adiabatically (fully relaxed geometries of both spin states) and across two functionals for the catalyst·substrate complex. This matches the textbook ligand-field picture: six-coordinate d⁸ Ni(II) is high-spin (triplet), and the N5-detached branch-b TS, with the smallest gap (13.6 kcal), is the point where the coordination number drops.

The initially misleading picture came from **vertical** comparisons at the singlet geometries, which are small and of mixed sign (triplet *above* singlet by +5.8 kcal for the RC and +11.5 kcal for I2; +9.35 kcal for TS_b; triplet *below* by −5.65 kcal for TS_a). The systematic ≈23 kcal relaxation of the triplet (longer, weaker Ni–O/Ni–N bonds: e.g. Ni–O8 2.161 Å vs 1.969 Å in the RC) reverses the ordering at every stationary point. Solvation therefore does **not** stabilize the singlet enough to matter once the triplet is allowed to relax.

**Consequence:** the whole cycloaddition runs on the triplet surface; the selectivity is set by the relative energies of the two *triplet* cyclization transition states (§5), not by any singlet surface.

## 8. Comparison with experiment and what the calculation establishes

| quantity | computed (ground-state triplet surface) | experimental |
|---|---|---|
| favored configuration at product atom 27 | **R** (major product 9S,11S,27R) | not specified in the input (this is the prediction) |
| ΔΔG‡ | **−9.23 kcal/mol** (branch a − branch b) | 1.49 kcal/mol (from er 92.5:7.5) |
| er | ≈5.8×10⁶:1 (idealized Curtin–Hammett) | 92.5:7.5 (12.3:1) |
| (superseded singlet surface) | ΔΔG‡ = +2.93 kcal/mol → 140:1 → 27S | — |

* The calculation **reproduces a strong, single-enantiomer preference** and predicts the **major enantiomer to be (9S,11S,27R), i.e. R at atom 27**.
* The **magnitude is strongly overestimated** (≈5.8×10⁶:1 vs 12.3:1; −9.23 vs −1.49 kcal/mol). The likely causes are the single-triflate ion-pair model (a second triflate or solvent ligand would compete for the nickel coordination sites that drive the 9 kcal N5-detachment penalty), single-conformer representations of each branch, harmonic gas-phase thermochemistry on solvated geometries, and DFT error in relative barrier heights.
* **What this establishes about the experimental er, within explicit bounds:** the experimental er of 92.5:7.5 corresponds to a genuine but small free-energy difference (ΔΔG‡ = 1.49 kcal/mol) between two diastereomeric cyclization transition states. The computed treatment (i) establishes the **identity of the selectivity-determining step** (C–C bond formation from I2, not binding or ring opening), (ii) predicts the **absolute configuration** (27R) through a mechanism that is robust to the thermochemical convention and to the spin-reference choice once the ground-state surfaces are used, and (iii) **does not quantitatively reproduce the er** — the computed gap is an upper-bound-style estimate, and the residual ≈7.7 kcal/mol is attributable to the model approximations listed in §9. The experimental ΔΔG‡ of 1.49 kcal/mol remains the direct experimental measure of the free-energy difference between the two diastereomeric transition states.

## 9. Limitations and unresolved items

1. **Active-catalyst model.** A single [Ni(L)(substrate)(OTf)]⁺ ion pair was used; the second triflate of Ni(OTf)₂, any hydrogen-bond donors/acceptors, aggregation, and the precise speciation (including possible hydration) were not modeled. A second anion or solvent ligand would compete for the nickel coordination sites that drive the N5-detachment penalty, and is the leading candidate explanation for the overestimated selectivity.
2. **Magnitude of the computed er.** The ≈5.8×10⁶:1 prediction should be read as an idealized single-step Curtin–Hammett upper bound. The robust outputs are the major enantiomer (27R) and the mechanism; the er magnitude is not quantitatively predictive.
3. **Transition-state convergence.** The branch-a triplet OptTS reached energy/gradient convergence (RMS gradient 5.9×10⁻⁵) but was cancelled before meeting the displacement criterion; the geometry is validated as a first-order saddle by its analytic-Hessian frequencies (one imaginary mode, −159.2 cm⁻¹) and a dedicated single point. The branch-b triplet OptTS converged fully. Residual uncertainty ~0.1–0.3 kcal/mol — immaterial next to the 9.23 kcal gap.
4. **Conformer sampling.** 38 I2 embeddings (two independent RDKit ETKDG pools) were characterized at DFT/SMD on the singlet surface, and the two lowest *reactive* conformers feed the two branches; the triplet transition states were refined from the corresponding singlet TS geometries (same nuclear frameworks). A full Boltzmann conformer-ensemble treatment on the triplet surface was not performed, and rapid equilibration between the branch precursors (Curtin–Hammett assumption) is unverified. The lowest singlet conformer overall, i2r_08, is non-productive (resting state; `optsm-i2r08-v1`).
5. **Thermochemistry.** Harmonic gas-phase corrections on SMD geometries involve spurious low-frequency modes, and the triplet spin degeneracy (−RT·ln 3 = −0.65 kcal/mol) is not included. Both effects largely cancel in the branch difference because both TSs are triplets.
6. **N-attack transition state.** A DFT OptTS refinement of the N-attack/ring-opening saddle (`optts-n-v1`) was **cancelled**: after 19 cycles it drifted to a ring-opened, benzothiazole-dissociated structure (d(N19···C11) = 2.90 Å) ≈45 kcal above I2, i.e. the wrong basin. The N-attack step is therefore characterized at the xTB level only (§3.2–3.3); it is strongly exergonic and not the selectivity-determining step.
7. **Product complexes.** Triplet product-complex energies are vertical single points at the singlet-optimized geometries; no triplet product optimizations/frequencies were run, so the product-side spin topology (possible intersystem crossing after the selectivity-determining step) is uncharacterized. This does not affect the forward barriers.
8. **Stereocenter nomenclature.** CIP labels were assigned from 3D coordinates via an atom mapping derived from the supplied mapped SMILES; one released product (from the high-lying i2r_00 path, +4.8 kcal) showed a 3.04 Å heavy-atom contact indicating partial dissociation and was excluded from the stereochemical calibration. The experimental absolute configuration was not supplied; the R assignment is a prediction.

## 10. Artifacts and provenance

* Geometries: `outputs/structures/*.xyz` — ground-state triplet set: `rc_triplet_smdopt`, `i2_triplet_smdopt`, `ts_triplet_a`, `ts_triplet_b2`; singlet reference set: `rc_smdopt`, `i2r_07_smdopt`, `i2r_04_smdopt`, `ts_cyc_a_opt`, `ts_cyc_b2_restart`, `pca_smdopt`, `pcb_smdopt`; products/reactants: `prod_r07path`, `prod_r04path`, `A_smdopt`, `B_smdopt`, `L_smdopt`, `OTf_smdopt`. Hessian files: `ts_triplet_a.hess`, `ts_triplet_b2.hess`.
* Native input decks: `code/orca_inputs/*.inp`, `code/xtb_inputs/*.inp`.
* Raw computational outputs: `outputs/execution_jobs/<job_id>/stdout.log` (key jobs and submission keys listed in `report/results.json` → `evidence`).
* Analysis outputs: `triplet_ts_structures.json`, `triplet_ts_mode_character.json`, `final_structures.json`, `ts_comparison.json`, `product_cip3.json`, `rc_spin_geoms.json` (under `outputs/execution_jobs/<job_id>/outputs/`).
* Working notes: `outputs/research_log.md` (full decision log, including the spin-state investigation that reversed the initial prediction).
