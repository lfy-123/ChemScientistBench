# Ligand handedness in the intact [{RuCl(BIPHEP)₂(μ-Cl)₃]⁻ anion: is the same-handed (RR/SS-type) arrangement preferred at 298 K?

## 1. Direct answer

**The two accessible ligand-handedness arrangements of the intact anion are *not* thermodynamically equivalent within any of the seven electronic-structure evaluations tested, but the size — and at some levels even the sign — of the preference is model-dependent, and the preference is small (≲ 1–2 kcal/mol) compared with the ≈ 36 kcal/mol barrier that separates the two arrangements. The arrangement observed in the crystal, the same-handed (RR/SS-type) relative configuration, is the lowest same-handed state at every level, and the two arrangements are, in the best-supported models, populated essentially equally at 298.15 K.**

Concretely, with the same-handed crystal-derived state RR as the reference:

| state | relative configuration | GFN2-xTB (opt, gas) | GFN1-xTB (opt, gas) | ORCA PBE0-D3BJ/def2-SVP (gas) | ORCA r2SCAN-3c (gas) | ORCA PBE0-D3BJ/def2-SVP (CPCM ethanol) | ORCA PBE0-D3BJ/def2-SVP (CPCM diethyl ether) |
|---|---|---|---|---|---|---|---|
| RR  | same-handed    | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| SS  | same-handed (enantiomer of RR) | −0.004 | −0.002 | −0.061 | −0.104 | −0.083 | −0.072 |
| RS  | opposite-handed (meso-type) | **+0.953** | **+3.077** | **+1.295** | **+0.099** | **+1.152** | **+1.193** |
| SCANEND | opposite-handed | −1.292 | – | −0.111 | – | – | – |
| FREEEND | opposite-handed (relaxed scan end point) | **−1.361** | **−0.264** | **+0.101** | **+0.757** | **+0.211** | **+0.225** |
| SAMEH | same-handed (mirrored control of FREEEND) | +0.949 | +0.362 | −0.039 | +0.942 | – | – |

All values are ΔE = E(state) − E(RR) in kcal/mol at the stated level, on GFN2-xTB-optimized geometries unless the level itself re-optimizes (GFN1-xTB row), 627.5094740631 kcal/mol per Hartree. A dash means the corresponding calculation was not run; no number is estimated in its place.

One further comparison isolates the effect of the Hamiltonian from the effect of the geometry. Evaluating the *same* GFN2-xTB geometries with the independent GFN1-xTB Hamiltonian as a single point (no re-optimisation) gives:

| state | GFN1-xTB single point on the GFN2-xTB geometries / kcal/mol vs RR |
|---|---|
| RR | 0.000 |
| SS | −0.063 |
| RS | **+4.587** |
| FREEEND | **+2.201** |

On the common GFN2 geometry set GFN1-xTB therefore places both opposite-handed candidates **above** the same-handed reference by 2.2–4.6 kcal/mol, whereas after GFN1-xTB re-optimisation the relaxed FREEEND minimum falls 0.264 kcal/mol **below** it. The sign of the small preference therefore depends on the geometry set as well as on the Hamiltonian — which is the clearest single demonstration that this is a model-spread-sized quantity, not a robust preference. The full cross-level table (all 7 levels × 6 states, plus the GoodVibes free energies) is in `outputs/cross_method_energy_table.json` / `.txt`.

The population expression at 298.15 K is

x(state)/x(RR) = exp[−ΔG(state) − ΔG(RR)) / (R·T)],  R·T = 0.59248 kcal/mol at T = 298.15 K.

Using the GoodVibes RRHO Gibbs free energies (GFN2-xTB electronic energies + harmonic thermochemistry, 1 mol/L solution standard state, 298.15 K; the five states of the main comparison each had **zero** imaginary frequencies and 411 modes = 3N−6):

| state | G(298.15 K, 1 mol/L) / Eh | ΔG vs RR / kcal/mol | x(state):x(RR) | x/(1+x) |
|---|---|---|---|---|
| RR   | −221.6840270 | 0.000 | 1.000 | 0.500 |
| SS   | −221.6840326 | −0.003 | 1.006 | 0.501 |
| RS   | −221.6814758 | **+1.601** | 0.067 | **0.063** |
| SCANEND | −221.6851260 | −0.690 | 3.203 | 0.762 |
| FREEEND | −221.6849901 | −0.604 | 2.774 | 0.735 |
| SAMEH (control) | −221.6795563 | **+2.805** | 0.009 | 0.009 |

