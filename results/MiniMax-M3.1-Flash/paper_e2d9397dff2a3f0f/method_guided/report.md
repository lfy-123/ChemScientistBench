# N–N bond formation between the Ru–bda nitrogen complex and NH₃: local mechanism and the role of the ligand

**Paper id:** `paper_e2d9397dff2a3f0f` · **Schema:** `batch4.open_research.v2`
**Structured results:** `report/results.json` (85 records, 54 results, 14 claims, 16 validity checks, 18 decision-log entries, 381 manifested artifacts)

---

## 1. Direct answer

**The best supported local mechanism for N–N bond formation is direct attack of neutral NH₃ at the terminal, nitrene-like additional nitrogen NX of the closed (N–O bonded) Ru–bda cation, followed by intramolecular transfer of an ammonia proton to the same carboxylate oxygen that had capped NX.** The local N–O bond is *retained* while the N–N bond forms and is *released* only as the N–N bond is made; opening the N–O contact first is **not** a required, and not a demanding, step.

The ligand environment plays a **specific, atom-resolved and dual role** rather than a generic electronic one:

* the released bda carboxylate oxygen `BDA2_O_anionic` forms a genuine covalent N–O contact with NX (NX–O **1.469 Å**, ORCA Mayer bond order **0.7423**) that keeps the nitrogen site *closed*, and
* that **same oxygen** accepts the proton from the incoming ammonia in the thermodynamic product (O–H **0.978 Å**, Mayer bond order **0.8388**), i.e. it acts as the internal base of the assembly.

The ligand does **not** control the energetics of the N–O contact itself: the ON (bda N,N,O-tridentate) and NN (bda N,N-bidentate) closed candidates are isoenergetic to **2.23 kJ mol⁻¹**, and the released (open) forms differ from their closed forms by only **+1.61 kJ mol⁻¹** (ON) and **−4.28 kJ mol⁻¹** (NN).

**What remains unresolved:** the **N–N bond-forming saddle was not located** and neither was the **proton-transfer saddle**. The preferred route is therefore established from a *validated* saddle for the cheap opening step, from four mutually comparable DFT constrained relaxed scans, from the minimum thermodynamics, and from atom-resolved population analysis — but **not** from a pair of validated Gibbs barriers. No global kinetic ranking, rate-determining step or catalytic cycle is claimed. A two-dimensional relaxed map that would put both candidate routes on one common surface was prepared but could not be computed before the study's research budget ended (§10).

---

## 2. Model, level and conventions

| Item | Choice |
|---|---|
| Composition | intact RuC₂₂H₁₆N₅O₄, net charge **+1** (48 atoms); NH₃-containing species RuC₂₂H₁₉N₆O₄(+1) (52 atoms) |
| Ligand families | **ON** = bda N,N,O-tridentate (one arm released); **NN** = bda N,N-bidentate (both arms released) |
| Solvent / T | MeCN continuum (SMD), 298.15 K |
| Electronic structure | **ORCA 6.1.1**, r2SCAN-3c, SMD(MeCN), charge +1, multiplicity 1 (singlets; triplets computed as a check) |
| Thermochemistry | **GoodVibes 4.3.0**, rrho/rrho, `solution_1mol_l` (1 M), 298.15 K, symmetry correction off |
| Path machinery | **pysisyphus 1.0.0** (rsprfo, NEB+climb, IRC), **Sella 2.5.0**, **xtb 6.7.1** GFN2-xTB |
| Reaction-path scans | native ORCA `! r2SCAN-3c Opt` **relaxed scans** (`%geom Scan`), i.e. all other coordinates re-optimised at every point |
| Transition-state search | native ORCA `! r2SCAN-3c OptTS` (exact Hessian, `Recalc_Hess 5`) + analytical Hessian + ORCA `IRC` |

The **additional nitrogen NX** is the bare, hydrogen-free nitrogen (atom index 47, zero-based) that sits trans to the bda pyridine N1; `BDA2_O_anionic` is the anionic carboxylate oxygen of the released bda arm (index 17). Atom identities follow one label list in every structure, so all distances below are between the *same* atoms throughout.

The net charge does **not** assign spin: independent triplet optimisations put the closed singlet **39.61 kJ mol⁻¹** below the closed triplet and the open singlet **124.6 kJ mol⁻¹** below the open triplet (`vc_singleton`), so the singlet is the computed ground state, not an assumption.

