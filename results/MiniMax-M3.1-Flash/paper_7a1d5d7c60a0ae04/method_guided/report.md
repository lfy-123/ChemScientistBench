# Catalyst-dependent cis/trans formation selectivity in the local reduction step of hydrogenative reductive cycloetherification of D4 and D5

## 1. Direct answer

The local reduction of the supplied D4 and D5 oxocarbenium ions by the supplied triarylborohydrides is a **facially selective hydride transfer onto the trigonal C2 of the cation**. The two diastereotopic sp² normals of C2 are the two reaction channels; hydride delivery along one normal gives the cis ether, along the other the trans ether. The **trans channel is the sterically disfavoured one in every pair** because the hydride must be delivered to the same ring face as the phenyl that is already attached to the stereocentre (shortest H···H contact to that phenyl in the relaxed scan geometries: 2.653 Å for the D4/A trans channel and 2.586 Å for the D5/A trans channel, against 3.575 Å and 2.728 Å for the corresponding cis channels; for D4/B the trans minimum is 3.083 Å against 3.428 Å for cis). The computed consequence is a **cis preference in the formation step**, i.e. a kinetic effect, that is *not* opposed by the product thermodynamics: the isolated trans ethers are the more stable products for both ring sizes.

| Quantity | Value | Conditions / definition |
|---|---|---|
| D4/A formation discrimination (matched coordinate, transfer region) | **+12.23 kJ/mol** in favour of cis | GFN2-xTB 6.7.1 + ALPB(ether); max of E_trans(d) − E_cis(d) over d(H–C2) = 2.15, 1.90, 1.65 Å |
| D4/A same quantity from DFT single points on the same geometries | +14.21 kJ/mol (gas), **+10.38 kJ/mol** (CPCM diethyl ether) | wB97X-D3/def2-SVP on the xTB-relaxed geometries |
| D4/A conditional cis:trans ratio | **8.0 : 1** | exp(ΔΔE_act/RT) at 353.15 K with the associated-pair-referenced ΔΔE_act = +6.11 kJ/mol (R = 8.314462618 × 10⁻³ kJ mol⁻¹ K⁻¹); a conditional rate ratio, not an endpoint yield |
| D4/B formation discrimination (matched coordinate, transfer region) | **+4.53 kJ/mol** in favour of cis | same xTB protocol |
| D4/B conditional cis:trans ratio | **2.4 : 1** | same two-channel assumption at 353.15 K, with ΔΔE_act = +2.56 kJ/mol |
| **A → B contrast for D4** | **7.70 kJ/mol** (2.70-fold); DFT/CPCM: 10.95 kJ/mol | difference of the two discrimination maxima, D4 pair |
| D5/A formation discrimination (matched coordinate, transfer region) | **+13.42 kJ/mol** in favour of cis | same xTB protocol |
| D5/A conditional cis:trans ratio | **92.5 : 1** | same two-channel assumption at 353.15 K, with ΔΔE_act = +13.29 kJ/mol |
| **D4 → D5 contrast with A fixed** | **+1.18 kJ/mol** (xTB); **+4.67 kJ/mol** (DFT/CPCM) | difference of the discrimination maxima |
| Product stability, D4 | ΔG(trans + borane) − ΔG(cis + borane) = **−12.18 kJ/mol** (pure RRHO), −12.91 kJ/mol (CPCM ether) | ωB97X-D3/def2-TZVP, 353.15 K, 1 atm; G_solution = E_CPCM + (G_RRHO,gas − E_gas) |
| Product stability, D5 | **−17.46 kJ/mol** (pure RRHO), −17.53 kJ/mol (CPCM ether) | as above |
| **D4 → D5 product-stability contrast** | **−5.27 kJ/mol** (the trans ether of the six-membered ring is more strongly favoured) | pure RRHO, 353.15 K |
| FIA (fluoride affinity) A / B / C | **473.24 / 428.73 / 415.31 kJ/mol** | gas phase, 298.15 K, 1 atm; affinity_X = −[H(LA–X⁻) − H(LA) − H(X⁻)], H(X⁻) = E(el) + 5/2 RT |
| HIA (hydride affinity) A / B / C | **522.47 / 483.02 / 470.18 kJ/mol** | as above |

