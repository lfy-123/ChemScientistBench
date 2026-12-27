# Case 08 — Ni(OTf)2/(S,S)-tert-butyl-PyBOX-catalyzed [2+2] cycloaddition of benzothiazole with an acylimidazole-substituted bicyclo[1.1.0]butane

## Direct answer

Within the computable model of this run (GFN2-xTB/ALPB(CHCl3), formal-neutral ion-pair callback, 298.15 K), the connected mechanism is: **BCB binds through its imidazole N (not the carbonyl O)**; **benzothiazole N attacks the phenyl-bearing bridgehead C11 in a concerted step that stretches the C9–C11 bridgehead bond** through a validated saddle (imaginary mode −99.5 cm⁻¹, scan-connected endpoints) with a Gibbs barrier of **5.1 kcal/mol**; the ring-opened zwitterionic adduct is stabilized by **−89.2 kcal/mol (Gibbs)**; and C2–C9 closure from that adduct crosses a saddle (imag mode −325 cm⁻¹) with a local Gibbs barrier of **32.1 kcal/mol** (model-sensitive, probably overestimated). The complete computed stereochemical trace assigns **S** to the saturated CH (product atom 27). The competing R-formation branch could not be located (see limitations), so a rigorous ΔΔG‡ cannot be reported; the experimental er 92.5:7.5 corresponds to |ΔΔG‡| = **1.49 kcal/mol** at 298 K, larger than, but of the same order as, the −0.55 kcal/mol difference between the two located closure saddles.

All energies are Gibbs free energies E⇒G at 298.15 K with xTB modified-RRHO thermochemistry (50 cm⁻¹ rotor cutoff), ALPB(CHCl3) solvation with the 1 M gas/solution reference state, charge 0, singlet, from numerical Hessians (–ohess) or single-point Hessians (–hess) at constrained-scan saddle frames. Electronic energies are given alongside where relevant.

## Computational route actually executed

| Stage | Software / backend | Method | Key parameters |
|---|---|---|---|
| Structure building | RDKit 2023.09.6 (managed analysis job) | ETKDGv3 + MMFF, rdCIPLabeler | ligand (S,S) verified; P_R/P_S CIP-verified |
| Catalyst & complexes | xtb 6.7.1 (native jobs) | GFN2-xTB + ALPB(CHCl3) | charge 0, uhf 0, –opt tight, 8–16 cores |
| Entrance profile | xtb 6.7.1 | constrained relaxed scan (`$scan mode=concerted`) | f.c. 0.5, d(N7–C11) 3.0→1.5 Å with d(C9–C11) 1.555→2.30 Å, 16 steps |
| Saddle validation | xtb 6.7.1 | single-point numerical Hessian (–hess) at scan saddle frames; –ohess for minima | imag modes: TS1 −99.5, TS2 −325/−204.5 cm⁻¹ |
| Thermochemistry | xtb (modified RRHO) | G(298.15 K) | imaginary modes inverted; 50 cm⁻¹ rotor cutoff |
| Stereochemistry | RDKit + geometric determinant | det(S–C27, N19–C27, C9–C27 vs H) | calibrated on CIP-verified P_R (−5.68) / P_S (+5.68) |

Temperature 298.15 K throughout; solvent CHCl3 (ALPB implicit); standard state 1 M gas/solution (ALPB default gsolv reference); every profile quantity refers to the common precursor state `pre_complex_min` (or to INT for local closure barriers, as labeled).

## Model construction and a retained failure

The 114-atom callback model contains Ni((S,S)-tBuPyBOX)(κ¹-OTf)⁺, an outer-sphere OTf⁻, benzothiazole (A) and the acylimidazole BCB (B) as one quantum system (formal charge 0). Atom mapping (0-based XYZ indices): Ni 0; PyBOX 1–51; inner OTf 52–59; outer OTf 60–67; A_S5 72, **A_C2/C27 73, A_N7/N19 74**; B_N5 86, B_O8 89, **B_C9 (acyl bridgehead) 90**, B_C10 91, **B_C11 (phenyl bridgehead) 92**.

A first generation of this model (v1) was built with benzothiazole placed too close to the BCB; the initial guess contained <1.6 Å inter-fragment clashes, and during the first constrained optimization GFN2 spontaneously **cleaved the thiazole S–C2 bond (4.0 Å) and formed an S–H bond (1.33 Å)** — an unphysical ring-opened basin. All v1-branch results (including the first INT, TS2 and product complex) were **discarded**; the failure is retained as evidence `ev_contaminated_v1`. The rebuilt v4 precomplex (`outputs/structures/pre_complex_R_v4.xyz`, min contact 2.09 Å, obtained by a 2-parameter orientation search) keeps the thiazole ring intact (S–C2 1.747 Å) through all subsequent calculations.

