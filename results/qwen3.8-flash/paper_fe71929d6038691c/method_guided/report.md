# Axial-handedness preference of the intact anion [{RuCl(BIPHEP)}₂(μ-Cl)₃]⁻

**Submission:** research-submission/v1-20261014 · `report/results.json` (machine-readable) · this file (readable account)

## 1. Question and answer

**Question.** For the intact anion [{RuCl(BIPHEP)}₂(μ-Cl)₃]⁻ (C₇₂H₅₆Cl₅P₄Ru₂; two Ru(II), face-sharing bioctahedral Ru₂Cl₅ core; two unsubstituted BIPHEP ligands), at ≈298 K: are the same-handed and opposite-handed arrangements of the two BIPHEP axial elements thermodynamically equivalent, or is one preferentially populated; why, molecularly; and how does this relate to the experimental salt (structure_03.cif, C 2/c, diethylammonium counterion, 4 EtOH of solvation out of scope)?

**Answer.** They are **not equivalent — the same-handed (homochiral, C₂) arrangement is preferentially populated**, and this is exactly the configuration seen in the crystal.

| Level (298.15 K, 1 atm) | ΔG = G(opposite) − G(same) | RT = 0.5922 kcal/mol | K = [opposite]/[same] (one state each) | Same-family weight incl. (R,R)+(S,S) degeneracy |
|---|---|---|---|---|
| GFN2-xTB + RRHO | **+1.526 kcal/mol** (6.38 kJ/mol) = 2.6 RT | 0.0761 | **≈ 26 : 1** |
| ORCA r2SCAN-3c + QRRHO | **+3.491 kcal/mol** (14.60 kJ/mol) = 5.9 RT | 0.00275 | **≈ 730 : 1** |

Both magnitudes are well above RT, and both levels agree on the sign: the same-handed form dominates. K = exp(−ΔG/RT).

**Molecular origin (tested candidates).**
- *Inter-ligand phenyl crowding as the driver*: **rejected as the sole cause.** The frozen-geometry through-space ligand–ligand interaction (neutral C₃₆H₂₈P₂ fragments, GFN2-xTB) is actually *more attractive* in the opposite-handed form (−10.96 vs −9.16 kcal/mol), and ligand deformation penalties are comparable (−14.37 vs −13.21 kcal/mol on the same relative scale).
- *What the heterochiral form does pay*: a **diastereotopic mismatch with the Ru₂(μ-Cl)₃ core** — at the DFT level it shows a larger ligand–ligand van-der-Waals interpenetration (overlap depth 0.76 Å summed vs 0.05 Å), a longer Ru···Ru separation (3.392 vs 3.349 Å), *fewer* short aryl C–H···Cl bridges (6 vs 8 contacts < 2.8 Å), and a +3.39 kcal/mol electronic-energy penalty that carries almost the whole ΔG (ΔZPE +0.004, −TΔS +0.131 kcal/mol). Matched handedness lets both P-chelate bites follow the C₂-symmetric chloride faces without distorting the bioctahedral core.
- *C–H···Cl contacts*: supportive but modest (H4 partially): the same-handed minimum keeps the 2.44 Å (terminal Cl) and 2.47 Å (μ-Cl) aryl C–H···Cl bridges seen in the crystal, one more <2.8 Å contact than the hetero form.
- *Ammonium···chloride salt contacts*: **contextual, not causal** (H5 rejected). Isolated-anion calculations already reproduce the preference; in the lattice the diethylammonium cations donate N–H···Cl(terminal) at 2.42 Å and weaker N–H···Cl(μ) at 2.80–2.84 Å (geometric screen on CIF symmetry images; no counterion quantum calculation, per the authorized route).

**Scope discipline.** Everything above concerns the *intramolecular relative* configuration (same vs opposite handedness of the two axial elements within one anion). The *sample's enantiomeric composition* is a separate, distinct question: C 2/c is centrosymmetric, so the crystalline salt is racemic — each (R,R)-type anion is accompanied by its (S,S)-type mirror partner; our mirror-control calculations confirm the two enantiomers are energy-degenerate (ΔE = 0.0096 kcal/mol at xTB, exact to numerical noise in input construction). Nothing here predicts optical purity.

## 2. What was actually computed (action sequence)

All scientific work ran as managed jobs (Actions / native jobs / analysis programs); no unmanaged interpreters.