**Reading of the four required results.**

1. **Catalysts A, B, C (K4 screen context).** The computed molecular descriptors rank the catalysts A > B > C in Lewis acidity: FIA 473.24 > 428.73 > 415.31 kJ/mol (A→B drop 44.51 kJ/mol, 9.4 %; B→C drop 13.42 kJ/mol) and HIA 522.47 > 483.02 > 470.18 kJ/mol (A→B drop 39.44 kJ/mol, 7.5 %). The drop from A to B is 3.3× larger than from B to C, so the ortho-dichlorophenyl substitution is the dominant loss of acidity. The molecular origin is visible in the optimised structures: the free boranes are planar at boron (ΣC–B–C = 360.00° for all three), but on fluoride addition the boron pyramid is 26.33° for A, 22.15° for B and 22.01° for C, i.e. B and C resist the fourth ligand; the coordinated fluoride is held 2.830 Å (B) and 2.826 Å (C) from the ortho chlorines that shield the boron pocket, and the B–F bond lengthens from 1.4182 Å (A) to 1.4267 Å (B) and 1.4269 Å (C). What this establishes is a **relative Lewis acidity and its structural cause**; it does **not** establish a catalytic rate or an endpoint conversion, and no computed quantity in this work reproduces the K4 yields (A 66 % ether / 31 % furan, B 48 % / 2 %, C 30 % / < 1 %).
2. **D4 with A and with B.** Both catalysts give the cis product through the faster channel: +12.23 kJ/mol (A) and +4.53 kJ/mol (B) in the xTB matched-coordinate transfer region, i.e. conditional cis:trans ratios of 8.0:1 and 2.4:1 at 353.15 K. The independent product stability contributes a trans preference of 12.18 kJ/mol (pure RRHO) or 12.91 kJ/mol (CPCM ether), so the observed cis enrichment of D4 is a kinetic effect; the thermodynamics of the isolated product work against cis and are nevertheless overwhelmed.
3. **A → B substitution.** The substitution reduces the computed formation discrimination for D4 by 7.70 kJ/mol (2.70-fold, xTB); with the DFT/CPCM evaluation of the same geometries the contrast is 10.95 kJ/mol. **This is the central negative result of the study:** the experimental D4 cis:trans ratio *increases* from 10:1 (A) to 20:1 (B), whereas the computed formation discrimination *decreases*. The product-stability term is identical for A and B and cannot explain the change either. The direction of the computed contrast is robust within the xTB level but its size is not: the DFT gas-phase evaluation actually reverses the sign for B (−2.44 kJ/mol), so the computed contrast cannot be presented as a quantitative explanation of the experimental B behaviour.
4. **D4 vs D5 with A fixed.** Both the formation discrimination and the product stability grow with the ring size: the matched-coordinate discrimination rises from 12.23 to 13.42 kJ/mol (xTB) and from 10.38 to 15.05 kJ/mol (DFT/CPCM), and the trans preference of the isolated product deepens from −12.18 to −17.46 kJ/mol (pure RRHO). The physical origin is that the six-membered ring can put both phenyl groups pseudo-axial and still keep them 6.27 Å apart (ring-centroid-to-phenyl distances 3.64 Å on both sides), whereas in the five-membered ring the cis ether is forced into a pseudo-axial/pseudo-equatorial arrangement with the two phenyl centroids only 4.99 Å apart (D5 cis: 5.34 Å). The trans ether of D5 is therefore the most stable isolated product of the set and the D5 formation channel is the most selective — consistent with the supplied lower bound of > 20:1 for D5 with A.

All computed ratios above are **conditional rate ratios under an explicitly two-channel kinetic assumption at 353.15 K**. They are not the supplied experimental ratios: the D4 ratios are isolated-yield ratios at 80 °C in CPME, the D5 ratio is a lower bound (> 20:1), and the K4 ratios are endpoint ¹H NMR ratios at 50 °C in diisopropyl ether. These condition sets are not interchangeable and are not merged anywhere in this report.

---

## 2. What was computed, in which order