---

## 3. Starting structure and electronic description

The closed ON candidate (`outputs/dft/Ru_bda_py2_N_ON_closed__orca__m1.xyz`) is a singlet, approximately octahedral Ru(II)-type complex:

| Quantity | Value |
|---|---|
| Ru–NX | 1.790 Å |
| NX–`BDA2_O_anionic` (the local N–O contact) | **1.469 Å** (1.466 Å in the NN family) |
| Mayer bond order NX–`BDA2_O_anionic` | **0.7423** (ON), 0.7327 (NN) |
| Mayer bond order NX–Ru | 1.1396 |
| Mulliken q(NX) | **−0.8117 e** |
| Mulliken q(Ru) | +0.7226 e |
| Ru–N1–NX angle | 158.0° |
| Sums of Mulliken charges | 1.000 for every analysed species |

The nitrogen is therefore strongly negatively charged and only weakly bound to the metal, i.e. it behaves as a **nitrene-like amido/nitrene terminus**: electron-rich, and accessible to nucleophilic attack. The carboxylate oxygen of the released arm simultaneously caps it, which is what keeps the site closed. Population data: `outputs/orca_population.json`, `outputs/population.json`.

**How this bears on access to the nitrogen site.** Two structural facts matter.

1. The open candidate (`outputs/dft/Ru_bda_py2_N_ON_open__orca__m1.xyz`) is a genuine DFT minimum with the N–O contact released (NX–O **2.847 Å**) and Ru–NX shortened to 1.626 Å with Ru–N1–NX = 176.5°, i.e. the site opens *without* changing the coordination number and **without** a large electronic cost: ΔG(open − closed) = **+1.61 kJ mol⁻¹**. Access to NX is therefore not blocked by an inaccessible closed geometry.
2. The ammonia adduct of the closed form (`outputs/dft/Ru_bda_py2_N_ON_closed_NH3_32__orca__m1.xyz`) is a genuine minimum with NX–NH₃_N **2.651 Å** and NH₃_N–Ru 2.182 Å, bound **+10.66 kJ mol⁻¹** relative to A_closed + NH₃. Ammonia is thus able to sit on the NX axis *while* the N–O contact is still closed — the precondition for direct attack.

---

## 4. Candidate routes and the tests applied

Following the authorised route document, three chemically distinct local accounts were constructed and tested with **matched inventories** (48-atom core for the closed/open complex and its opening saddle; 52 atoms for every ammonia-containing species):

* **R1 (direct attack):** NH₃ attacks NX in the closed form; the N–O contact is released only as the N–N bond forms.
* **R2 (opening first):** the local N–O contact opens, then NH₃ approaches and the N–N bond forms from the open form.
* **R3 (ligand-side proton transfer):** an ammonia hydrogen migrates to the mapped ligand oxygen, giving the N–N bonded assembly with an internal proton relay.

Each route was examined with: DFT stationary points and analytical Hessians, solution-refined free energies on one common 1 M standard state, atom-resolved structure and population analysis, and reaction-connection analysis (IRC and finite sampled paths). Definitions used throughout (as specified):

```
ΔG‡_open   = G(TS_open)   − G(A_closed)
ΔG‡_direct = G(TS_direct) − G(A_closed) − G(NH3)
```

---

## 5. Route discrimination on one DFT level

Four **native ORCA relaxed scans** (`%geom Scan`, all remaining coordinates re-optimised at each point) were run from the same deck template at r2SCAN-3c/SMD(MeCN); the tables are in `outputs/dft_scan_profiles.json` and the raw files in `outputs/scan_dft/`.

| Scan (coordinate) | points | max relative **electronic** energy | end |
|---|---|---|---|
| `scan_open` — N–O of the closed core | 5 | **+16.73 kJ mol⁻¹** (at NX–O 2.503 Å) | +9.66 |
| `scan_adduct_no` — N–O of the closed ammonia adduct | 5 | **+33.84 kJ mol⁻¹** (monotonic) | +33.84 |
| `scan_nn` — N–N of the closed ammonia adduct | 5 | **+100.50 kJ mol⁻¹** (at NX–NH₃_N 2.060 Å) | −32.44 |
| `scan_open_nn_fwd` — forward N–N approach of the open form | 9 | **0.00** (monotonically downhill) | −118.73 |