## 1. Binding and the entrance step

**Binding comparison (electronic energies, same inventory in all three candidates):**

| Candidate | Coordination | ΔE vs cat + free BCB |
|---|---|---|
| cb_n | imidazole-N monodentate, both OTf inner (Ni–N5 1.90 Å) | **−2.79 kcal/mol** |
| cb_o | carbonyl-O monodentate, both OTf inner (Ni–O8 1.96 Å) | +33.36 kcal/mol |
| cb_bi | assembled O,N-chelate | +43.32 kcal/mol (and **not a stable minimum**: relaxes to Ni–N 1.92 Å with O8 detached at 4.17 Å) |

The acyl-imidazole N, not the carbonyl O, is the computed primary BCB anchor. This ordering should be read as semiempirical; Ni–N vs Ni–O preferences can shift at DFT.

**Entrance profile (v4 model, all Gibbs, common reference = physisorbed precomplex minimum `pre_complex_min_v4.xyz`):**

- precomplex: 0.00 (E −212.7386905 Eh, G −212.0161560 Eh)
- **TS1 (concerted N7 attack / C9–C11 stretching): +5.07 kcal/mol (E +4.24)**
- **INT (ring-opened adduct): −89.19 kcal/mol (E −97.98)**

TS1 validation (`outputs/structures/TS1_open_v4.xyz`): single-point Hessian imag mode **−99.5 cm⁻¹** whose displacement is exactly the coupled reaction coordinate (N7–C11 2.40→2.49 Å while C9–C11 1.85→1.81 Å in the reverse direction); the 16-step scan (`outputs/callback/scan_open_v4_traj.log`) connects the physisorbed precomplex (N7–C11 3.0 Å) to the ring-opened INT (N7–C11 1.49 Å, C9–C11 2.28 Å) with the thiazole S–C2 bond intact throughout (1.75→1.68 Å). INT is a true minimum (ohess, lowest mode −4.5 cm⁻¹, no significant imaginary frequencies). Because the entrance barrier is only ≈5 kcal/mol, diffusion/encounter control may compete; the barrierless-assignment alternative was **not** made — a saddle exists and is characterized.

## 2. Closure step and its caveats

From INT, a relaxed scan of d(C2–C9) 4.48→1.55 Å rises to a saddle at 2.02 Å (**+32.1 kcal/mol local Gibbs from INT; −57.1 relative to the precomplex**). The saddle (`outputs/structures/TS2_close_v4.xyz`) has imag mode **−325 cm⁻¹** along C2–C9 bond formation (2.02→1.87 Å displaced). However, this single-constraint scan closes to a structure in which **C9–C11 is only partially broken (2.02 Å)**, and a fully concerted forming/breaking scan rises to +61.5 kcal/mol without closing. The closure barrier magnitude is therefore **model-sensitive and probably overestimated**; the productive closure likely requires enolate/charge redistribution that the formal-neutral GFN2 model handles poorly. This is reported as an honest limitation, not a settled number.

## 3. Stereochemical competition at the saturated CH (C27)

Two independent benzothiazole placements (orientation-searched, ring-intact) produced two attack saddles that are **near-degenerate: ΔE = +0.08 kcal/mol** (S-placement −212.731814 vs R-placement −212.731939 Eh). Two closure scans from two located INT conformers (which differ by 3.3–6.6 kcal/mol in electronic energy, i.e. conformationally) gave closure saddles differing by **ΔΔG‡ = G(TS2,S-face) − G(TS2,R-face) = −0.55 kcal/mol**.

**Configuration assignment.** The chirality determinant det(S–C27, N19–C27, C9–C27 vs H) was calibrated on the CIP-verified free products: P_R_free = −5.68 (⇒ negative = R), P_S_free = +5.68 (⇒ positive = S). The computed complete trace product (`product_complex_v4.xyz`) has determinant **+9.47 ⇒ S**. Both located closure saddles carry the same product-face sign (+9.7, +10.1), i.e. the traced pathway is the S-forming one.

**Comparison with the experimental er.** er 92.5:7.5 at 298 K implies |G‡(minor) − G‡(major)| = RT ln(92.5/7.5) = **1.49 kcal/mol** under the common-precursor/equal-prefactor kinetic model. The computed difference between the two located closure saddles (−0.55 kcal/mol) is smaller than this and of comparable order; but because **both located saddles lead to the same (S) product**, the computed selectivity strength between the true enantiomer-forming processes could not be established — see below. What the calculation does establish is (i) the connected S-forming path and its key-state energetics, and (ii) that any R-forming path must run through a different attack/closure geometry that the rigid-placement searches could not reach.