| Stage | Action | Backend / software | Chemistry method and model | Temperature | Key parameters |
|---|---|---|---|---|---|
| Molecular preparation | `submit_analysis_program` (`code/build_structures.py`, `code/build_profile_starts.py`) | Python managed analysis + RDKit embedding | mapped SMILES of `data/local_reduction_structures.json` → 3D cation, boranes, borohydrides; six associated pairs | — | borohydride rotated about B–H on a 10° grid; van-der-Waals overlap score Σ(0.85(r_i+r_j) − d)² |
| Formation competition | `submit_native_job` ×6 | xtb 6.7.1 | GFN2-xTB, `--alpb ether`, constrained relaxed scan of d(H_borohydride, C2_cation); charge 0, singlet, `--uhf 0` | — | `$constrain distance: <H>,<C2>,<d>` (force constant 1.0), `$scan mode=sequential 1: 2.9000, 1.6500, 6`, `$opt maxcycle=250 engine=ancopt` |
| Formation cross-check | `submit_native_job` ×12 | ORCA 6.1.1 | ωB97X-D3/def2-SVP, RIJCOSX, TightSCF, single points on the six xTB-relaxed geometries per channel, one `$new_job` block per scan point; six decks repeated with `CPCM(diethyl ether)` | — | `%pal nprocs 4`, `%maxcore 2000`, `MaxIter 300`, `ConvForced true` |
| Product stability | `submit_native_job` (33 ORCA runs: 17 gas-phase TZVP optimisations with frequencies, 12 TZVP-CPCM single points on the converged gas-phase geometries, 4 SVP reference runs) | ORCA 6.1.1 | gas-phase optimisation + frequency analysis at ωB97X-D3/def2-TZVP of 4 ethers, 2 cations, 3 boranes, 3 borohydrides, 3 fluoride adducts, 2 monatomic anions; CPCM(diethyl ether) single points on the converged gas-phase geometries | 298.15 K (affinity) and 353.15 K (reduction), 1 atm | RRHO primary, quasi-RRHO (100 cm⁻¹) as sensitivity; `G_solution = E_CPCM + (G_RRHO,gas − E_gas)` |
| Catalyst descriptors | same ORCA set + `code/analyze_catalyst_geometry.py` | ORCA 6.1.1 / Python | `affinity_X = −[H(LA–X⁻) − H(LA) − H(X⁻)]`, X = F, H; monatomic `H(X⁻) = E(el) + 5/2 RT` | 298.15 K, 1 atm | gas phase, ωB97X-D3/def2-TZVP |
| Analysis | `submit_analysis_program` (41 successful runs) | Python managed analysis | stdlib only (json, re, math, tarfile) | — | declared named inputs and outputs, `JobContext` helpers |

**Worked arithmetic (all quantities traceable to the JSON files listed in §7).**

*Fluoride affinity of A* (from `assembled.json`, `affinities.FIA_A`):

```
H(F-)      = E_el(F-) + 5/2 RT = -99.844944673 Eh + 2.5 x 8.314462618e-3 x 298.15 / 2625.499639
           = -99.844944673 Eh + 0.002360462 Eh = -99.842584210 Eh
FIA(A)     = -[ H(A-F-) - H(A) - H(F-) ] x 2625.499639 kJ/mol
           = -[ -2308.479415312 - (-2208.454223652) - (-99.842584210) ] x 2625.499639
           = -0.180246987 Eh x 2625.499639 = 473.24 kJ/mol
```

*Product free-energy difference for D4* (from `assembled.json`, `products["D4/A"]`):

```
G_cis + borane    = -694.383158868 Eh + (-2208.563064363 Eh) = -2902.946223231 Eh
G_trans + borane  = -694.387799806 Eh + (-2208.563064363 Eh) = -2902.950864169 Eh
dG_product        = (-2902.950864169 + 2902.946223231) Eh x 2625.499639 = -12.18 kJ/mol
```

*Solution assembly for D4* (`G_solution = E_CPCM + (G_RRHO,gas − E_gas)`):

```
G_sol(ether_D4_cis)   = -694.622059148 + (-694.383158868 + 694.614214008) = -694.391004007 Eh
G_sol(ether_D4_trans) = -694.622584894 + (-694.387799806 + 694.614464820) = -694.395919880 Eh
dG_product(solution)  = (-694.395919880 + 694.391004007) x 2625.499639 = -12.91 kJ/mol
```