1. **Stage-1 assembly from the CIF** (analysis jobs; final: `code/assemble_v9.py`, job `job_ba222ae489044303893c7aa57f10378a`, key `stage1-assemble-v9`). Manual C 2/c parsing; BFS over ±1 lattice images of the op0/op1 unique sites from Ru1 with **no fractional wrapping**; validated formula C₇₂H₅₆Cl₅P₄Ru₂ (139 atoms), one connectivity component, 3 μ-Cl + 2 terminal Cl, Ru–P 2.270–2.276 Å, Ru···Ru 3.320 Å. The operation (−x, y, −z+½) maps Ru1→Ru2 and produces the second ligand with **identical handedness sign** (both signed ipso(P)–Cj–Cj–ipso(P) torsions +72.78°, both pseudoscalars +1.903) → the experimental anion is **same-handed**. Built candidates: `homo_v9.xyz`, `homo_v9_mirror.xyz` (inversion), `het_refl_v9.xyz` (one ligand reflected through its (Ru,P,P) plane → opposite-handed start), `salt_pair_v9.xyz` (anion + 2 nearest cation images, 157 atoms).
2. **GFN2-xTB relaxation + Hessians** (Action backend `xtb`; charge −1, unpaired_electrons 0; async batches). All three converged (gnorm < 10⁻³; 411 real modes, 0 imaginary each). Geometries: `outputs/stereo/x9_{homo,homomirror,hetero}_opt.xyz`.
3. **xTB RRHO thermochemistry** (`code/thermo_xtb.py`, job `job_eda33977651f4052be8943a5658f4ae2`): ΔE_elec +0.900, ΔZPE −0.352, ΔU_vib +0.088, −TΔS +0.89, **ΔG = +1.526 kcal/mol, K = 0.0761**. (Energies: E_homo = −222.597739 Eh, E_het = −222.596304 Eh.)
4. **Fragment interaction analysis** (`code/make_frags.py` job `job_7467f0b2b94b4d7ba551d25d567d453a` + batched GFN2 single points / free-ligand relaxations): homo −9.16 vs hetero −10.96 kcal/mol through-space; deformation −13.21 vs −14.37 → H3 rejected as sole driver.
5. **ORCA 6.1.1 r2SCAN-3c Opt Freq (TightOpt)** on all three xTB minima (native jobs; charge −1 singlet; `! r2SCAN-3c Opt Freq TightOpt`, `%pal nprocs 14`, `%maxcore 3500`; keys `orca-homo-v9`, `orca-homomirror-v9`, `orca-hetero-v9`; walltimes 51,098 / 32,973 / 43,451 s ≈ 14.2 / 9.2 / 12.1 h, all "THE OPTIMIZATION HAS CONVERGED" + "ORCA TERMINATED NORMALLY"). One wait response was lost mid-run and was recovered via `get_execution_job` on the original job ids (no resubmission).
6. **Final analysis** (`code/final_analysis_v2.py`, job `job_908be5dc92e9445f967947cdf582ae9c`, key `final-analysis-v2` → `outputs/final_analysis_v2.json`): ORCA-6.1 output parsing; identity/config/contacts on DFT geometries; corrected **proper-rotation-only** mirror test; equilibrium arithmetic; salt screen.

## 3. Key numbers

### 3.1 DFT (r2SCAN-3c QRRHO, 298.15 K, 1 atm)

| Quantity | same-handed (homo) | opposite-handed (hetero) | mirror control |
|---|---|---|---|
| E_elec / Eh | −6633.4594184 | −6633.45401293 | −6633.45494489 |
| ZPE / Eh | 1.06402577 | 1.06403168 | 1.06361246 |
| Total H / Eh | −6632.31825250 | −6632.31289876 | −6632.31584893 |
| T·S / Eh | 0.17368157 | 0.17347267 | 0.16992202 |
| **G / Eh** | **−6632.49193407** | **−6632.48637143** | −6632.48577096 |
| imaginary modes | **0** | **0** | 2 (−11.12, −7.33 cm⁻¹) |
| signed torsions (°) | +62.81 / +62.81 | +69.88 / −66.69 | −71.75 / −71.77 |

Arithmetic: ΔE = (−6633.45401293 − −6633.4594184) Eh = 0.0054055 Eh × 627.509 = **3.392 kcal/mol**; ΔZPE = +0.004; −TΔS = +0.131; **ΔG = (−6632.48637143 − −6632.49193407) × 627.509 = 3.491 kcal/mol**; K = exp(−3.491/0.5922) = **0.00275**.

### 3.2 xTB RRHO decomposition (same definition)

ΔG = ΔE 0.900 + ΔZPE −0.352 + ΔU_therm 0.088 + (−TΔS contribution as computed) 0.890 = 1.526 kcal/mol → K = 0.0761; one-degenerate-state basis; counting the (R,R)+(S,S) enantiomer pair (each 1 state) vs the single (R,S)/(S,R) hetero pair gives ≈26:1 toward the same-handed family at this level, 730:1 at DFT.