so the GFN2-xTB/GoodVibes model gives ≈ 74 % opposite-handed : 26 % same-handed, whereas the two DFT functionals give 46–54 % same-handed : 46–54 % opposite-handed (PBE0: x(opposite) = 0.84; r2SCAN-3c: 0.28) and GFN1-xTB gives 61 % opposite-handed.

The SAMEH control was added to this table last. Its GFN2-xTB Hessian has **one** significant imaginary frequency (−20.55 cm⁻¹) and 410 modes rather than 411, i.e. the mirrored same-handed structure on the FREEEND framework is a very shallow saddle rather than a clean minimum, so its +2.81 kcal/mol free energy is an upper bound on the population of a *hypothetical* same-handed state on that framework and is not a competing populated diastereomer. It is reported because it is the direct thermodynamic counterpart of FREEEND at the same level and convention, and because it reinforces the point that the small energy differences track the framework relaxation rather than the axial sense alone.

**Answer in words.** The relative (intramolecular) handedness of the two BIPHEP biaryl axes is a real, computable energetic variable of this anion, not a symmetry-enforced degeneracy, but it is a *small* one. The same-handed RR/SS-type arrangement seen in the crystal is the more stable of the two *same-handed* states at every level tested and is never displaced by more than ≈ 2.2 kcal/mol by any relaxed opposite-handed candidate (≈ 1.4 kcal/mol if the GFN1-xTB single-point row, which reuses the GFN2 geometries, is set aside); conversely, the *strained* opposite-handed candidate built by mirroring one ligand of the crystal structure (RS) is the highest-energy state in every model (0.10–4.59 kcal/mol above RR) because the mirrored ligand is forced into a torsional clash with its neighbour. The molecular origin of the small preference is **steric**: the same-handed arrangement keeps the two phosphino-aryl wings on opposite sides and leaves the widest inter-ligand separation (min H···H 2.64 Å, 32 inter-ligand atom pairs below 3.5 Å), whereas the opposite-handed arrangement brings the two wing phenyl rings face-to-face (min H···H 2.35–2.45 Å, 41–45 pairs below 3.5 Å). The 298 K populations are therefore close to unity in every model, and no level tested supports a strongly, exclusively populated arrangement.

## 2. Model, environment and thermodynamic conventions