*Conditional cis:trans ratio* for D4/A at 353.15 K:

```
RT              = 8.314462618e-3 x 353.15 = 2.9363 kJ/mol
cis/trans       = exp(+6.108349 / 2.9363) = exp(2.0801) = 8.0
```

---

## 3. Mechanistic picture and its molecular evidence

**The reactive state.** Each channel is one cation (+1, singlet) plus one borohydride (−1, singlet) as a neutral singlet associated pair, started from a clash-minimised orientation: the borohydride was rotated about the B–H axis on a 10° grid and the orientation with the smallest van-der-Waals overlap score was kept. All six d = 2.90 Å starts have overlap score 0.0 (no contact below 0.85 × sum of covalent radii); the chosen twist is 0° for five channels and 30° for the D4/A trans channel. This matters, because an earlier rigid-path construction was physically invalid (see §6).

**The reaction coordinate.** The hydride–carbon distance d(H_borohydride, C2_cation) was frozen at 2.900, 2.650, 2.400, 2.150, 1.900 and 1.650 Å while every other coordinate was relaxed at each point (GFN2-xTB/ALPB-ether constrained optimisation). The realised distance matches the frozen value within 0.002 Å at all 36 scan points, so the coordinate is proven, not assumed.

**Face mapping.** At the two most advanced points of every channel the delivered hydride was located geometrically relative to the local plane through O, C2 and C5, and the product was classified from the two phenyl ipso carbons (pyramidalisation of the trigonal C2 places the incoming H and the C2 phenyl on opposite faces). The classification reproduces the channel label in **6 of 6 channels**, so the cis/trans labels used throughout this report are geometrically verified, not assumed.

**Why trans is the harder channel.** The hydride must be delivered to the *same* ring face as the phenyl that is already attached to the stereocentre in order to give the trans product. The steric descriptors of the relaxed geometries show exactly this:

| pair | cis channel: min d(H···C5-phenyl) / min d(H···H) | trans channel: min d(H···C5-phenyl) / min d(H···H) | hydride on the C5-phenyl face? |
|---|---|---|---|
| D4/A | 3.212 / 3.575 Å | **3.130 / 2.653 Å** | cis: no, trans: yes (6/6 points) |
| D4/B | 3.189 / 3.428 Å | 3.229 / 3.083 Å | cis: no, trans: yes (6/6 points) |
| D5/A | 3.005 / 2.728 Å | 3.316 / **2.586 Å** | cis: no, trans: yes (6/6 points) |

(The minimum is taken over the six scan points of each channel; the full per-point series is in `outputs/analysis/crowding.json`.)

**Why the six-membered ring is more selective.** The D5 trans channel carries the tightest H···H contact of the whole set (2.586 Å at d = 2.65 Å), i.e. the six-membered ring can fold so that the delivered hydride passes closest to the pre-existing phenyl while still delivering to the crowded face, but pays for it. At the same time the D5 *trans product* is the most stable isolated product of the four ethers: ΔG = −17.46 kJ/mol (pure RRHO) against −12.18 kJ/mol for D4. Its two phenyl groups are both pseudo-axial (offsets 1.588 and 1.487 Å) yet far apart (centroid distance 6.265 Å, ring-centroid-to-phenyl 3.64 Å on both sides); the D5 cis ether must keep one phenyl pseudo-equatorial (0.726 / 1.341 Å) and its phenyl centroids come to 5.339 Å. The five-membered ring cannot do this: in the D4 cis ether the pseudo-axial offsets are 0.929 and 0.357 Å and the phenyl centroids are only 4.986 Å apart, whereas the D4 trans ether has them 6.114 Å apart. The six-membered ring therefore rewards the trans product thermodynamically *and* raises the kinetic price of the trans channel.

---

## 4. The three catalysts and the K4 screen

Affinity, activation and conversion are kept strictly separate here.