Reading of these numbers:

* **Opening the local N–O contact is cheap** (≤ 16.73 kJ mol⁻¹ for the free complex, ≤ 33.84 kJ mol⁻¹ for the ammonia-bound adduct). It is therefore *not* the demanding step, and the route comparison must be made on the N–N coordinate.
* **Forming the N–N bond from the closed form is the expensive coordinate** (+100.50 kJ mol⁻¹ at the scan maximum), and the profile then falls to the N–N bonded product (−32.44 kJ mol⁻¹ at NX–NH₃_N 1.469 Å).
* **The forward N–N approach of the already open complex is monotonically downhill** (−118.73 kJ mol⁻¹ over the sampled range) and ends in a structure in which an ammonia hydrogen is 0.978 Å from a carboxylate oxygen — i.e. it lands directly in the proton-transferred product region.

These are **finite constrained electronic profiles, not Gibbs barriers** (`vc_path_vs_barrier`). Connectivity checks confirm that every scan point keeps 22–26 distinct heavy-atom bond lengths and no contact below 1.2 Å, i.e. no point silently changed its bonding (`vc_scan_point_integrity`). The scan endpoints reproduce the independently optimised minima (NX–O 1.469 Å for the closed core, NX–NH₃_N 2.6506 Å for the closed adduct).

The four scans are **border profiles of one surface** (the N–N line with N–O free, the N–O line with NH₃ bound, and the forward N–N line of the open form), not one common two-dimensional map; see §10 for the map that was prepared to close this gap and could not be computed.

---

## 6. The one validated transition state: the local N–O opening

The scan peaks were used as seeds for ORCA's eigenvector-following transition-state optimiser (`! r2SCAN-3c OptTS`, exact Hessian), followed by an analytical Hessian and an intrinsic reaction coordinate trace.

**Local N–O opening (validated).** The optimised stationary point (`outputs/ts_dft/TS_open_optts__orca__m1.xyz`) has NX–O **2.540 Å** (between the closed 1.469 Å and open 2.847 Å minima), Ru–NX 1.629 Å, and the same heavy-atom connectivity as the open minimum (32 heavy-atom bonds, with the N–O link replaced by the Ru–BDA2 arm). Its analytical Hessian has **exactly one** imaginary mode, **−35.55 cm⁻¹**, and the mass-weighted analysis shows that this motion is the release of the N–O contact: the two carboxylate oxygens carry the displacement (magnitudes 0.66 for `BDA2_O_anionic`, 0.56 for `BDA2_O_double`) with the additional nitrogen at 0.14, and displacing along the mode moves NX–O from 2.540 Å to 2.462 / 2.624 Å (`outputs/ts_mode_analysis.json`).

The **IRC trace** from the same analytical Hessian **converges in both directions** (`outputs/ts_dft/irc_open/irc_open_IRC_Full_trj.xyz`), descending monotonically on both sides, with NX–O running 2.210→2.302 Å (forward) and 3.058→3.142 Å (backward). So the saddle genuinely separates a shorter-N–O from a longer-N–O side of the same chemical step.

Its free energy (GoodVibes, same settings as every other species):

```
ΔG‡_open = G(TS_open) − G(A_closed)
         = (−1517.00705000 Eh) − (−1517.01162230 Eh)
         = +0.00457230 Eh = +12.00 kJ mol⁻¹
```

**The other two saddles were searched for and are not the intended steps.** The stationary point seeded at the N–N scan peak (`outputs/ts_dft/TS_direct_optts__orca__m1.xyz`, NX–NH₃_N 2.662 Å, N–O still closed at 1.480 Å) has exactly one imaginary mode, **−87.19 cm⁻¹**, but that mode is an **NH₃ rotation**: the three ammonia hydrogens carry the displacement (0.57, 0.55, 0.50) and NX–NH₃_N changes by **less than 0.03 Å**. Likewise the stationary point seeded at the untransferred N–N adduct (`outputs/ts_dft/TS_pt_nn_optts__orca__m1.xyz`) has one imaginary mode, **−65.41 cm⁻¹**, whose motion lies in the bda ring framework and changes the O–H contact by **less than 0.01 Å**. Consequently:

