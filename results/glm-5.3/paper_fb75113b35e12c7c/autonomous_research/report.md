# Thiolate addition to cyclic-enone [3]dendralenes PI1/PI2: computational prediction

## 1. Direct answer

**PI1 (cyclopentenone dendralene) + MeS(-)/MeSH in CHCl3, 298.15 K (1 M standard state, ALPB continuum):**

- The most favorable *initial* sulfur addition site is **alpha (C2)**, the carbon alpha to the ester carbonyl. Free energies of the monoaddition enolates (PI1 + MeS(-) -> EN, ΔG): alpha **−5.8**, beta' (C21, ring alkene) **−0.8**, delta (C5) **+5.7** kcal/mol. Relative to the alpha enolate, the beta' and delta enolates lie +5.1 and +11.5 kcal/mol higher.
- The *protonated* simple monoaddition products (PI1 + MeSH -> H_site, ΔG) are nearly isoenergetic: H_delta **−6.3**, H_beta' **−0.4**, H_alpha **−1.2** kcal/mol; the simple monoadduct product thermodynamic preference is therefore **delta ≈ alpha > beta' within ~6 kcal/mol** — the neutral simple-addition site assignment is *unresolved* at this level of theory, while the initial-anion preference is clearly alpha.
- **Cyclization wins over simple addition for PI1.** The neutral cyclized product formed by alpha-addition followed by 5-exo-trig closure of the extended enolate onto the ring alkene (beta' carbon) is **−25.1 kcal/mol** net (PI1 + MeSH -> CYC_H), i.e. **−18.9 kcal/mol below the best simple monoadduct** (H_delta). The cyclization step itself at the enolate stage is thermoneutral in ΔG (+0.1 kcal/mol; −3.0 kcal/mol in ΔE), so the cyclized well is accessible and not a deep trap of the anion; after protonation the cyclic product is strongly favored.
- **Second MeSH addition to a PI1 monoadduct is thermodynamically competitive but less exergonic per thiol**: H_beta' + MeSH -> bis-thiol product ΔG = **−6.9** kcal/mol (H_delta route: −3.6). This is an incremental *free energy*, not a rate or an observed fraction; it shows the second addition is downhill (thermodynamically allowed) but ~18 kcal/mol less rewarding than the cyclization route (−25.1 kcal/mol for the same first thiol equivalent), so bis-addition is not the thermodynamically preferred fate of the monoadduct enolate.

**PI2 (cyclohexenone analogue):**

- The simple monoaddition enolates are all endergonic or near-thermoneutral in ΔG (PI2 + MeS(-): alpha **+0.4**, delta **+7.7**, beta' **+9.0** kcal/mol) — the initial addition is ~6 kcal/mol *less* favorable than for PI1 at the alpha site.
- The **cyclic product class is strongly preferred** for PI2 as well, but the ranking of cyclic connectivities changes: the 5-membered-ring closure from the alpha enolate (CYC alpha-beta') is **−18.7 kcal/mol** net neutral (PI2 + MeSH), **−14.5 kcal/mol below the best simple product** (H_delta, −4.2). The 4-membered-ring closure from the delta enolate (CYC delta-beta') is only +1.8 kcal/mol — strained and effectively inaccessible. The cyclization step at the enolate stage is strongly exergonic for PI2 (**−14.8 kcal/mol** from EN_alpha), unlike PI1 (+0.1).
- The beta'-origin closures (C20 carbanion attacking chain C2 or C4) are geometrically impossible as normal products (they map to fused 3-membered rings) and were excluded.

**Reliability.** The qualitative conclusions (alpha site favored initially; cyclized product favored over simple addition for both substrates; second addition downhill but less exergonic) are stable across four independent treatments: gas-phase GFN2-xTB energies, ALPB(CHCl3) single-point energies, ALPB free energies at 298.15 K, and GFN1-xTB/ALPB cross-checks (Section 5). Absolute numbers move by up to ~27 kcal/mol between treatments; *relative* selectivities move by only 1–6 kcal/mol. The 5-vs-6-membered ring contrast (PI1 cyclization ΔG +0.1 vs PI2 −14.8) is the least robust number because it depends on conformational/entropy treatment of a newly formed ring.

**Pathway evidence (added in the final revision).** Relaxed distance scans along the forming C–C bond (native xTB constrained optimizations, ALPB chloroform, Section 4b) give closure barriers of **17.4** (PI1 alpha, 5-ring), **27.5** (PI1 delta, 4-ring), and **19.5 kcal/mol** (PI2 delta, 4-ring); the PI2 alpha scan is only partially valid (constrained-optimizer basin jumps below d = 3.0 Å) and bounds its barrier at ≥ 25.2 kcal/mol. No closure is blocked. Fully re-relaxing the scan endpoints (unconstrained reoptimization) shows the RDKit-built anionic structures are ~11–26 kcal/mol above deeper enolate arrangements with the *same sigma connectivity* (pi-bond placement shifted into the ester), and the corrected cyclization dE values are PI1 alpha **−12.6** (was −3.0), PI1 delta **+4.2** (was +5.8), PI2 alpha **−31.0** (was −18.8), PI2 delta **−4.8** (was −2.5) kcal/mol — every sign and ranking is unchanged; magnitudes grow, deepening the cyclized preference.

## 2. Methods, software, and parameters

- **Structure generation**: RDKit 2025.9.5 (managed analysis job `code/build_structures.py`, runtime `core`); ETKDG embedding + MMFF pre-optimization; molecular graphs and E/Z stereochemistry taken from the supplied mapped SMILES in `data/molecular_structures.json`.
- **Geometry optimization**: xTB 6.7.1, GFN2-xTB, gas phase, `--opt normal`, via the `optimize_geometry` Action (backend `xtb`) in two charge-split batches (neutral: charge 0, multiplicity 1; anionic: charge −1, multiplicity 1). All 44 optimizations converged.
- **Solvation**: single-point ALPB (analytical linearized Poisson–Boltzmann) with `chcl3` on the optimized geometries (native xTB jobs, `--gfn 2 --sp --alpb chcl3`), reference state `gsolv` (1 L ideal gas / 1 L solution); the 1 M standard state of the task is applied as the reporting convention.
- **Thermochemistry**: `xtb --hess --alpb chcl3` on optimized geometries (28 species); xTB RRHO (rigid-rotor/harmonic-oscillator with built-in rotor treatment, 298.15 K) provides "total free energy" values.
- **Cross-check**: GFN1-xTB/ALPB single points on the same geometries for 12 key species.
- **Relaxed scans (final revision)**: native xTB 6.7.1 `$constrain` distance scans (`force constant=2.0`, 30 points, `--opt --gfn 2 --chrg -1 --uhf 0 --alpb chcl3`) from the optimized enolates along the forming C–C bond (alpha closures C5–C11; delta closures C2–C11), plus unconstrained GFN2/ALPB reoptimizations of the scan start/end frames. Supporting managed tblite jobs (runtime `quantum`) established that ALPB does not SCF-converge for these anions through the tblite Python API while CPCM(chloroform) does, and that rigid linear-interpolation paths are unusable (atom clashes); both retained as diagnostics.
- **Charge/spin**: all species closed-shell, multiplicity 1; anions charge −1; neutral products charge 0. Methanethiolate is the nucleophile; methanethiol is the explicit proton reservoir in all protonation reactions (counterion not modeled; continuum solvation only).

## 3. Species library

44 species were built (SDFs in `outputs/structures/`, manifest `outputs/species_manifest.json`):
PI1/PI2, MeS(-), MeSH; three monoaddition enolates per substrate (alpha, delta, beta'); three protonated monoadducts per substrate; two valid cyclized anions per substrate (alpha-addition + beta' closure forming a new 5-ring; delta-addition + beta' closure forming a strained 4-ring) plus their protonated forms; nine PI1 bis-thiol anions and seven neutral bis-thiol products.

Two candidate closure families were rejected during validation: the beta'-addition closures onto chain carbons (alpha/gamma) generate fused 3-membered rings (verified by ring perception on the built graphs), and are not chemically meaningful products.

## 4. Key computed quantities

All values in kcal/mol; `ΔE(gas)` = GFN2 gas-phase electronic energies; `ΔE(ALPB)` = GFN2+ALPB(CHCl3) electronic energies; `ΔG` = ALPB free energies at 298.15 K (xTB RRHO). Full table: `outputs/reaction_energies.csv`, `research/reaction_energies.csv`.

| Reaction | ΔE(gas) | ΔE(ALPB) | ΔG(298) |
|---|---|---|---|
| PI1 + MeS− -> EN_alpha | −43.3 | −18.4 | −5.8 |
| PI1 + MeS− -> EN_beta' | −52.4 | −14.0 | −0.8 |
| PI1 + MeS− -> EN_delta | −36.4 | −6.9 | +5.7 |
| PI2 + MeS− -> EN_alpha | −40.4 | −11.8 | +0.4 |
| PI2 + MeS− -> EN_beta' | −38.0 | −4.5 | +9.0 |
| PI2 + MeS− -> EN_delta | −37.0 | −5.7 | +7.7 |
| PI1 + MeSH -> H_alpha (net) | −19.8 | −17.8 | −1.2 |
| PI1 + MeSH -> H_delta (net) | −27.6 | −23.3 | −6.3 |
| PI1 + MeSH -> H_beta' (net) | −20.5 | −17.3 | −0.4 |
| PI1 + MeSH -> CYC_H(alpha,beta') | −51.7 | −44.1 | −25.1 |
| PI1 + MeSH -> CYC_H(delta,beta') | −32.0 | −23.6 | −5.7 |
| PI2 + MeSH -> H_alpha (net) | −18.9 | −15.1 | +2.3 |
| PI2 + MeSH -> H_delta (net) | −24.1 | −21.1 | −4.2 |
| PI2 + MeSH -> H_beta' (net) | −20.6 | −14.2 | +3.6 |
| PI2 + MeSH -> CYC_H(alpha,beta') | −45.2 | −38.7 | −18.7 |
| PI2 + MeSH -> CYC_H(delta,beta') | −29.0 | −16.9 | +1.8 |
| PI1 EN_alpha -> CYC (ring closure) | −10.6 | −3.0 | +0.1 |
| PI2 EN_alpha -> CYC (ring closure) | −28.7 | −18.8 | −14.8 |
| PI1 H_beta' + MeSH -> BI_H | −27.3 | −23.8 | −6.9 |
| PI1 H_delta + MeSH -> BI_H | −20.4 | −19.6 | −3.6 |

Stoichiometric expressions and arithmetic (example, PI1 cyclized neutral product):
ΔG = G(PI1_CYC_H_alpha-beta_prime) − G(PI1) − G(MeSH) = (−62.534399 + 55.097528 + 7.396814) Eh × 627.5094740631 kcal/mol/Eh = −25.14 kcal/mol.

All reaction energies are atom-balanced: anionic comparisons use PI + MeS(-) -> anion (same total atoms/charge); neutral comparisons use PI + MeSH -> neutral product; protonation steps use EN + MeSH -> H + MeS(-); the second-addition neutral step uses H + MeSH -> BI_H (both SMe groups retained, H transferred to the alkene partner carbon).

## 4b. Pathway evidence: relaxed ring-closure scans (final revision)

To move beyond endpoint thermodynamics, the four ring closures were scanned along the forming C–C bond with constrained optimization (native xTB, GFN2 + ALPB chloroform, charge −1, singlet, `force constant = 2.0`, 30 points; setup in `outputs/xtb_scan_setup.json`, profiles in `outputs/xtb_scan_energies.json`):

| Closure | d range (Å) | relaxed-scan barrier (kcal/mol) | peak at d (Å) | valid basin |
|---|---|---|---|---|
| PI1 alpha (5-ring, C5–C11) | 3.46 → 1.54 | **17.4** | 2.33 | yes |
| PI1 delta (4-ring, C2–C11) | 3.10 → 1.58 | **27.5** | 2.11 | yes |
| PI2 alpha (5-ring, C5–C11) | 4.35 → 1.54 | **≥ 25.2** | (3.09, valid segment end) | partially — basin jump below d = 3.0 Å |
| PI2 delta (4-ring, C2–C11) | 3.06 → 1.58 | **19.5** | 2.14 | yes |

Interpretation: none of the closures is blocked; the 5-ring alpha closure of PI1 has the lowest barrier of the PI1 closures, consistent with it being the productive pathway, and the 4-ring delta closures are ~10 (PI1) and 4.4 (PI2) kcal/mol higher in barrier. The PI2 alpha profile is unreliable below 3.0 Å because the constrained optimizer collapses into a spurious C–C-bonded basin (energy discontinuities of >100 kcal/mol between adjacent points); its 25.2 kcal/mol value is a *lower* bound along the valid segment.

**Endpoint correction discovered by the scans.** Unconstrained reoptimization of the scan endpoint geometries (4 + 4 native jobs) lowers *both* the enolates (by 11–14 kcal/mol) and the cyclized anions (by 20–26 kcal/mol) relative to the RDKit-built library structures, with identical sigma connectivity but a different pi-bond placement (conjugated C=C shifted into the ester enolate; e.g. C9–C13 1.37 Å vs 1.47 Å). The corrected cyclization electronic energies (ALPB, both endpoints relaxed) are:

| Step | library dE | corrected dE |
|---|---|---|
| PI1 EN_alpha → CYC(alpha) | −3.0 | **−12.6** |
| PI1 EN_delta → CYC(delta) | +5.8 | **+4.2** |
| PI2 EN_alpha → CYC(alpha) | −18.8 | **−31.0** |
| PI2 EN_delta → CYC(delta) | −2.5 | **−4.8** |

Signs and rankings are unchanged; the cyclized preference deepens. These are electronic energies without Hessian corrections (no free energies at the corrected geometries), so the ΔG table of Section 4 retains the library-geometry values and the correction is reported alongside.

Failed/diagnostic attempts retained as evidence of method development: rigid linear-interpolation scans of 164 frames evaluated with the tblite Python API in gas phase (162/164 SCF-converged) and CPCM chloroform (164/164) are *invalid* as reaction paths — the rigid paths drive non-reacting atoms into steric clash (H–H distances down to 0.2 Å), producing unphysical 60–1600 kcal/mol mid-path energies (`outputs/scan_energies.json`, `outputs/scan_energies_cpcm.json`); ALPB through the tblite API never SCF-converged for these anionic frames even with 500 cycles, damping 0.25, restart from converged gas wavefunctions, or elevated electronic temperature, while CPCM with the same permittivity converged immediately (`outputs/alpb_diagnostic.json`). All reported solvated scan numbers therefore come from the native xtb executable. An ASE+tblite constrained-relaxation scan (gas phase, 159/164 frames converged, `outputs/relaxed_scan_energies.json`) shows the same smooth barrier shapes (maxima 17–22 kcal/mol in the well-behaved segments) but also exhibits occasional constrained-optimizer basin jumps; it is superseded by the native xtb scans.

## 5. Robustness / sensitivity evidence

1. **Treatment sensitivity (same geometries, same method family)**: for the decisive contrast "cyclized vs best simple neutral product", the values are:
   - PI1: ΔE(gas) −24.1, ΔE(ALPB) −20.9, ΔG(ALPB) −18.9, ΔE(GFN1/ALPB) −23.0 kcal/mol → the cyclized preference of 19–24 kcal/mol survives every treatment.
   - PI2: −21.1, −17.6, −14.5, −18.6 kcal/mol → same conclusion.
2. **Hamiltonian sensitivity**: GFN1 vs GFN2 (both ALPB, same geometries) shifts net-neutral reaction energies by at most 1.7 kcal/mol and never changes a sign for the key comparisons.
3. **Gas vs solvent**: solvation stabilizes the separated anion (MeS−, ΔGsolv = −59.4 kcal/mol) far more than any covalent product (−8 to −53), so anionic endpoint energies compress by 20–40 kcal/mol upon solvation; neutral-product relative energies shift by only ~2–5 kcal/mol. All selectivity conclusions are drawn from the solvated values.
4. **PI1 vs PI2 as an internal contrast**: the same computational protocol finds the initial alpha addition 6.3 kcal/mol less favorable and the ring closure 14.9 kcal/mol more exergonic for PI2 than PI1 — a chemically consistent signature of the extra ring methylene (relief of ring fusion strain in the cyclohexenone case, better preorganization of the chain for cyclization).
5. **Vibrational validation**: 15 of 28 Hessian jobs show one or more small imaginary frequencies (|ν| between 20 and 140 cm⁻¹, e.g. PI1: −55 cm⁻¹, PI2_EN_beta': −139 cm⁻¹), typical of floppy torsions of the conjugated ester chain at the `normal` optimization level. These do not indicate wrong connectivities (graph checks on the optimized geometries confirm the intended bond networks) but add an entropy uncertainty of roughly ±2–5 kcal/mol to ΔG values.

## 6. Interpretation and caveats

- **Stable endpoint vs accessible route**: the cyclized product is the deeper thermodynamic well for both substrates, and the relaxed scans (Section 4b) now provide pathway-level evidence: barriers of 17–28 kcal/mol along the forming bond, none blocking. For PI1 the ring-closure step at the enolate stage is thermoneutral in library ΔG (+0.1; corrected dE −12.6) and the subsequent protonation of the cyclic anion is strongly exergonic (−19.4 kcal/mol vs MeSH), so the cyclized product is accessible and thermodynamically trapped. For PI2 the closure step is exergonic (−14.8 library ΔG; −31.0 corrected dE), making the cyclic route dominant. The scan barriers are constrained-potential maxima, not located saddle points; no TS frequencies or Eckart/variational corrections were computed.
- **Second addition**: the incremental ΔG (−6.9 kcal/mol from H_beta') establishes thermodynamic competitiveness, *not* a rate or product fraction. Because the competing cyclization route converts the same monoaddition enolate into a product 18.9 kcal/mol lower, the bis-thiol product is predicted to be a minor thermodynamic sink; its actual fraction would depend on MeSH concentration and kinetics (not computed).
- **1 M standard state** is a reporting convention; the ALPB `gsolv` reference state (1 L gas / 1 L solution) applies. No explicit counterion, ion-pairing, or concentration effects are included.
- **Conformational sampling**: one ETKDG conformer per species was optimized; conformer degeneracies can shift ΔG by a few kcal/mol, which matters for the small (≤6 kcal/mol) gaps among simple monoadduct isomers but not for the ≥14 kcal/mol cyclization preferences.

## 7. File paths (evidence)

- Structure library (SDF seeds): `outputs/structures/` (44 files), manifest `outputs/species_manifest.json`, build report `outputs/structure_report.txt`; builder `code/build_structures.py`.
- Optimized geometries: `outputs/opt_structures_v/`, XYZ conversions `outputs/xyz/`; conversion job `code/sdf_to_xyz.py`.
- Optimization batch jobs: `outputs/execution_jobs/` (job dirs for each species; e.g. `outputs/execution_jobs/job_ed3cdbe2f8eb4dcf9d4938a0f91be467/`).
- Energy tables: `outputs/xtb_opt_energies.json` (gas E), `outputs/xtb_alpb_energies.json` (ALPB E), `outputs/xtb_alpb_free_energies.json` (ALPB G, 298.15 K), `outputs/xtb_gfn1_alpb_energies.json` (GFN1 cross-check), consolidated `outputs/all_energies.json`.
- Reaction table: `outputs/reaction_energies.csv` / `.json`, copies in `research/`.
- Hessian diagnostics: `outputs/xtb_hess_imag_freqs.json`.
- Analysis program: `code/final_analysis.py`; method notes `research/method_summary.json`.
- Pathway scans (final revision): setup `outputs/xtb_scan_setup.json`, scan inputs `code/xtb_scan_runs/`, profiles `outputs/xtb_scan_energies.json`, endpoint corrections `outputs/scan_correction.json`, `outputs/reopt_endpoint_energies.json`; scan job dirs `outputs/execution_jobs/job_66376bca5c2442c8bb9fdb85d39fb50a/` (PI1 alpha), `job_4368c43ec1a6432488d54107f0020291/` (PI1 delta), `job_8b9cc1d9c0b54ff9a8ae7d5ddeff830d/` (PI2 alpha), `job_d516d8f870434828809a34d413e44b1f/` (PI2 delta), endpoint reoptimizations `job_3a890d6ee1ca46e0a80bc8d27ba619be/`, `job_480b36ff083e490fb9bb29a30db14f59/`, `job_26a96cd0dd3640acb3de6a75bd22a7a3/`, `job_0bfda2fa635d4cea8f2229d0d72dc043/`, frame-0 reoptimizations `job_905f9211d8db4814b26683f0a9a86db0/`, `job_c67ac5eeeca34cbc9fc66d59be8c8ebf/`, `job_6b66bee756674616845e034b1f2da514/`, `job_f5d2fd7b9ed64a6ea97b724cdaa3fbf7/`.
- Diagnostic scans: rigid interpolation `outputs/scan_frames.tar.gz` (164 frames), tblite gas/CPCM single points `outputs/scan_energies.json`, `outputs/scan_energies_cpcm.json`, ALPB convergence diagnostic `outputs/alpb_diagnostic.json`, ASE constrained relaxation `outputs/relaxed_scan_energies.json`; programs `code/build_scan_images.py`, `code/run_scan_energies.py`, `code/run_scan_energies_cpcm.py`, `code/relaxed_scan.py`, `code/diag_alpb.py`.

## 8. Resource use

- 2 batch submissions for geometry optimization (44 species, 2 cores each, ~20–35 s per species; batches `stage2-xtb-opt-neutral-v2`, `stage2-xtb-opt-anionic-v2`).
- 40 ALPB single-point native jobs (~1.5 s each), 28 Hessian/thermo jobs (~7–10 s each), 12 GFN1 cross-check jobs (~1.5 s each).
- 4 managed analysis jobs (structure building, SDF->XYZ, final analysis, plus earlier iterations).
- Final-revision pathway jobs: 4 constrained-scan native jobs (~25–45 s each, 1 core), 8 unconstrained reoptimization native jobs (~2–3 s each), 5 managed analysis jobs (tblite single points on 164 frames ×2 treatments ≈ 4 min wall / 70 min CPU; ALPB diagnostic; ASE relaxed scan ≈ 50 min wall / 5 h CPU).
- Total wall time of the computational phase ≈ 3 h (≈ 1.5 h for the endpoint pipeline + ≈ 1.5 h for the pathway scans and revisions); peak memory per job < 1.3 GB; CPU budget (48 cores) never saturated because jobs are small and were run mostly serially per tool call.