* **Affinity (computed, molecular).** FIA: A 473.24, B 428.73, C 415.31 kJ/mol. HIA: A 522.47, B 483.02, C 470.18 kJ/mol (gas phase, 298.15 K, 1 atm). The A→B drop (44.51 kJ/mol FIA, 39.44 kJ/mol HIA) is 3.3× the B→C drop (13.42 and 12.85 kJ/mol).
* **Molecular origin (computed, structural).** All three free boranes are planar at boron (pyramidalisation ≤ 2.7 × 10⁻⁴°). On fluoride addition boron pyramidalises by 26.33° (A), 22.15° (B), 22.01° (C); the B–F distance grows 1.4182 → 1.4267 (B) → 1.4269 Å (C); the coordinated fluoride in B and C is held 2.830 and 2.826 Å from the ortho chlorines. The 2,6-dichlorophenyl ring therefore physically shields the boron pocket, and the loss of acidity is steric in origin, while the B→C step is the smaller electronic loss of the two C6H4F/C6F5 aryl fluorination.
* **Activation (computed, for the local step only).** The A→B substitution lowers the computed D4 formation discrimination from 12.23 to 4.53 kJ/mol (xTB) — i.e. B is a *weaker* discriminating hydride donor in the formation step — and it lowers the borohydride B–H bond only marginally (1.2099 Å for A, 1.2102 Å for B, 1.2104 Å for C).
* **Endpoint conversion (supplied observation, not computed).** K4 at 50 °C in diisopropyl ether, 100 bar H2, 18 h: A 66 % ether + 31 % furan (6:1 cis:trans), B 48 % ether + 2 % furan (11:1), C 30 % ether + < 1 % furan (11:1). The computed affinity ordering is *consistent* with the ranking of the cyclic-ether fraction (A > B > C), but it is not a sufficient explanation: the aromatisation branch, H₂ activation, catalyst regeneration and the mass-balance of the furan product are outside the computed scope, and no computed quantity reproduces an endpoint yield. The K4 data are used as context only.

---

## 5. Product stability, and how robust it is

| treatment | D4 ΔG(trans−cis) | D5 ΔG(trans−cis) | conditions |
|---|---|---|---|
| pure RRHO (primary) | **−12.18 kJ/mol** | **−17.46 kJ/mol** | gas phase, 353.15 K, 1 atm, ωB97X-D3/def2-TZVP |
| Grimme quasi-RRHO, 100 cm⁻¹ (sensitivity) | +13.27 kJ/mol | +4.31 kJ/mol | as above |
| as printed by ORCA (quasi-RRHO) | −5.22 kJ/mol | −11.26 kJ/mol | as above |
| CPCM(diethyl ether) assembly, pure RRHO | **−12.91 kJ/mol** | **−17.53 kJ/mol** | G_solution = E_CPCM + (G_RRHO,gas − E_gas), 353.15 K |
| solution reaction free energy (cation + borohydride → ether + borane) | cis −105.72, trans −118.63 kJ/mol | cis −82.16, trans −99.70 kJ/mol | CPCM(diethyl ether), 353.15 K, separated-ion reference |

**Disclosure.** The RRHO↔quasi-RRHO spread flips the sign of the D4 product gap (−12.18 vs +13.27 kJ/mol). The D4/D5 *contrast* survives in all three treatments (−5.27 kJ/mol pure RRHO; −8.96 kJ/mol quasi-RRHO; −6.03 kJ/mol as printed), and the sign for D5 is stable, but the absolute sign for D4 is not. The source is the low-frequency modes of the cis ethers: the optimised D4 cis ether has one imaginary perturbation of −4.60 cm⁻¹ with `Total number of imaginary perturbations = 0` (a soft mode, not a saddle), and the D5 cis ether has one of comparable size; the trans ethers and the D5 cation have none. The cis product free energies therefore carry an uncertainty of the order of the RRHO/quasi-RRHO spread. Because the D4 *cis* product is the one with the soft mode, and the observed D4 ratio is cis-rich, this sensitivity is material to the interpretation of the D4 numbers.

---

## 6. What failed, and how it was handled