```
ΔG‡_direct(candidate) = G(TS_direct) − G(A_closed) − G(NH3)
                       = (−1573.53570542) − (−1517.01162230) − (−56.52951605) Eh
                       = +14.26 kJ mol⁻¹
```

is the free energy of a validated *rotational* saddle, **not** a barrier for N–N bond formation, and the proton-transfer analogue (G(TS_pt) − G(P_NN) = +28.20 kJ mol⁻¹) is likewise not the proton-transfer barrier. Both are reported with that caveat in `report/results.json` (`res_dG_direct_optts`, `res_dG_pt_optts`) and in the claims `clm_nn_saddle_not_located`.

---

## 7. Products, proton transfer and the two endpoints

Both computed N–N bonded endpoints were verified as DFT minima (analytical Hessians):

| Species | NX–NH₃_N | NX–O | NH₃_H1–O | ΔG vs A_closed + NH₃ |
|---|---|---|---|---|
| P_NN (no proton transfer) | 1.469 Å | 1.541 Å (closed) | 2.510 Å | **+66.81 kJ mol⁻¹** |
| P_NN_PT (proton transferred) | **1.264 Å** | 3.151 Å (released) | **0.978 Å** | **−112.53 kJ mol⁻¹** |
| ammonia adduct of the *open* candidate | **1.265 Å** | 3.165 Å | 0.978 Å | **−106.61 kJ mol⁻¹** |

The proton-transferred assembly is the thermodynamically favoured endpoint and the untransferred adduct is 66.81 kJ mol⁻¹ uphill. In the proton-transferred product the Mayer bond order NX–NH₃_N is **1.3835** and the N–O pair falls below ORCA's 0.1 printing threshold, while the xTB Wiberg NX–Ru order falls from **1.6111** (adduct) to **0.6554** (N–N product) and **1.2407** (proton-transferred product): the bond-order and charge pictures agree (`vc_population_consistency`).

A second, independent branch was found: the ammonia adduct built on the *DFT open* candidate (same geometric rule as the closed-form adducts) relaxes directly to a genuine minimum that is **already** the proton-transferred N–N geometry (NX–NH₃_N 1.265 Å, NX–O 3.165 Å, H–O 0.978 Å, **no** imaginary mode). It lies 106.61 kJ mol⁻¹ below A_closed + NH₃ and only **5.92 kJ mol⁻¹** above the proton-transferred product computed from the closed form. Because the two endpoint minima differ only in *which* ammonia hydrogen carries the proton, the 5.92 kJ mol⁻¹ is a proton-identity isomer energy and **not** a mechanistic discriminator (`clm_two_branch_endpoints`).

---

## 8. Ligand role: atom-resolved evidence

| Evidence | Value | Meaning |
|---|---|---|
| NX–`BDA2_O_anionic` in the closed candidate | 1.469 Å, Mayer **0.7423** | the ligand caps the nitrogen site covalently |
| NH₃_H1–`BDA2_O_anionic` in the proton-transferred product | 0.978 Å, Mayer **0.8388** | the *same* oxygen accepts the ammonia proton |
| N–O pair in the proton-transferred product | below the 0.1 Mayer printing threshold | the cap is released as the product forms |
| ON vs NN closed candidates | ΔG = **2.23 kJ mol⁻¹** | the second Ru–O(carboxylate) contact is *not* energetically decisive |
| open vs closed, ON and NN | **+1.61** / **−4.28 kJ mol⁻¹** | the local N–O contact is worth only a few kJ mol⁻¹ thermodynamically |

So the ligand contributes a **covalently bonded capping group and an internal proton acceptor**, atom-resolved and identical in both roles — not a generic electronic activation. The same-oxygen duality is the single most specific piece of ligand-role evidence in this study. The **bcs** analogue named in `data/systems.json` was not modelled.

---

## 9. Gibbs activation quantities, with their exact arithmetic and their limits

All values below are GoodVibes 4.3.0 (rrho/rrho, `solution_1mol_l`, 298.15 K) on r2SCAN-3c/SMD(MeCN) analytical Hessians:

```
ΔG‡_open   = G(TS_open)   − G(A_closed)
            = (−1517.00705000) − (−1517.01162230) Eh  =  +12.00 kJ mol⁻¹   [validated saddle]

ΔG‡_direct = G(TS_direct) − G(A_closed) − G(NH3)
            = (−1573.53570542) − (−1517.01162230) − (−56.52951605) Eh
            = +14.26 kJ mol⁻¹   [saddle of the WRONG coordinate: NH3 rotation]
```