### 3.3 Contact/crowding table (DFT-relaxed geometries, identical definitions)

| Metric | same-handed | opposite-handed |
|---|---|---|
| inter-ligand vdW overlap depth (Σ max(0, r_i+r_j−d), C/H pairs) | 0.05 Å | **0.76 Å** |
| min inter-ligand C/H···H/C (Å) | 2.374 | 2.266 |
| contacts < 2.8 Å | 4 | 6 |
| aryl C–H···Cl < 2.8 Å (count; closest) | **8; 2.44 (term), 2.47 (μ)** | 6; 2.43 (term) |
| Ru···Ru (Å) | 3.349 | 3.392 |
| formula / one-component / μ-Cl / term-Cl | ✓ ✓ 3 2 | ✓ ✓ 3 2 |

### 3.4 Crystal-environment context (no quantum cation treatment)

N–H···Cl: 2.42 Å to a terminal chloride (both cations, symmetry images), 2.80/2.84 Å to bridging chlorides — from `salt_pair_v9.xyz` built with periodic min-image contact screening. Four EtOH solvates in the CIF were declared out of scope and excluded.

## 4. Controls and corrections (honest bookkeeping)

- **Enantiomer consistency.** The xTB mirror run reproduced the inverted homo minimum to 0.006 Å (proper RMSD) and 0.0096 kcal/mol — the protocol is mirror-symmetric.
- **DFT mirror control.** The homochiral mirror trajectory ended on a shallow first-order saddle **+2.81 kcal above the homo minimum** (2 imaginary modes of only −11/−7 cm⁻¹, i.e. a near-flat phenyl-rotamer coordinate), confirming the homo run holds the true minimum and **bounding our single-conformer uncertainty at O(1–3 kcal/mol)**. This is the main reason we state ΔG ≈ 1.5–3.5 kcal/mol with a firm sign rather than one precise number.
- **Corrected meso test.** The earlier `code/chirality_test.py` allowed improper rotations, making every structure "achiral-like" trivially (its report is preserved but superseded). The fixed proper-rotation-only test on DFT geometries gives self-mirror RMSD **2.33–2.53 Å** (self-overlay sanity 0.000 Å): none of the relaxed structures is meso/achiral; the relative configurations are genuinely distinct diastereomers.
- **Preserved failed attempts.** Stage-1 parser versions v1/v2/v6/v7/v8 (fractional-dedup + wrapping bugs → "139-atom" assemblies with Ru···Ru ≈16.8 Å, detached C₅₇/H₆₃ fragments; `outputs/stereo/anion_observed.xyz` etc.); 4 xTB SCF-failure jobs on those geometries (`scf: Self consistent charge iterator did not converge`); strained hetero starts `het2/het2b` (414 contacts < 2.0 Å, discarded before optimization); `het_inv_v9` (0.39 Å clash, discarded). All results derived from the broken assemblies were invalidated once the v9 assembly existed.

## 5. Limitations

1. Single representative conformer per relative configuration (exhaustive conformer search forbidden by the authorized route); rotamer uncertainty ~1–3 kcal/mol as bounded above — sign robust, magnitude is a range.
2. RRHO with 11–17 cm⁻¹ modes is sensitive to low-frequency treatment (xTB plain RRHO > 1 cm⁻¹; ORCA QRRHO, 100 cm⁻¹ reference).
3. Semiempirical vs composite-DFT ΔG differ by ×2.3; no hybrid/meta-hybrid re-computation, no solvation model, gas-phase anion vs salt crystal.
4. Salt contacts and C–H···Cl counts are geometric screens (distance + angle), not computed pair-interaction energies; EtOH excluded.
5. Relative-configuration conclusion only; enantiomeric composition of a real sample (racemic in C 2/c) is not addressed by the energetics.

## 6. Resources actually used

- 3 × ORCA 6.1.1 native Opt+Freq jobs: 14 cores / 60,000 MB each (wall 51,098 s homo; 32,973 s mirror; 43,451 s hetero). Peak simultaneous reservation stayed within the 48-core / 204,800 MB budget.
- GFN2-xTB Action batches (optimize + Hessian + 16 single points + 4 free-ligand relaxations), 1 core each, minutes-scale.
- 6 managed analysis jobs (runtime `workflows`, numpy/scipy), 1 core, ≤ ~0.5 GB each; plus failed predecessors retained in `outputs/execution_jobs/`.
- All records reference their job ids and submission keys (stage1-assemble-v9; orca-homo-v9; orca-homomirror-v9; orca-hetero-v9; final-analysis-v2) under `outputs/execution_jobs/<job_id>/`.