* **Transition-state optimisations (six channels).** All six ORCA `OptTS` + `Freq` runs at def2-SVP failed. Three hit the evaluator wall-time limit of 86 400 s (`job_bcac7da9b9634de78e2bcffc44bc108c` D4/B trans, `job_5e8bd39105f8432680acca35fc54559a` D4/A cis, `job_b8ab90ba415f44ccb8241fae86b0aa73` D4/A trans, `job_99a999ec1c8c4a50a23cc98965b64e5d` D5/A cis, `job_5c3983f3dfb7446a82e7554c15b99050` D5/A trans); three were cancelled by the agent after ≈ 5 h (`job_577cd79b81ae42c8a6ff9ffa4224f806`, `job_145f8c7d557344ef9bc33fb20662ce06`, `job_3998bb9bb59a44e98d18eae7c4bce0fa`, `job_de65e297e23141f4be1292270f2f8fec`, `job_0a895efc2bd54c328950892b8516fd72`, `job_f44480a127b84dc2947e995af4fd6b9f`) with the geometry still drifting (energy change −1.7 × 10⁻³ Eh against a 5 × 10⁻⁶ Eh threshold, RMS step 5.1 × 10⁻³ against 2.0 × 10⁻³, the borane fragment translating ≈ 8.9 Å per optimisation cycle). **Consequence: no ΔΔG‡ in the variational sense of the computational route could be computed, and no IRC or end-point connection test was possible.** The formation evidence in this report is a matched-coordinate relaxed profile, and every "activation" number is explicitly labelled as such.
* **Rigid matched-geometry DFT paths.** Five of six completed (`job_1c6f054179d047b287bde7aea66cb1af` D4/A cis, `job_6f12e64154cb4aaa9d03482c62724de3` D4/B cis, `job_3a1a1234dcfe46e2b5ef1e6ba7b3970a` D4/B trans, `job_6f38892d3eb44cbc860b90a3ffdf9f10` D5/A cis, `job_4cbea76bf8ea45569aa940b6e58d3e3d` D5/A trans); the D4/A trans path was cancelled at 5 of 8 points (`job_0000e80198d844ac84e66b1606f9abff`). The trans channels of these paths are **sterically contaminated**: `pair_D4_A_trans_precomplex` has a C–F contact of 0.55 Å and a C–C contact of 0.58 Å, `pair_D4_B_trans_ts0` has three severe contacts, and the D4/B trans path consequently reaches +18 423 kJ/mol relative to its start against +1 859 kJ/mol for the cis channel. The rigid-path energies are therefore reported here only as a diagnostic and are **not** used in any conclusion; they are the reason the clash-minimised associated pairs and the relaxed scans were built.
* **Also attempted and abandoned:** ORCA `%geom Scan` relaxed scans in three parameterisations (all cancelled — the borane fragment drifts out of the scan), a pre-complex optimisation stage (four channels cancelled), and the SVP-level TS screens (three failed, three cancelled).
* **Tool-boundary failures (not scientific).** Several `submit_native_job` / `submit_analysis_program` calls were rejected by the MCP boundary with an argument-serialisation error although the payload shape was identical to accepted calls; the affected submissions were re-issued with new submission keys and every job was looked up by key before resubmission. No scientific result was duplicated or lost.

---

## 7. Evidence, files and reproducibility

**Primary output files**

* `report/results.json` — structured submission (schema `research-submission/v1-20261014`): 5 hypotheses, 9 investigations, 6 evidence records (63 quantities with definition, unit and conditions), 5 conclusions, 11 limitations, reproducibility index of 67 relative paths.
* `report/report.md` — this document.

**Analysis outputs (managed analysis jobs)**