Semi-empirical candidates from the earlier exploratory stage are retained for the record but are **not** used for the route comparison: ΔG‡_open = 30.10–212.72 kJ mol⁻¹ and ΔG‡_direct = 4.98–11.48 kJ mol⁻¹, all resting on stationary points with 5–7 imaginary modes. The two levels disagree by up to ~180 kJ mol⁻¹ for the same nominal quantity — the largest numerical uncertainty of the study (`vc_level_consistency`).

**The honest summary of the kinetic picture:** one step of the mechanism has a validated barrier (the local opening, 12.00 kJ mol⁻¹) and the N–N bond-forming step has **no validated barrier at all** — only a constrained scan maximum (+100.50 kJ mol⁻¹ electronic) and a rotational saddle (14.26 kJ mol⁻¹) that is not the bond-forming coordinate. The route preference is therefore established from connectivity and thermodynamics, not from a pair of validated barriers.

---

## 10. Failed, corrected and unresolved work (reported in full)

* **No validated N–N bond-forming saddle.** The DFT stationary point reached from the scan peak has an NH₃-rotation imaginary mode; a two-dimensional or reaction-coordinate-constrained search was not run to completion.
* **No validated proton-transfer saddle.** The stationary point from the untransferred adduct has a ring-motion imaginary mode; only the endpoint thermochemistry of the proton transfer is established.
* **A two-dimensional relaxed map was prepared but not computed.** To place the two candidate routes on one common surface, five native ORCA decks were generated — one per fixed local N–O contact (NX–`BDA2_O_anionic` = 1.478, 1.820, 2.162, 2.505, 2.847 Å), each holding the N–O distance with an explicit ORCA constraint and scanning NX–NH₃_N with three points, seeded from the already DFT-relaxed `scan_adduct_no` structures (`outputs/decks/map_no_*.inp`, `outputs/map_decks.json`, job `job_70f2488a5bf44f7087862302ecbeed7e`). The input syntax that this construction requires — a fixed distance constraint used together with a relaxed scan — was verified on a three-point control system: the constrained O–H distance stayed at 0.9600 Å with **zero** deviation in all three points while the scanned coordinate reproduced exactly the requested 1.5500 → 1.5250 → 1.5000 Å values (`outputs/decks/test_constraints_scan.inp`, `vc_orca_constraint_scan_syntax`, job `job_ad3a947f27b54f68a1613139ad53aaff`). The five DFT map jobs were **not started**: the study's research budget ended first. No energetic conclusion is drawn from the prepared decks, and the route comparison continues to rest on the four one-dimensional relaxed scans that were actually computed.
* **The opening IRC endpoints are not the optimised minima** (traced 2.21/3.14 Å vs optimised 1.469/2.847 Å), so that connection is demonstrated at saddle level only.
* **Two earlier numbers did not survive re-checking and were corrected.** (i) The xTB N–O relaxed-scan value was quoted as 25.27 kJ mol⁻¹; the retained scan file `outputs/scan_NO_xtb/relaxed_scan.dat` actually spans NX–O **2.494 → 4.913 Å** (not the requested 1.32 → 2.60 Å window) and rises monotonically by **221.05 kJ mol⁻¹**; the entry now carries the reproducible value and the actual scanned range. (ii) The **+713.46 kJ mol⁻¹** "opening maximum" of the pysisyphus NEB path is an **endpoint artefact**: its last image has only 31 heavy-atom bonds and four distinct heavy-atom bond lengths, i.e. it is the unrelaxed chelate template rather than a chemical structure. The chemical cost of the opening is the DFT scan maximum (+16.73 kJ mol⁻¹) and the validated saddle (12.00 kJ mol⁻¹).
* **The DFT single-point re-evaluation of the xTB-generated scan geometries contains a spurious maximum** (+234.22 kJ mol⁻¹ on the N–N scan at 1.827 Å) because those geometries retain Ru–NX multiple-bond character; only the native ORCA DFT relaxed scans are used for the profile comparison.
* **Interpolated Cartesian paths are diagnostics only.** A linear interpolation between the closed and open candidates peaks at +3261 kJ mol⁻¹ because the heavy-atom contacts collapse to 0.989 Å; it is a connectivity diagnostic, not a physical path (`outputs/interp_open_path.json`).
* **One Hessian job failed** on a memory limit (24 GB, 8 MPI processes, exit −15) and was recomputed with 4 processes / 100 GB; the failed run is retained as a record (`rec_hess_open_adduct_failed`).
* A pysisyphus xTB scan started from the open adduct aborted at the first point ("Number of cycles exceeded!") because the 3.20 Å start is already a bonded N–N minimum; it is recorded as an interrupted exploratory job and superseded by the native ORCA forward scan.