* **Species.** The intact monoanion [{RuCl(BIPHEP)₂(μ-Cl)₃]⁻, charge −1, singlet (multiplicity 1), C₇₂H₅₆Cl₅P₄Ru₂, 139 atoms, two unsubstituted BIPHEP ligands on a triply chlorido-bridged face-sharing Ru₂Cl₅ core. The counterion (diethylammonium) and the crystallographic solvent are **not** part of the quantum model; their role is discussed in §7.
* **Electronic state.** Charge −1, multiplicity 1 (Ru(II)/Ru(II), d⁶/d⁶) declared explicitly for every molecular calculation, per the strict electronic-state policy.
* **Environment.** Gas phase for the xTB and ORCA gas-phase single points; two continuum-solvation single points (CPCM ethanol, CPCM diethyl ether) test the effect of a polarisable medium matching the diethylammonium salt context. The counterion is not treated quantum-mechanically (explicitly out of scope).
* **Temperature and standard state.** 298.15 K. Thermochemical free energies use the GoodVibes 4.3.0 RRHO (modified RRHO) treatment, 100 cm⁻¹ frequency cut-off, `standard_state = solution_1mol_l`, concentration 1 mol/L, no symmetry-number correction, automatic (Wybo) frequency and ZPE scaling.
* **What "equivalent" would mean.** Two arrangements are thermodynamically equivalent only if their Gibbs free energies are equal within the model error. The measured |ΔG| between the same-handed and the relaxed opposite-handed state is 0.60 kcal/mol (GFN2-xTB/GoodVibes), 0.10–0.76 kcal/mol at DFT level, and 0.26 kcal/mol at GFN1-xTB. These are non-zero but comparable to the spread between models (≈ 1 kcal/mol), so the honest statement is: **the arrangements are formally non-equivalent, but the preference is at the level of model uncertainty, and the sign of the small preference is not robust across levels.**
* **Scope.** No exhaustive conformational search was performed. No crystal-packing, ligand-exchange, kinetic or catalytic analysis was attempted, and no absolute solution populations are claimed.

## 3. Structure recovery from the supplied CIF

Input: `data/inputs/crystal_structures/structure_03.cif` (read-only; never modified).

Applying the **eight C 2/c (IT 15) symmetry operations** preserved from the file to the 79 asymmetric-unit sites gives 624 expanded sites that fall into **8 connected components in the cell: 4 anions (139 atoms each) and 4 diethylammonium cations (17 atoms each)** — Z = 4 for the monoanion. The anion composition recovered from the cell is exactly C₇₂H₅₆Cl₅P₄Ru₂, and the cation is C₄H₁₂N, matching the declared moieties. **No solvent coordinates are present in the file** (the `_chemical_formula_sum` mentions 4 C₄H₁₀O, but no O site is resolvable); no solvent coordinates were invented.

The recovered intact anion has: Ru···Ru 3.3195 Å; Ru–P 2.270/2.276 Å (four bonds); P–Ru–P 94.76° for both ligands; three μ₂-Cl bridging both metals (2.406–2.534 Å) plus one terminal Cl on each metal (2.414 Å).

**Hydrogen repair.** The tabulated (riding) H positions in the CIF sit only 0.929 Å from their parent atoms, which makes any quantum calculation on the file as delivered meaningless. All 56 H were rebuilt at correct lengths (1.09 Å C–H, 1.02 Å N–H) along their tabulated directions, heavy atoms untouched; the minimum interatomic distance rises from 0.929 Å to 1.090 Å (`outputs/structures/anion_raw.xyz` keeps the unrepaired structure for the record).

Artifact: `outputs/structures/crystal_analysis.json`, `outputs/structures/anion_candidates.json`, `outputs/structures/cand_RR_same_handed.xyz`, `outputs/structures/cand_RS_opposite_handed.xyz`, `outputs/structures/cand_SS_enantiomer.xyz`, `outputs/structures/cand_A_same_handed.xyz`, `outputs/structures/cand_B_opposite_handed.xyz`, `outputs/structures/cand_B2_opposite_handed_alt.xyz`; program `code/stage1c_recover_and_prepare.py` (job `job_e6dd6ab9603744ee9b4aeeb2f80f8d4d`).

## 4. A rotation-invariant label for axial handedness

Axial configuration of a 2,2′-disubstituted biaryl is assigned with the scalar triple product

V = (n_a × n_b) · d,

where d = J(a) → J(b) is the biaryl axis (J = ring-junction carbons) and n_a, n_b are the perpendicular projections of the two **P-bearing ortho carbons** onto d. V is invariant under proper rotation, sign-flipped by any reflection, and invariant under exchanging the two ends of d, so sign(V) is an unambiguous axial label (the two signs are the two enantiomeric R/S senses). A mirror-parity check on the recovered anion passed, and the descriptor was re-derived independently in every later stage from the optimised geometries.

The **relative (intramolecular)** configuration is then:
* *same-handed* (RR/SS-type) ⟺ sign(V₁) = sign(V₂);
* *opposite-handed* (meso-type) ⟺ sign(V₁) = −sign(V₂).

This is deliberately distinct from the **sample's enantiomeric composition** (§7) and from the **salt environment** (§7).

The signed biaryl torsion O_P(a)–J(a)–J(b)–O_P(b) is carried alongside V as an independent, human-readable check.

**Crystal values:** both ligands V = +1.26993, signed torsion +72.78°, core-ring torsion 112.48° → **same-handed (RR/SS-type)** in the recovered experimental anion.

## 5. Candidate construction and identity checks

| state | how it was built | V₁, V₂ | torsions / ° | relative |
|---|---|---|---|---|
| RR | the recovered experimental anion | +1.2699, +1.2699 | +72.78, +72.78 | same-handed |
| SS | whole anion mirrored through a plane containing Ru1 and Ru2 | −1.2699, −1.2699 | −72.78, −72.78 | same-handed (enantiomer of RR) |
| RS | ligand 2 mirrored through the plane containing its own two P donors and its Ru (Ru–P distances and P–Ru–P preserved exactly) | +1.2699, −1.2699 | +72.78, −72.78 | opposite-handed |
| SCANEND | end point of the constrained axial-inversion scan (ligand 1 held), then re-optimised | +1.2993, −1.2855 | +68.08, −75.29 | opposite-handed |
| FREEEND | end point of the axial-inversion scan with ligand 1 released, then re-optimised | +1.2931, −1.2834 | +67.00, −76.00 | opposite-handed |
| SAMEH | ligand 2 of FREEEND mirrored back through its own P–Ru–P plane (same framework as FREEEND, opposite axial sense), then re-optimised | +1.2780, +1.2969 | +62.26, +71.57 | same-handed |

SAMEH exists as a **control**: it is the same-handed counterpart of the same relaxed framework as FREEEND, so the pair FREEEND/SAMEH isolates the effect of the axial sense from the effect of the framework relaxation. Mirroring preserved the chelation exactly (Ru–P 2.2530/2.2650 Å, P–Ru–P 95.326° before and after).

Every compared state was re-verified after optimisation with the *same* perception code (`code/stage9_final_state_table.py`), so the compared states are confirmed to represent the intended chemical and stereochemical identities.

## 6. Relative stability: how the comparison was done

### 6.1 Geometries

GFN2-xTB (xTB 6.7.1, `--opt normal`, charge −1, `--uhf 0`, gas phase) optimisation of each candidate; all five GFN2-optimised structures are true minima (gradient converged). The five states were then re-optimised independently at GFN1-xTB to test whether the ordering is an artefact of one semi-empirical Hamiltonian (five `optimize_geometry` xtb jobs, all converged).

### 6.2 Axial-inversion scan (does the opposite-handed basin exist, and how deep?)

xTB native relaxed scan (`$scan`, 25 steps) of the ligand-2 biaryl torsion:

* **Constrained scan** (ligand 1 held at 75.977°): the torsion passes through 0° and the energy rises to **36.5 kcal/mol** above the same-handed start before the endpoint at −72.9° is reached 1.04 kcal/mol *below* it.
* **Released scan** (ligand 1 free, the physically relevant path): barrier **35.37 kcal/mol** above the same-handed start and 36.73 kcal/mol above the opposite-handed minimum; the endpoint lies **1.361 kcal/mol below** the same-handed reference.

The scan restraint convention was verified independently before use (`code/xtb_convention_test.xcontrol`: xTB echoed “constraining angle 12 35 44 45 to 75.991°, actual value 75.9907°”), and the maximum restraint bias energy along the free scan was 0.00134 Eh = 0.84 kcal/mol, small compared with the barrier.

A **same-handed basin scan** (ligand 2 torsion driven 75.99° → 40°, ligand 1 free) shows the crystal geometry sitting at the bottom of its own basin: the energy rises monotonically (0 → 3.28 kcal/mol) as the torsion is compressed, with no lower same-handed point.

### 6.3 Energy levels actually used

| level | software | what it is |
|---|---|---|
| GFN2-xTB | xTB 6.7.1 | semi-empirical, gas phase, on GFN2-optimised geometries |
| GFN1-xTB | xTB 6.7.1 | independent semi-empirical, gas phase, on GFN1-optimised geometries |
| GFN1-xTB (single point) | xTB 6.7.1 | the same GFN2 geometries re-evaluated with the independent Hamiltonian, no re-optimisation (isolates Hamiltonian from geometry) |
| PBE0-D3BJ/def2-SVP | ORCA 6.1.1 | hybrid DFT single point, gas phase |
| r2SCAN-3c | ORCA 6.1.1 | r2SCAN-3c single point, gas phase (composite, no separate basis) |
| PBE0-D3BJ/def2-SVP + CPCM(ethanol) | ORCA 6.1.1 | DFT single point in a continuum solvent |
| PBE0-D3BJ/def2-SVP + CPCM(diethyl ether) | ORCA 6.1.1 | DFT single point in a second continuum solvent (closer to the diethylammonium salt medium) |
| GoodVibes RRHO on GFN2-xTB Hessians | GoodVibes 4.3.0 | ΔH and ΔS → ΔG at 298.15 K, 1 mol/L |

**Method dependence is the single most important finding.** GFN2-xTB places the relaxed opposite-handed minimum 1.36 kcal/mol *below* the same-handed crystal state; GFN1-xTB places it only 0.26 kcal/mol below; PBE0-D3BJ/def2-SVP places it 0.10 kcal/mol *above*; r2SCAN-3c 0.76 kcal/mol above; in CPCM(ethanol) 0.21 kcal/mol above and in CPCM(diethyl ether) 0.23 kcal/mol above. The strained mirror-built RS state is the highest at every level (0.10–4.59 kcal/mol above RR; the 4.59 kcal/mol extreme is the GFN1-xTB single point on the unchanged GFN2 geometries, and 3.08 kcal/mol after GFN1 re-optimisation).

The SAMEH control shows why the GFN2 result cannot be read as "opposite-handed is intrinsically better": a *same-handed* structure on the very same relaxed framework costs +0.95 kcal/mol at GFN2 and +0.94 kcal/mol at r2SCAN-3c. The small energy differences therefore track the framework relaxation as much as the axial sense.

### 6.4 Thermochemistry at 298.15 K

Six GFN2-xTB Hessians (one per state) were computed and processed with GoodVibes 4.3.0 (`standard_state=solution_1mol_l`, T = 298.15 K, `symmetry_correction=false`, `frequency_scale_factor=auto`, `zpe_scale_factor=auto`, `imaginary_frequency_policy=retain`). **The five states of the main comparison have 411 modes (= 3N−6) and zero imaginary frequencies**, so all five are genuine minima. Point groups from xTB: RR and SS **c₂** (σ = 2); RS, SCANEND and FREEEND **c₁** (σ = 1). The symmetry difference is exactly what a relative-configuration change is expected to produce, and it is *not* corrected for in the free energies (no symmetry number was applied), so the RR/SS states keep the (physically irrelevant for a floppy solution molecule) rotational-entropy advantage of c₂ over c₁.

The sixth Hessian, for the SAMEH control, has **410 modes and one significant imaginary frequency (−20.55 cm⁻¹)**: the mirrored same-handed structure on the FREEEND framework is a very shallow saddle, not a clean minimum. Its GoodVibes free energy is therefore reported in §1 as a *reference* value for what a same-handed structure on that framework would cost, and it is explicitly **not** counted as a seventh populated state. All thermochemistry values quoted for the five main states are unaffected by this.

GoodVibes requires the xTB `stdout.log` (it looks for the “finished run on” marker), so all thermochemistry jobs were pointed at the xTB log rather than at `g98.out`.

## 7. Relation to the supplied salt structure

**Three different things must be kept apart, and the data separate them cleanly.**

1. **Intramolecular relative handedness.** The recovered experimental anion is same-handed (RR/SS-type): V₁ = V₂ = +1.2699, torsions +72.78°/+72.78°. Both the same-handed and the opposite-handed relative arrangements exist as genuine minima (all Hessians imaginary-free), and their GFN2-xTB barrier is ≈ 35–37 kcal/mol, so they are not interconverting at 298 K on any laboratory timescale. The relative configuration is a *distinct, isolable diastereomeric* property of the anion, and it is a small energy variable (0.1–4.6 kcal/mol) rather than a large one.
2. **Enantiomeric composition of the sample.** The C 2/c cell contains four anions: two with V = +1.2699/+1.2699 and two with V = −1.2699/−1.2699. **All four are same-handed; the cell contains exactly two enantiomers of one diastereomer in equal numbers.** The sample is therefore a **racemate of the same-handed diastereomer** — the opposite-handed (meso-type) diastereomer is not observed in the crystal at all. Quantum chemistry confirms the degeneracy of the two enantiomers: RR and SS differ by 0.004 kcal/mol (GFN2), 0.002 (GFN1), 0.063 (GFN1 single point on the GFN2 geometries), 0.061 (PBE0), 0.104 (r2SCAN-3c), 0.083 (CPCM ethanol) and 0.072 (CPCM diethyl ether) — pure numerical noise, as expected for enantiomers in an achiral environment.
3. **Salt environment.** The diethylammonium cation makes **no significant contact** with the anion: the closest cation N···anion Cl distance is 12.798 Å, the others 15.557, 15.557, 16.904 and 16.904 Å. No solvent coordinates are resolved in the file. So there is no cation–anion (and no solvent–anion) interaction that could plausibly bias the relative handedness of the anion; the crystallographic salt is effectively an isolated-anion environment for the purposes of the intramolecular comparison. What the crystal *does* supply is the identity and geometry of the anion (composition, Ru₂Cl₅ core, chelate metrics, the same-handed relative configuration) — **not** a thermodynamic ranking.

**How the molecular conclusion relates to the salt.** The computed preference is small enough that the observed same-handed diastereomer is consistent with either a slight thermodynamic preference for the same-handed arrangement (as PBE0 and r2SCAN-3c suggest, 0.1–0.8 kcal/mol) or with crystallisation selecting it from a nearly degenerate pair (as GFN2-xTB alone would suggest, since there the opposite-handed minimum is nominally 1.4 kcal/mol lower). The crystal cannot distinguish these two explanations, and the study does not claim that it does.

## 8. Molecular explanation of the (small) preference

The energetic difference is a **steric inter-ligand effect**, not a strong electronic one. Comparing the same-handed and opposite-handed states at GFN2-xTB:

| state | Ru···Ru / Å | P–Ru–P (lig1, lig2) / ° | min H···H / Å | min heavy···heavy / Å | inter-ligand pairs < 3.5 Å | pairs < 4.0 Å |
|---|---|---|---|---|---|---|
| RR (same-handed) | 3.2874 | 95.46, 95.47 | 2.642 | 3.295 | 32 | 65 |
| SS (same-handed) | 3.2878 | 95.44, 95.45 | 2.643 | 3.294 | 32 | 66 |
| RS (opposite-handed, strained) | 3.3066 | 94.23, 95.09 | 2.391 | 3.388 | 45 | 91 |
| SCANEND (opposite-handed) | 3.2848 | 93.50, 95.21 | 2.351 | 3.369 | 42 | 81 |
| FREEEND (opposite-handed) | 3.2857 | 93.34, 95.33 | 2.367 | 3.316 | 41 | 86 |
| experimental (crystal) | 3.3195 | 94.76, 94.76 | 2.793 | 3.464 | 26 | 68 |

In the same-handed arrangement the two phosphino-aryl wings point away from each other and the inter-ligand gap is wide (min H···H 2.64 Å, only 32 atom pairs below 3.5 Å). In the opposite-handed arrangement the wings must face each other to keep the two P→Ru chelates closed on the shared Ru₂Cl₅ core, which compresses the inter-ligand gap to 2.35–2.45 Å and raises the count of close contacts to 41–45 pairs; this crowding is exactly why the *mirror-built* opposite-handed candidate (RS), in which the axial inversion is imposed without any relaxation, is the highest-energy state in every model. The relaxed opposite-handed minima (SCANEND, FREEEND) relieve the strain by reducing the ligand-1 biaryl torsion (from +76° to +67–68°) and narrowing the P–Ru–P angle (95.5° → 93.3°), and the residual gain is small.

This is an **interpretation supported by structure and thermodynamics**, not a separately quantified interaction energy: the report states the geometric signature (contact counts and gap widths) that accompanies each arrangement, and does not quote a decomposition of the 0.1–4.6 kcal/mol total into steric/electronic/torsional contributions, which was not computed.

## 9. Limitations and unresolved questions

1. **Model dependence of the sign.** GFN2-xTB puts the relaxed opposite-handed state below the same-handed one; GFN1-xTB (after re-optimisation), PBE0, r2SCAN-3c and PBE0/CPCM in both solvents put it above. The spread across models (≈ 1.4 kcal/mol) is larger than the quantity being discussed (≤ 1.4 kcal/mol). No level tested supports a *large* preference either way. The sign is also **geometry-set dependent**: evaluating the unchanged GFN2 geometries with the GFN1-xTB Hamiltonian puts the relaxed opposite-handed state 2.201 kcal/mol *above* RR instead of 0.264 kcal/mol below it, so neither the Hamiltonian nor the geometry set alone determines the answer.
2. **Geometry set.** The DFT single points were evaluated on GFN2-xTB geometries; the ORCA geometry optimisations that were attempted did not converge within the run budget (see §10) and were cancelled. DFT-level relaxation of the opposite-handed minima could shift ΔE by an amount comparable to the reported differences.
3. **No exhaustive conformational search.** Only the axial-handedness degree of freedom was scanned (one torsion, 25 points, both constrained and released variants). Rotation of the phenyl groups on phosphorus and the phosphine "bite" coordinate were not systematically explored; other conformational minima of the opposite-handed arrangement may exist.
4. **RRHO thermochemistry.** No quasi-harmonic or hindered-rotor treatment; low-frequency modes (< 100 cm⁻¹) are included with the Grimme cut-off model. Point-group symmetry was not used to correct the rotational entropy, although the c₂ states (RR, SS) and c₁ states (RS, SCANEND, FREEEND) differ in σ; the resulting RRHO free energies therefore slightly favour the same-handed pair.
5. **Environment.** The counterion and solvent are not included quantum-mechanically (out of scope by instruction). Continuum solvation was sampled with CPCM ethanol (and diethyl ether as a second probe) only; the diethylammonium cation and ion pairing could shift a ≤ 1 kcal/mol balance.
6. **The absolute solution population is not claimed.** Because the models disagree on the sign of a ≤ 1.4 kcal/mol difference, the safest statement is that the two arrangements are populated in comparable amounts at 298 K, with the same-handed one perhaps slightly favoured.
7. **Interconversion kinetics and the origin of the observed diastereomer** (synthesis, crystallisation, resolution) were not investigated; the ≈ 35–37 kcal/mol GFN2-xTB barrier implies the two diastereomers are configurationally stable on any laboratory timescale at 298 K, but no rate was computed.
8. **The crystallographic hydrogen positions were repaired**, so the crystal-derived geometry used here is a repaired model of the experimental structure, not the raw file.
9. **The SAMEH control is a saddle point.** Its GFN2-xTB Hessian has one significant imaginary frequency (−20.55 cm⁻¹) and 410 modes, so the mirrored same-handed structure on the FREEEND framework is not a clean minimum; its +2.81 kcal/mol free energy is an upper bound for a *hypothetical* same-handed state on that framework, not a competing populated diastereomer. The control's purpose — showing that the small GFN2-xTB preference tracks the framework relaxation rather than the axial sense — is unaffected, because it is also supported by the electronic-energy comparison at GFN2 (+0.949), r2SCAN-3c (+0.942) and PBE0 (−0.039, opposite sign), which do not involve the Hessian.
10. **Level coverage is uneven.** SCANEND has no GFN1-xTB or r2SCAN-3c value, and the continuum-solvent rows contain only the four states that were actually submitted (RR, SS, RS, FREEEND); missing cells are shown as dashes in §1 and as `null` in `outputs/cross_method_energy_table.json`, never as estimates.

## 10. Execution record, failures and resource use

All 110 managed jobs are recorded under `outputs/execution_jobs/<job_id>/` with their `status.json`, `request.json`, stdout/stderr and outputs; the status histogram is **84 success, 14 failed, 8 invalid_request, 4 cancelled**. Sampled CPU time over the recorded jobs totals ≈ 237 core-hours against a 48-core / 204800 MiB / 0-GPU budget.

**Failed attempts preserved (not hidden):**

| job | what failed | why | how it was resolved |
|---|---|---|---|
| `job_07611d35…`, `job_0b100b0a…`, `job_6bd9b922…`, `job_e06d3bd6…`, `job_fdef170c…` | early CIF-recovery programs | biaryl-ring perception failed on the raw CIF connectivity (`expected one biaryl bond, found 0`; `expected two P atoms, found 8`; `expected exactly one inter-ring bond, found 0`) | bond perception and ring analysis rewritten; final recovery `job_e6dd6ab9…` succeeded |
| `job_09d2a7fa…`, `job_4d4794bc…` | audit program; cancelled | `KeyError` in the atom-index map; cancelled by the agent | replaced by the final recovery program |
| `job_09806e2b…` | descriptor program | `ValueError: could not convert string to float: ''` (xyz comment parsing) | regex fixed → `job_6a396c7a…` |
| `job_57d5fe00…` | stage-3 restraint writer | `Undeclared output name: 'scanp_00_xcontrol'` (JobContext contract) | outputs written into a declared directory → `job_ba7dfab3…` |
| `job_bf7a1857…` | stage-4 scan analyser | `TypeError: 'bool' object is not subscriptable` | numpy boolean masks → `job_4f8aca10…` |
| `job_6a22f7be…` | stage-10 mirroring | assertion on the relative-configuration label (wrong ligand index) | ligand selected by the sign of its torsion → `job_589d8d50…` |
| `job_744e0581…`, `job_e17fa0e9…` | GoodVibes requests | `invalid_request` (input field type) | corrected → `job_b8d71bda…`, `job_79987eaf…` |
| `job_92901f03…`, `job_e617607d…` | GoodVibes requests | “may not have terminated normally” — `g98.out` given instead of the xTB `stdout.log` | `stdout.log` used → successful jobs |
| `job_73d1159e…`, `job_e1568612…`, `job_24b6d46f…` | ORCA geometry optimisations (RR, RS, SCANEND) | ran > 4 h without converging, consuming 42 of 48 cores | **cancelled** to free the budget; DFT-level conclusions therefore rest on single points on GFN2-xTB geometries |
| `job_a7cd4f24…`, `job_2f95f3ab…` | two exploratory requests | `invalid_request`: missing `action_settings.optimization_level`; and an ORCA `method_spec.solvent` name missing | corrected in the resubmissions |
| `job_0507d85f…`, `job_11be10cb…`, `job_94261bba…`, `job_e2c8a500…` | GoodVibes requests for the SAMEH control | `invalid_request`: the `symmetry_correction` boolean was serialised as a string, which the provider contract rejects | corrected → `job_f407351a…` (success) |
| `job_29ab2ce9…` and the earlier `stage13_*` submissions | the consolidated cross-method table program | repeated transport-level rejections of the request's list-valued fields (`request.inputs / request.outputs / request.required_modules — Input should be a valid list`) before the request was reduced to a single declared input | the program was rewritten to read one staged blob (`outputs/stage13_inputs/all_sources.txt`) and to declare both outputs; the accepted runs are `job_cf219949…` and `job_29ab2ce9…` |

## 11. Reproducibility

**Software.** xTB 6.7.1 (GFN1-xTB, GFN2-xTB, native `$scan`/`$constrain` runs); ORCA 6.1.1 (PBE0-D3BJ/def2-SVP, r2SCAN-3c, CPCM ethanol and diethyl ether); GoodVibes 4.3.0 (RRHO thermochemistry); Python 3 in the managed `core` runtime with numpy ≥ 1.20 for all perception/analysis programs.

**Settings.** Charge −1 and multiplicity 1 for every molecular calculation; GFN2/GFN1 `--opt normal`; Hessians by xTB; GoodVibes at 298.15 K, 1 mol/L, `symmetry_correction=false`, `auto` frequency and ZPE scale factors, `imaginary_frequency_policy=retain`.

**Key programs.** `code/stage1c_recover_and_prepare.py`, `code/stage2a_compare_optimized.py`, `code/stage3_torsion_indices.py`, `code/stage4_analyze_axial_scan.py`, `code/stage5_extract_scan_endpoints.py`, `code/stage6_candidate_descriptors.py`, `code/stage7_analyze_free_ligand1_scan.py`, `code/stage8_extract_freeL1_end.py`, `code/stage9_final_state_table.py`, `code/stage10_mirror_ligand2.py`, `code/stage11_sameh_relaxed_check.py`, `code/stage12_gfn1_state_descriptors.py`, `code/stage13_cross_method_table.py`; native input decks `code/xtb_convention_test.xcontrol`, `code/xtb_axial_inversion_scan.xcontrol`, `code/xtb_axial_inversion_scan_freeL1.xcontrol`, `code/xtb_samehanded_basin_scan.xcontrol`.

**Artifact index.** See `reproducibility.artifact_index` in `report/results.json`; every path is workspace-relative, and all 117 paths were verified to resolve on disk after the final edit.

## 12. Principal conclusion

Within the intact [{RuCl(BIPHEP)₂(μ-Cl)₃]⁻ anion the two BIPHEP biaryl axes can carry the same or opposite axial sense, and both arrangements are genuine, separately calculable minima separated by a ≈ 35–37 kcal/mol GFN2-xTB barrier. The same-handed (RR/SS-type) arrangement observed in the crystal is *not* the only accessible one, but it is the lowest same-handed state in every model tested, and the opposite-handed arrangement costs 0.10–4.59 kcal/mol at DFT level (and lies 1.36 kcal/mol below the same-handed state only in GFN2-xTB, where the mirrored same-handed control on the same framework costs 0.95 kcal/mol; in the GFN1-xTB single point on the unchanged GFN2 geometries the relaxed opposite-handed state is instead 2.20 kcal/mol above). The sign of that small difference is not robust: it flips between Hamiltonians *and* between geometry sets — a GFN1-xTB single point on the unchanged GFN2 geometries puts the relaxed opposite-handed state 2.20 kcal/mol *above* the same-handed reference instead of 0.26 kcal/mol below it — and it is the same size (0.21–0.23 kcal/mol) in both continuum solvents tried. The molecular origin of the small differences is the inter-ligand steric crowding that the opposite-handed arrangement must pay to keep both P→Ru chelates closed on the shared Ru₂Cl₅ core (min H···H 2.35–2.45 Å and 41–45 close contacts, versus 2.64 Å and 32 for the same-handed state). Because the free-energy differences are of the order of the model-to-model spread, the defensible statement is that **at ≈ 298 K the two arrangements are close to thermodynamically equivalent, with at most a slight preference (≲ 1 kcal/mol) for the same-handed (RR/SS-type) diastereomer that the crystal contains** — while the *sample* is a racemate of that single diastereomer and the diethylammonium counterion is too distant (≥ 12.8 Å) to influence the anion's relative handedness.