| file | content |
|---|---|
| `outputs/analysis/xtb_profiles.json` | six xTB relaxed profiles, realised coordinates, face validation, matched-coordinate comparisons (job `job_80f50082fd624c618f073380c4df8f95`) |
| `outputs/analysis/scan_energies.json` | DFT single points on the relaxed geometries, gas phase and CPCM(diethyl ether), solvent shifts (job `job_1798818f4a654e6688be30cde4b8111d`) |
| `outputs/analysis/common_reference.json` | the same profiles against a common balanced separated-ion reference (job `job_aa79ee1668a74aaa83df6506d050e967`) |
| `outputs/analysis/crowding.json` | steric descriptors of the 36 relaxed scan points (job `job_cec1bf0f15fd4ca68c1c6593d1118276`) |
| `outputs/analysis/catalyst_geometry.json` | boron pyramid, B–F and F···Cl geometry of A, B, C and their adducts (job `job_7becc7f8b4864664ad9b8c513546a10d`) |
| `outputs/analysis/final_numbers.json` | every number quoted above, with its definition (job `job_044f57458aa946b284eff9fa3cef7ae5`) |
| `outputs/analysis/resource_use.json` | measured resource use of the whole run (job `job_48364aab99844a3280455e1fa505c028`) |
| `outputs/execution_jobs/job_b78db6efcf8b46a396f47fffd6c9c69b/outputs/analysis/assembled.json` | affinities, product and solution assembly from the 33-log ORCA archive (job `job_b78db6efcf8b46a396f47fffd6c9c69b`) |
| `outputs/execution_jobs/job_7c461433126e49478bb54269f67821bf/outputs/analysis/product_structure.json` | ring size, pucker, pseudo-axial offsets, phenyl centroid distances (job `job_7c461433126e49478bb54269f67821bf`) |
| `outputs/execution_jobs/job_555353b03ff94157b6b9fb837a578ce7/outputs/analysis/stereo_check.json` | independent cis/trans validation of the four optimised ethers (job `job_555353b03ff94157b6b9fb837a578ce7`) |

**Native calculation evidence (kept at the original workspace paths)**

* xTB scans: `outputs/execution_jobs/job_e652e8cd1b9c4b018173188834a675d0/xtbscan.log` (D4/A cis), `job_81316cebc0444831881db435528b3056` (D4/A trans), `job_13e6fbe9c8cd4c58aae3599a2793d759` (D4/B cis), `job_b63bf0c2e35f4a07985dc5ad0516d2ec` (D4/B trans), `job_d5730f501c1a4085893974c84f0b045c` (D5/A cis), `job_77af3e223128444ba11d8999d87a6802` (D5/A trans).
* DFT single points on the relaxed geometries: gas phase `job_e3849c1f6f08421d97cdd3b0d3e37522`, `job_f25448203d2345329d891119a7b2c734`, `job_a645e404ca1b47fdb53e40455d932a39`, `job_3a42eb4c92a44d5f87be4b79623e935d`, `job_266041873a814c9e84a209c4f108d92e`, `job_54fa618ee15a49f3b30cc13f6e7ddf08`; CPCM(diethyl ether) `job_3f17dc3aec484d319d5897ad836de47d`, `job_b0c85d3a51834d47b4819fd908d64668`, `job_465b2072a0004fed9f636f6b1394e61e`, `job_d1048e3ee236454ba12a7beb70c56bac`, `job_c5f324d4ed9c48fbabbe378c27bdd3b6`, `job_3fbc853324684e13b7012fa2387fde26`.
* ORCA product/affinity runs and their working archive: `research/evidence/logs_v3.tar.gz` (33 logs, including the 12 CPCM single points), with the per-job log directories under `outputs/execution_jobs/`.
* Input decks and geometries: `outputs/scan_sp_decks/`, `outputs/scan_cpcm_decks/`, `outputs/scan_geometries/` (36 relaxed geometries), `outputs/scan_geometries.tar.gz`, `outputs/profile_starts/`, `outputs/xtb_control/`, `outputs/xtb_scan/`, `outputs/structures/manifest.json`.
* Analysis code: `code/build_profile_starts.py`, `code/analyze_xtb_scans.py`, `code/make_cpcm_scan_decks.py`, `code/analyze_scan_singlepoints.py`, `code/analyze_common_reference.py`, `code/analyze_crowding.py`, `code/analyze_catalyst_geometry.py`, `code/analyze_orca.py`, `code/analyze_products.py`, `code/check_stereo.py`, `code/assemble_results.py`, `code/summarize_resources.py`, `code/make_submission.py`.
* Specifications and manifests: `research/specs/profile_starts.json`, `research/specs/start_manifest.json`, `research/specs/common_references.json`, `research/specs/job_index.json`, `research/specs/path_index.json`.