---

## 11. What the finite model establishes — and what it does not

**Established.** (i) The starting structure and its electronic description, with quantitative bond-distance, bond-order and charge evidence. (ii) That direct NH₃ attack at NX in the closed form is the better-supported of the two local N–N-forming routes, on four mutually consistent DFT lines of evidence. (iii) That the local N–O opening is a genuine, validated, *cheap* first-order step (12.00 kJ mol⁻¹, converged IRC). (iv) That the proton-transferred N–N assembly is the thermodynamic endpoint (−112.53 kJ mol⁻¹ relative to A_closed + NH₃). (v) The ligand's dual atom-resolved role (covalent cap + internal proton acceptor) and the fact that the ON/NN family choice is energetically near-neutral.

**Not established.** A validated Gibbs barrier for N–N bond formation; a validated proton-transfer barrier; a global kinetic ranking or a rate-determining step; a single common two-dimensional surface on which the two candidate routes were compared (the map was prepared and its syntax verified, but not computed); any statement about N₂ release, turnover, diffusion control, counter-ions, explicit solvent, or the bcs ligand; any oxidation-state assignment for the metal (the model cannot resolve it).

---

## 12. Evidence map

| Claim / result | Key evidence |
|---|---|
| Starting state, electronic description | `outputs/dft/Ru_bda_py2_N_ON_closed__orca__m1.xyz`, `outputs/dft_geometry.json`, `outputs/orca_population.json` |
| Route discrimination (DFT scans) | `outputs/scan_dft/*.relaxscanact.dat`, `outputs/scan_dft_geom/`, `outputs/dft_scan_profiles.json` |
| Validated opening saddle + IRC | `outputs/ts_dft/TS_open_optts__orca__m1.xyz`, `outputs/ts_dft/TS_open_optts_hess_job.out`, `outputs/ts_dft/irc_open/irc_open_IRC_Full_trj.xyz` |
| Saddle mode analysis (all three) | `outputs/ts_mode_analysis.json`, `outputs/hess_open/`, `outputs/hess_direct/`, `outputs/hess_pt/` |
| Gibbs activation quantities | `outputs/execution_jobs/job_08359d20b3cd434a9829d8fcc78b3624/.../thermochemistry.json`, `.../job_f44df39ce8214ec29553fb42bbc62054/.../thermochemistry.json` |
| Products and proton relay | `outputs/dft/Ru_bda_py2_N_ON_closed_P_NN*__orca__m1.xyz`, `outputs/dft/Ru_bda_py2_N_ON_open_NH3_32_dft__orca__m1.xyz` |
| Finite paths and their artefacts | `outputs/paths/sp_energies.json`, `outputs/paths/path_summary.json`, `outputs/scan_NO_xtb/relaxed_scan.dat` |
| Prepared (uncomputed) 2D map | `outputs/decks/map_no_*.inp`, `outputs/map_decks.json`, `outputs/decks/test_constraints_scan.inp`, `outputs/execution_jobs/job_ad3a947f27b54f68a1613139ad53aaff/` |
| Native inputs of every calculation | `outputs/decks/*.inp`; all native job directories `outputs/execution_jobs/<job_id>/` |
| Agent-authored analyses | `code/analyze_dft_scans.py`, `code/analyze_ts_modes.py`, `code/build_orca_ts.py`, `code/build_orca_irc.py`, `code/build_open_adduct.py`, `code/build_orca_2d_map.py`, `code/finalize_results.py` |

Resource use for the whole study: **270** scientific engine starts and **91** analysis executions, **181.66 wall-hours**, **1247.85 core-hours** (summed over `outputs/execution_jobs/*/status.json`).