**Physical origin (comparative structural data).** In the located saddle frames the discriminating contacts are the oxazoline **tert-butyl…substrate distances**: on the higher-energy branch of the attack-saddle comparison the closest tBu…substrate contact is 3.14/3.11 Å versus 3.70/4.08 Å on the lower branch (`outputs/compare_RS.json`; v4-frame equivalents in `outputs/callback/scan_frames_v4/`). This is consistent with tert-butyl steric shielding of one BCB face, the standard PyBOX selectivity picture. These contacts are structural descriptors, not interaction energies; no IGMH/EDA decomposition was computed, and a visual contact or integral value is not claimed as an isolated interaction energy.

## Arithmetic notes (stoichiometry of the computed quantities)

All profile values are single-calculation energies of one 114-atom assembly; no fragment subtraction is involved except for binding, where:

- ΔE_bind(cb_n) = −189.0503140 − (−139.9036823 − 49.1421829) = −0.0044488 Eh = **−2.79 kcal/mol**
- ΔE_bind(cb_o) = −188.9927063 − (−189.0458652) = +0.0531589 Eh = **+33.36 kcal/mol**
- ΔE_bind(cb_bi) = −188.9768353 − (−189.0458652) = +0.0690299 Eh = **+43.32 kcal/mol**

(catalyst and BCB free energies: −139.9036823 and −49.1421829 Eh; all candidates contain the same two-OTf inventory, so no free-OTf correction is needed.)

## Action sequence and provenance

1. `build_models` (managed RDKit job) → fragments + catalyst assemblies, manifest `outputs/structures_manifest.json`.
2. GFN2 optimizations: cat_ionpair, cb_bi, cb_o, cb_n (`outputs/execution_jobs/job_cb7517d8…`, `job_40040074…`, `job_9a346093…`, `job_6de7550b…`).
3. v4 precomplex build (clash-free orientation search) → `outputs/callback/pre_R_v4.xyz`.
4. Concerted opening scan + SP-Hessian at saddle + INT ohess (jobs `job_e5db12c4…`, `job_3b2aacf7…`, `job_0970231a…`).
5. Closure scans (single-constraint, second INT, concerted-failed) + SP-Hessians (jobs `job_85da7468…`, `job_c59bbcff…`, `job_c309832a…`, `job_fdf41714…`, `job_10e75934…`).
6. Product-completion attempt (job `job_b1322e22…` — C9–C11 stretching costs +30 kcal: documented failed candidate), product optimization (job `job_e35c7994…`).
7. Second-branch scans (jobs `job_406ca784…`, `job_f0c0662e…` — mirror placement relaxes to same stereoisomer).
8. Free-species ohess references (cat, A, B, OTf — jobs `job_702fb447…`, `job_d436f9e5…`, `job_6334d383…`, `job_ddb76be1…`).
9. Comparative analysis `code/compare_RS.py` → `outputs/compare_RS.json`; consolidation `code/consolidate_v4.py` → `outputs/summary_v4.json`.

Key structure files: `outputs/structures/{pre_complex_R_v4, pre_complex_min_v4, TS1_open_v4, INT_open_v4, TS2_close_v4, TS2_close_Sface_v4, product_complex_v4, cb_n_gfn2, cb_o_gfn2, cb_bi_gfn2, catalyst_ionpair_gfn2, P_R_free, P_S_free}.xyz`; scan trajectories `outputs/callback/*_traj.log`.

## Main limitations and unresolved items

1. **R-branch not located.** Rigid benzothiazole placements on the opposite BCB face either clash (1.3–1.6 Å) or relax to the same attack stereoisomer; a rigorous ΔΔG‡ between enantiomer-forming processes is therefore not reported. The S assignment follows from the complete computed trace only.
2. **Closure barrier model-sensitive** (32 kcal local, concerted scan fails to close at +61 kcal): requires DFT-level charge-redistribution treatment.
3. **Semiempirical accuracy**: all energies GFN2-xTB; no DFT single-point corrections. Barrier errors of several kcal/mol are expected.
4. **Single conformers**: one catalyst ion-pair conformer and one substrate conformer per state; near-degenerate saddle comparisons (0.08 kcal/mol) are within conformational uncertainty.
5. **Active-species state** (inner/outer OTf distribution, possible solvent coordination) was assumed, not determined; only the three route-specified binding motifs were compared.
6. The v1 generation failure (spurious thiazole ring opening from a clashing initial guess) is retained and all its results excluded from conclusions.