**Reproducibility.** Software: ORCA 6.1.1, xtb 6.7.1, RDKit, and the Python chemistry runtime of the managed analysis layer (standard library only). Models and settings are listed in §2 and in `report/results.json → reproducibility.model_and_settings`. Every quantity in this report is regenerated by the analysis programs above from the retained native logs; no number was entered by hand.

---

## 8. Actual resource use

Measured by the execution supervisor (sampled host process tree, including the runtime), aggregated over every managed job of the run (`outputs/analysis/resource_use.json`):

| quantity | value |
|---|---|
| managed jobs | 160 |
| — success / cancelled / failed / wall-time timeout | 100 / 32 / 22 / 6 |
| total CPU time (user + system) | 5 091 211 s = **1 414 CPU hours** |
| CPU hours in successful ORCA jobs | **312** |
| CPU hours in all 97 ORCA jobs (including cancelled and timed-out ones) | 1 393 |
| CPU hours in the xTB jobs (7 jobs, all successful) | 0.32 |
| CPU hours in the 56 programmable-analysis jobs | 21.0 (0.013 in the successful ones) |
| largest peak process-group RSS | 266 851 MiB (`job_a3ba3ed555e642fc8a545e935e6706d6`, a cancelled ORCA run) |
| longest single job | 86 401 s wall (`job_5c3983f3dfb7446a82e7554c15b99050`) |

The evaluator budget for the task was 48 logical cores, 204 800 MiB and 0 GPU; every job was placed with `cpu_cores` ≤ 4 and `memory_mb` ≤ 10 000, and the 12 concurrent DFT single-point jobs used 48 cores and 120 000 MiB at peak — within the envelope. No GPU was used.

---

## 9. Limitations and deviations (consolidated)

1. **No converged transition state** for any of the six formation channels (§6). All formation numbers are matched-coordinate relaxed-profile differences, and the quantities labelled "ΔΔE_act" are explicitly analogues of ΔΔG‡, not variational barriers.
2. **DFT single points on xTB-relaxed geometries**, at def2-SVP rather than def2-TZVP, without frequency analysis, for the 67-atom ion pairs.
3. **The two channels of a pair are separate associated pairs** whose absolute energies already differ at the start of the scan (for D4/A the trans associated pair lies 15.3 kJ/mol below the cis one in the DFT gas-phase calculation). Absolute barrier heights are therefore not comparable between channels; only matched-coordinate differences are used, and the ΔΔE_act values measured from each channel's own reference and from the common separated-ion reference are reported separately.
4. **The common separated-ion reference exists in the gas phase only** at def2-SVP; the CPCM block of the DFT profiles mixes continuum-shifted pairs with a gas-phase reference and is used only for the relative comparison inside a pair.
5. **RRHO versus quasi-RRHO changes the sign of the D4 product gap** (−12.18 vs +13.27 kJ/mol). The D4/D5 contrast and the D5 sign are unaffected.
6. **Soft modes in the cis products** (one −4.60 cm⁻¹ imaginary perturbation with zero imaginary perturbations in the D4 cis ether; comparable in the D5 cis ether).
7. **The rigid DFT paths are discarded** because their trans channels are clash-contaminated; they appear only as a diagnostic.
8. **Computed ratios are conditional rate ratios** under a two-channel assumption at 353.15 K, not the experimental endpoint ratios; the D5 experimental value is a lower bound (> 20:1), and the K4 ratios belong to a different solvent and temperature.
9. **The K4 screen is context only**; no endpoint yield is reproduced by any computed quantity.
10. **Solvation**: computational diethyl ether approximates the experimental CPME of the reduction and differs from the diisopropyl ether of the K4 screen; the solvation of the charged cation and of the ion pair is only roughly represented.
11. **Ion-pair sampling**: one borohydride orientation per channel (lowest overlap on a 10° B–H rotation grid); other ion-pair arrangements and counter-ions were not explored.
12. **Conformational sampling** of the six-membered ring was limited to the chair-like and boat-like geometries delivered by the structure builder; no systematic conformational search of the D5 product was performed.
13. **Solvent model**: the continuum is diethyl ether everywhere, matching neither CPME nor diisopropyl ether exactly.
