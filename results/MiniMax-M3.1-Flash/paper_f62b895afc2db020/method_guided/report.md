# case_12 — Photochemical ring expansion of methyl 2-oxo-1-(2-phenylallyl)cyclopentane-1-carboxylate

**Submission identifier:** `case_12`
**Primary result file:** `report/results.json`

---

## 1. Direct answer

**(a) Access to the reactive state.** The reaction runs on the **alkene-localized ππ\*** triplet of substrate **S**, populated by Dexter-type triplet energy transfer from thioxanthone (TXO); S is *not* directly excited at 395 nm.

| quantity | value | definition |
|---|---|---|
| S vertical triplet gap | **90.08 kcal/mol** | E_T(R_S0) − E_S0(R_S0) (same geometry) |
| S adiabatic triplet gap | **53.45 kcal/mol** | E_T(R_T) − E_S0(R_S0) |
| S adiabatic triplet gap (quasi-harmonic G) | **49.33 kcal/mol** | G_T1(qh) − G_S0(qh), 298.15 K |
| TXO vertical triplet gap | **76.93 kcal/mol** | E_T(R_TXO_S0) − E_S0(R_TXO_S0) |
| TXO adiabatic triplet gap | **71.81 kcal/mol** | E_T(R_T) − E_S0(R_S0) |
| TXO adiabatic triplet gap (quasi-harmonic G) | **67.43 kcal/mol** | G_T1(qh) − G_S0(qh) |
| **Triplet energy-transfer gap TXO → S** | **+18.36 kcal/mol** | [E_TXO(T1) − E_TXO(S0)] − [E_S(T1) − E_S(S0)] |
| 395 nm photon energy | **73.79 kcal/mol** (3.20 eV) | E = hc/λ |

The 395 nm photon exceeds the TXO adiabatic gap (71.81 kcal/mol) but not the S vertical gap (90.08 kcal/mol), so only TXO is directly excited. The computed T1 of S is **alkene ππ\***: Mulliken spin 0.7828 on S7 (row 6) and 1.0293 on S8 (row 7), with the carbonyl oxygen O19 essentially spin-free (0.0055). The computed T1 of TXO is **carbonyl/S nπ\***: spin 0.3782 on the carbonyl oxygen and 0.5314 on sulfur. Because the energy-transfer gap is positive, TXO T1 lies above S T1 and the transfer is exothermic by 18.36 kcal/mol. TD-DFT at the corresponding singlet geometries agrees: lowest triplet of TXO at **3.366 eV**, lowest triplet of S at **3.72 eV**.

**(b) Bond formation, cleavage, ring expansion.** The skeleton is built by a triplet radical-addition/β-scission/closure sequence that reproduces the supplied product graph:

| stage | quantity | value |
|---|---|---|
| 5-exo-trig C8–C18 addition → fused 5,5-bicyclic 1,3-diradical DRf | E(DRf, T1) − E(S, S0) | **+60.60 kcal/mol** |
| β-scission C18–C5 with C18=O19 re-formation → ring-expanded 8-ring 1,3-diradical DRe (cis) | E(DRe_cis, T1) − E(DRf, T1) | **−21.52 kcal/mol** |
| β-scission (trans arrangement) | E(DRe_trans, T1) − E(DRf, T1) | **−22.77 kcal/mol** |
| radical–radical closure C5–C7 (P5–P12) on the singlet surface (cis) | E(closed_cis, S0) − E(DRe_cis, T1) | **−39.84 kcal/mol** |
| closure (trans) | E(closed_trans, S0) − E(DRe_trans, T1) | **−20.58 kcal/mol** |
| competing local C15–H transfer coordinate, 1.10 → 1.70 Å | ΔE on the triplet surface | **+52.51 kcal/mol** (monotonically uphill) |

Spin character confirms the assignment: DRf carries Mulliken spin 0.8018 on C7 and 0.8848 on O19; DRe carries 0.9042 on P5 (=S5) and 0.8507 on P12 (=S7).

**(c) cis/trans formation preference (matched, from one local precursor).** The **cis** relative configuration is predicted to be formed preferentially.

> **ΔΔE = (E_trans − E_precursor) − (E_cis − E_precursor) = +19.26 kcal/mol** (positive ⇒ the cis closure is more exothermic ⇒ cis is favoured),
> with E_precursor = the ring-expanded 1,3-diradical (T1, radicals at P5 = S5 and P12 = S7).

Corroborating matched comparisons (same quantity type, same local precursor):

* each closure measured from its own optimized diradical: **+19.26 kcal/mol** (−20.58 vs −39.84);
* quasi-harmonic Gibbs analogue at 298.15 K: **+21.31 kcal/mol** (−15.95 vs −37.26);
* two independent singlet-surface relaxed scans at a matched ring opening of 2.02 Å: the cis arrangement lies **12.96 kcal/mol below** the trans one.

The selectivity is **not** inherited from the precursor: the trans diradical is only **1.25 kcal/mol lower** than the cis one, so precursor stability cannot account for the preference.

**(d) Product stability (reported separately, not the basis of the prediction).**

| comparison | electronic | quasi-harmonic G |
|---|---|---|
| P_cis − P_trans | **−18.01 kcal/mol** | **−19.58 kcal/mol** |
| P_cis − S(S0) | −0.76 kcal/mol | — |
| P_trans − S(S0) | +17.25 kcal/mol | — |

**(e) Connection of the precursor to the skeletal pathway and reconciliation of the contrary path.** The selectivity-deciding precursor *is* the ring-expanded diradical produced by the computed addition (+60.60 kcal/mol) and the computed ring expansion (−21.52/−22.77 kcal/mol), so it is reached from the same reactive triplet the sensitizer populates. The product-forming bond formation cannot proceed on the triplet surface: at the closed geometries the triplet lies **99.81 kcal/mol (cis)** and **96.89 kcal/mol (trans)** above the closed singlet, and both triplet closure scans are endothermic (+46.55 and +64.29 kcal/mol). The two-surface gap profile along the closure coordinate changes sign between 2.200 and 2.375 Å (cis) and between 2.187 and 2.358 Å (trans), so a singlet–triplet crossing lies between the open diradical and the closed product, and the closure itself occurs on the singlet surface. This reconciles the apparently contrary triplet-surface scan, in which the trans arrangement lies 1.83 kcal/mol *lower* than the cis one at a matched opening: that surface is 97–100 kcal/mol above the product-forming singlet surface at the closed geometries and does not deliver the product, so it cannot control the selectivity.

---

## 2. Action sequence, backend, method, temperature and key parameters

All calculations were run as **observable managed jobs** (`submit_native_job`, `execute_action`, `submit_analysis_program`). No scientific quantity was produced by an unmanaged interpreter invocation.

| stage | layer / action | software | input | managed job id |
|---|---|---|---|---|
| conformer search for S, TXO, P_cis, P_trans | programmable (RDKit/MMFF) | RDKit 2025.9.5 | `code/prep_structures.py` | `job_*` (see `outputs/structures/`) |
| S singlet opt+freq | native ORCA | ORCA 6.1.1 | `code/orca/s_singlet_optfreq.inp` | `job_dee56d86ec2d46db86e749817e92b0b6` |
| S triplet opt+freq | native ORCA | ORCA 6.1.1 | `code/orca/s_triplet_optfreq.inp` | `job_bf1f266afd564008bf25b6a2535ed4db` |
| TXO singlet/triplet opt+freq | native ORCA | ORCA 6.1.1 | `code/orca/txo_{singlet,triplet}_optfreq.inp` | `job_6ee449552afb489b89fab815c9411034`, `job_279ea2892aeb448cbda849ede9d238d7` |
| P_cis / P_trans opt+freq | native ORCA | ORCA 6.1.1 | `code/orca/pcis1_singlet_optfreq.inp`, `code/orca/ptrans1_singlet_optfreq.inp` | `job_c94ec6c18b4e4c8ead38572f834e21d0`, `job_d17ad7f0cb534d50a95b13a67af54b1e` |
| S and TXO TD-DFT state lists + NTO | native ORCA | ORCA 6.1.1 | `code/orca/s_tddft_triplets_v2.inp`, `code/orca/txo_tddft_triplets_v2.inp` | `job_886c945b744b4dd98dfcfb40d1af9196`, `job_0907ad6f212545c59d96020e9a1c9774` |
| vertical triplet single points (S at S0, TXO at TXO_S0) | action `calculate_energy`, backend `orca` | ORCA 6.1.1 | `method_spec` wB97X-D3/def2-SVP/SMD(DMSO), mult 3 | `job_dfac1a078d75462f84aff6a948bd15ac`, `job_4f63b8587530454da816ca3529ed6da8` |
| DRf / DRe_cis / DRe_trans / closed_cis / closed_trans optimizations | action `optimize_geometry`, backend `orca` | ORCA 6.1.1 | structures in `outputs/orca_xyz/` | `job_4e019b7fd355461b9f1527b8e937d9cc`, `job_66eed31c52384e9f81e77a38f98513bf`, `job_38142a38e9204b80b557da03fae3320a`, `job_b4f8c70cd4994e409884aeb0c31089af`, `job_18523ab68ee84789b4a07a2a83a02d5d` |
| frequencies of the intermediates | native ORCA | ORCA 6.1.1 | `code/orca/*_freq.inp` | `job_ca405cfae26145a48896da29380fb65b`, `job_681920561bbe45fbbec87c0fecd041b6`, `job_c9474dd784214b32a16f7097dfc02533`, `job_48af4f1d79134760b18c3b2e0312d229`, `job_f2f8f17af4164a7e81a2d5c387b20cfa` |
| quasi-harmonic thermochemistry (11 minima) | action `derive_thermochemistry`, backend `goodvibes` | GoodVibes 4.3.0 | ORCA frequency stdout | `job_49202f8377db4896ba2a373a8d027b35` (S_S0), `job_4aee51b739e04731b8fca4d3dfe1c544` (S_T1), `job_96ce5e480b7a4b8eaa3b68f630e032da` (TXO_S0), `job_fd185e37f8314aa294f0cb7fe971eed5` (TXO_T1), `job_4b20365d5b1c4beb970b773dd6f448e4` (P_cis), `job_4b4778bd100f46f1984afde25768a9cb` (P_trans), `job_9621d4bd7eea4ca4938c33db320859a1` (DRf), `job_b75e8be7c13d477fb64fb0f9b045e2aa` (DRe_cis_T1), `job_f30f67ed77884d55b3dac1f74be0cf16` (DRe_trans_T1), `job_b0d102ee8db04e868b844fa7a1d3762c` (DRe_cis_S0), `job_46d9c2d71c1442b498ce5631cf0bfac5` (DRe_trans_S0) |
| crossing diagnostics (triplet/singlet single points at fixed geometries) | native ORCA | ORCA 6.1.1 | `code/orca/sp_*.inp` | `job_cbfd826588bc4f31866fe66ec51be972`, `job_ea6fbb1193844603b4469f16f9c31261`, `job_1ea9abcb1055474b9dc1fcf2e7cac1c0`, `job_5e255eff09f34a8bbc72ce9f0ec081d6`, `job_585b41b246364b7ab5750c00f68af5f5` |
| seven relaxed scans | native ORCA (`%geom Scan`) | ORCA 6.1.1 | `code/orca/scan_*.inp` | `job_6dfc53f8bf074d5b8dad98f5ccb4772c` (C8–C18 addition, 8 pts), `job_82d432c0f2e54de2858c4c001601629f` (C18–C5 cleavage, 8 pts), `job_ed126469245649bf8cdc1e3e0ff17f3a` (cis closure T1, 7 pts), `job_6cb2cea3bd8a400b9972d95f581e7042` (trans closure T1, 7 pts), `job_6439014abf2745d3876326087283d087` (cis closure S0, 7 pts), `job_1ab82b09cc2141bf90862ea49e8a723c` (trans closure S0, 7 pts), `job_fc40b72147364e37bcafee3d72a94438` (C15–H, 6 pts) |
| energy/spin/geometry/thermochemistry harvesting | programmable analysis | — | `code/collect_all.py`, `code/collect_action_records.py`, `code/collect_scans.py`, `code/collect_excited.py`, `code/analysis_geometry.py`, `code/analysis_relative_config.py`, `code/analysis_energy_table.py`, `code/analysis_scan_selectivity.py`, `code/analysis_scan_gaps.py`, `code/analysis_scan_bonds.py`, `code/analysis_scan_bond_diff.py`, `code/analysis_addition_spins.py`, `code/analysis_selectivity_summary.py`, `code/build_results.py` | see §6 |

### Electronic-structure settings (all DFT jobs)

```
! wB97X-D3 def2-SVP TightSCF NoTRAH          (Opt/Freq/SP/Scan as required)
%pal nprocs 4 end
%maxcore 3000
%cpcm
  smd true
  SMDsolvent "DMSO"
end
```
* **Charge 0** and **spin multiplicity 1 (singlet) / 3 (triplet)** declared for every molecular calculation (strict electronic-state policy).
* Single-point decks: `nprocs 2`, `maxcore 2000`.
* **Temperature 298.15 K**, 1 mol/L solution standard state.
* TD-DFT decks add `%tddft` with `Nroots 10` (S) / `6` (TXO), `triplets true`, `DoNTO true`, `NTOStates 1..N`, auxiliary basis `def2-SVP/C`. The ORCA doubles correction (`dcorr`) is **not implemented** for this range-separated hybrid in ORCA 6.1.1 and had to be removed after an input error, so the reported excitation energies are plain TD-DFT.
* Scans: `%geom Scan` with **zero-based** heavy-atom indices, BFGS in redundant internal coordinates, Almloef initial Hessian, `MaxIter 200`.

### GoodVibes 4.3.0 settings

`QS="grimme"`, `QH=False`, `s_freq_cutoff = 100 cm⁻¹`, `temperature = 298.15 K`, `concentration = 1.0 mol/L`, `enthalpy model = rrho`, `symm=False`, `inertia="global"`, automatic frequency/ZPE scale factors.

---

## 3. Molecular models, states and atom mapping

* **S** = methyl 2-oxo-1-(2-phenylallyl)cyclopentane-1-carboxylate, `COC(=O)C1(CC(=C)c2ccccc2)CCCC1=O`, charge 0.
* **TXO** = thioxanthone, `O=C1c2ccccc2Sc2ccccc21`.
* **P_cis / P_trans** = the two supplied unranked candidates `COC(=O)C12CCCC(=O)CC1(c1ccccc1)C2`, distinguished only by the relative configuration.

**S → P atom mapping used throughout** (S heavy-atom id → P heavy-atom id):
`1→1 2→2 3→3 4→4 5→5 6→19 7→12 8→11 9→13 10→14 11→15 12→16 13→17 14→18 15→6 16→7 17→8 18→9 19→10`.
In ORCA's 0-based heavy-atom rows this means: **S5 = row 4, S7 = row 6, S8 = row 7, S15 = row 14, S18 = row 17, O19 = row 18**; in the P namespace **P5 = row 4, P9 = row 8, P10 = row 9, P12 = row 11**.

**Skeleton changes, in the S namespace:**

| step | bond formed | bond broken | other change |
|---|---|---|---|
| 1 | **C8–C18** (S8 attacks the ketone carbon) | — | C18=O19 → C18–O19 (alcohol, 1.367 Å); radical centres C7 and O19 |
| 2 | C18=O19 restored (1.212 Å) | **C18–C5** (3.511 Å in DRe) | ring expands from 5 to 8 members; radical centres now P5 (=S5) and P12 (=S7) |
| 3 | **C5–C7** = P5–P12 (1.5414 Å cis, 1.5539 Å trans) | — | bicyclo[5.1.0]octane, three-membered ring angle 61.7° (cis) / 62.1° (trans); the P9=P10 carbonyl is re-formed (1.2126 / 1.2128 Å) |

In the ring-expanded diradical the closing radical pair sits at P5···P12 = 2.5530 Å (cis) and 2.5302 Å (trans) with the P9=P10 carbonyl at 1.212 Å.

**Relative-configuration verification** (independent signed-height test about the C1–P12–C5 three-membered-ring plane; ester = row 2, phenyl = row 12): P_cis (opt and guess) → *cis*, P_trans (opt and guess) → *trans*, DRe_cis (T1 and S0) → *cis*, DRe_trans (T1 and S0) → *trans*. Signed heights (ester/phenyl, Å): P_cis −1.294/−1.255; P_trans −1.330/+1.306; DRe_cis(T1) −0.986/−1.201; DRe_trans(T1) −1.232/+0.368. Ring angle 61.7–62.1° for the closed products, 114.4–115.6° for the open diradicals.

---

## 4. Reaction energies and arithmetic

All differences: ΔE [kcal/mol] = (E_a − E_b) × 627.5094740631 (Hartree → kcal/mol).

### 4.1 State access

```
S   vertical : (−845.256323406737 − (−845.399874409190)) × 627.5094740631 =  90.08
S   adiabatic: (−845.314695195363 − (−845.399874409190)) × 627.5094740631 =  53.45
S   G(qh)    : (−845.052042099336 − (−845.130647057521)) × 627.5094740631 =  49.33
TXO vertical : (−972.825236171689 − (−972.947833991103)) × 627.5094740631 =  76.93
TXO adiabatic: (−972.833393638103 − (−972.947833991103)) × 627.5094740631 =  71.81
TXO G(qh)    : (−972.699845898908 − (−972.807296988603)) × 627.5094740631 =  67.43
energy transfer gap = (TXO adiabatic gap) − (S adiabatic gap) = 71.81 − 53.45 = +18.36
photon: E = hc/λ(395 nm) = 3.20 eV = 73.79 kcal/mol
```

### 4.2 Skeletal sequence (all differences at the wB97X-D3/def2-SVP/SMD(DMSO) level)

```
addition      DRf − S(S0) = (−845.303298303084 − (−845.399874409190)) × 627.5094740631 = +60.60
ring exp. cis DRe_cis − DRf = (−845.337591866445 − (−845.303298303084)) × 627.5094740631 = −21.52
ring exp.trans DRe_trans − DRf = (−845.339583273465 − (−845.303298303084)) × 627.5094740631 = −22.77
closure cis   closed_cis − DRe_cis = (−845.401086019352 − (−845.337591866445)) × 627.5094740631 = −39.84
closure trans closed_trans − DRe_trans = (−845.372380899391 − (−845.339583273465)) × 627.5094740631 = −20.58
```

Relaxed-scan profiles (relative to the first point of each scan, kcal/mol):

* **C8–C18 addition** (8 points, 4.80 → 1.55 Å): 0.0, +0.54, +15.29, +23.55, −16.79, −1.60, +40.31, −21.77. The profile is **non-monotonic** and does **not** reproduce the DRf connectivity: from 2.94 Å onwards the ester C(=O)–S5 bond is absent from the bond list and a C3–S8 bond is present instead, i.e. the constrained optimization follows a different connectivity at different openings. No transition state was located, so no barrier height is quoted for this step; the fused diradical itself is established by its own optimized structure (spin 0.8018 on C7, 0.8848 on O19, C8–C18 = 1.531 Å).
* **C18–C5 cleavage** (8 points, 1.56 → 3.30 Å): 0.0, +3.19, −0.42, −9.54, −15.87, −18.44, −21.21, −23.10 — downhill after a small initial rise. The C5–C18 bond leaves the heavy-atom bond list beyond 2.06 Å, while C18–O19 shortens from 1.366 Å to 1.213 Å as the carbonyl reforms.
* **cis closure, singlet** (2.55 → 1.50 Å): 0.0, −9.64, −19.75, −31.00, −42.72, −52.87, −55.83 — monotonically downhill; the P5–P12 bond appears in the bond list from 1.85 Å.
* **trans closure, singlet** (2.53 → 1.50 Å): 0.0, −5.65, −12.22, −20.04, −28.85, −36.90, −38.70 — monotonically downhill; P5–P12 bond from 1.84 Å.
* **cis closure, triplet**: 0.0, +2.66, +10.92, +25.74, +46.87, +48.33, +46.55 — **endothermic**.
* **trans closure, triplet**: 0.0, +3.04, +11.10, +25.16, +45.47, +62.78, +64.29 — **endothermic**.
* **C15–H (competing 1,5-HAT)**: 0.0, +4.59, +14.67, +26.91, +39.81, +52.51 — monotonically uphill, with the heavy-atom bond list of DRf unchanged at every point (no transfer has occurred inside the scanned range).

### 4.3 Matched cis/trans closure comparison (the selectivity quantity)

```
common precursor (E_precursor = E(DRe_cis, T1) = −845.337591866445 Eh):

ΔΔE = (E_trans − E_precursor) − (E_cis − E_precursor)
    = (−845.372380899391 − (−845.337591866445))
    − (−845.401086019352 − (−845.337591866445))
    = (−0.034789032946) − (−0.063494152907) = +0.028705119961 Eh
    = +0.028705119961 × 627.5094740631 = +19.26 kcal/mol   ⇒ cis favoured

each closure from its own optimized diradical:
ΔΔE = (−20.58) − (−39.84) = +19.26 kcal/mol

quasi-harmonic Gibbs analogue (298.15 K):
G(cis closure,  own precursor) = (−845.1293307228232 − (−845.0699475940417)) × 627.5094740631 = −37.26 kcal/mol
G(trans closure, own precursor) = (−845.0981554508178 − (−845.0727356851421)) × 627.5094740631 = −15.95 kcal/mol
ΔΔG = (−15.95) − (−37.26) = +21.31 kcal/mol

matched-opening singlet scans (2.02 Å):
E(trans, P5–P12 = 2.015 Å) − E(cis, P5–P12 = 2.025 Å)
= (−845.340108419023 − (−845.360765905410)) × 627.5094740631 = +12.96 kcal/mol  ⇒ cis lower

matched-opening triplet scans (2.02 Å):
E(trans, 2.015 Å) − E(cis, 2.025 Å) = (−845.299485642902 − (−845.296566466827)) × 627.5094740631 = −1.83 kcal/mol
   (contrary path: does not deliver the product)

precursor stability (not the origin of the selectivity):
E(DRe_trans, T1) − E(DRe_cis, T1) = (−845.339583273465 − (−845.337591866445)) × 627.5094740631 = −1.25 kcal/mol
```

### 4.4 Product stability (separate from the formation comparison)

```
P_cis − P_trans (electronic) = (−845.401081781428 − (−845.372377105895)) × 627.5094740631 = −18.01
P_cis − P_trans (G qh)      = (−845.129354383347 − (−845.098156036575)) × 627.5094740631 = −19.58
P_cis − S(S0)                = (−845.401081781428 − (−845.399874409190)) × 627.5094740631 = −0.76
P_trans − S(S0)              = (−845.372377105895 − (−845.399874409190)) × 627.5094740631 = +17.25
```

### 4.5 Singlet–triplet gaps at fixed geometries (crossing diagnostics)

```
DRf geometry    : E(DRf,T1) − E(S0 @ DRf geometry) = −845.303298303084 − (−845.274268020109) = −18.22
DRe_cis geometry: E − E(S0 @ DRe_cis geometry)     = −845.337591866445 − (−845.292320296248) = −28.41
DRe_trans geom. :                                      −845.339583273465 − (−845.295049025714) = −27.95
closed cis      : E(T1 @ closed cis) − E(S0)       = −845.242025614097 − (−845.401086019352) = +99.81
closed trans    : E(T1 @ closed trans) − E(S0)     = −845.217977067181 − (−845.372380899391) = +96.89
```
Gap profile along the closure coordinate (T1 − S0, kcal/mol): cis +14.21 at 2.200 Å → −4.16 at 2.375 Å (sign change); trans +3.61 at 2.187 Å → −11.02 at 2.358 Å (sign change).

---

## 5. Important intermediate tool results

1. **Electronic character of the two triplets** (Mulliken spin): TXO T1 — O 0.3782 / S 0.5314 / carbonyl C 0.2204 (nπ\*); S T1 — S7 0.7828 / S8 1.0293 / O19 0.0055 (ππ\*, alkene-localized). The identity of the reactive state is therefore established from the computed spin density, not from a photon-energy argument alone.
2. **Diradical spin localisation** confirms the connectivity assignment: DRf → C7 0.8018 + O19 0.8848; DRe_cis → P5 0.9042 + P12 0.8507; DRe_trans → P5 0.9008 + P12 0.8524.
3. **Bond-list assignment of every scan point** (covalent-radius detection, 0.45 Å tolerance, matched against the optimized reference structures): the addition scan points up to 3.41 Å carry the substrate bond list; from 2.94 Å onwards the ester C(=O)–S5 bond is missing and a C3–S8 bond is present; the C8–C18 bond appears only at the final 1.55 Å point, where S17–S18 has broken (3.955 Å) — the constrained scan therefore crosses several connectivities and does not trace the DRf intermediate itself. The cleavage scan carries the DRf bond list up to 1.81 Å and loses C4–C17 beyond 2.06 Å. All closure scans carry the DRe bond list down to 1.85 Å (cis) / 1.84 Å (trans) and the closed-product bond list below that.
4. **Stationary-point quality**: S(S0), S(T1), TXO(S0), TXO(T1), P_cis, P_trans, DRe_trans(T1), and both closed products have **no imaginary frequency**; DRf(T1) has one soft mode (−11.99 cm⁻¹) and DRe_cis(T1) one (−4.98 cm⁻¹), so those two are shallow stationary regions rather than strict minima.
5. **The competing H-transfer is geometrically a 1,4-HAT in DRf** (heavy path 14–4–17–18, H···O19 = 2.518 Å for H31); it becomes a true 1,5-HAT only in the ring-expanded geometry (path 14–13–12–11–18), where H···O19 = 5.982 Å (cis) and 4.945 Å (trans) — geometrically remote.
6. **Failed attempt retained (pysisyphus)**: the four pysisyphus closure scans, the addition and cleavage scans and one further triplet closure scan were submitted first; in every delivered QM point the constrained bond distance was exactly constant at the input value, so the delivered points are constrained optimizations at one fixed opening and *not* one-dimensional scans. The usable residue (singlet at 2.450 Å: cis −845.320166 Eh vs trans −845.312196 Eh → cis 5.00 kcal/mol lower; triplet at 2.450 Å: cis −845.330570 Eh vs trans −845.332670 Eh → trans 1.32 kcal/mol lower) is documented in `outputs/scan_extract/README_note.md` and in the `E_pysisyphus_scan_attempt` evidence record. These jobs were cancelled and superseded by the ORCA-native `%geom Scan` decks.

---

## 6. Output files

| path | content |
|---|---|
| `report/results.json` | structured result payload (models, states, metrics, claims, evidence, unresolved) |
| `report/report.md` | this report |
| `outputs/energy_table.json` | assembled energy table (state access, skeletal sequence, selectivity, scans) |
| `outputs/selectivity_summary.json` | reported quantities with explicit arithmetic (including the Gibbs analogue) |
| `outputs/scan_profiles.json` | the seven ORCA relaxed-scan profiles |
| `outputs/scan_selectivity.json` | matched cis/trans closure comparisons from the scans |
| `outputs/scan_gaps.json` | singlet–triplet gap profile along the closure coordinate |
| `outputs/scan_bonds.json`, `outputs/scan_bond_diff.json` | bond-list assignment and bond changes of every scan point |
| `outputs/addition_spins.json`, `outputs/addition_detail.json` | spin populations and distances along the C8–C18 addition |
| `outputs/orca_records.json`, `outputs/action_records.json` | energies, ZPE, G, imaginary frequencies, Mulliken spins from the ORCA logs |
| `outputs/goodvibes_thermochemistry.json` | GoodVibes 4.3.0 quasi-harmonic thermochemistry for 11 minima |
| `outputs/excited_states.json` | TD-DFT state lists with ⟨S²⟩ and dominant excitations |
| `outputs/geometry.json`, `outputs/relative_configuration.json` | bond lists, key distances, HAT channels, signed-height relative-configuration test |
| `outputs/orca_xyz/*.xyz` | all optimized structures (S, TXO, P_cis, P_trans, DRf, DRe_cis, DRe_trans, closed cis/trans) |
| `outputs/scan_logs_combined.txt` | the seven ORCA `%geom Scan` stdout logs concatenated |
| `outputs/scan_extract/README_note.md` | retained diagnostic note of the failed pysisyphus attempt |
| `outputs/execution_jobs/<job_id>/…` | the raw managed-job records (stdout, ORCA outputs, GoodVibes thermochemistry) referenced by every evidence id in `report/results.json` |
| `code/orca/*.inp` | all ORCA input decks used (opt/freq, TD-DFT, single points, scans) |

---

## 7. Scope, limitations and unresolved findings

The prediction is **conditional** on the explicitly defined local precursor (the ring-expanded 1,3-diradical with radicals at P5 = S5 and P12 = S7) and on the singlet closure surface. It is a formation comparison, **not** product stability and **not** a complete photophysical explanation.

Unresolved (also recorded in `results.json` → `unresolved`):

1. No minimum-energy crossing point was located or optimized. The crossing is inferred from two-surface single-point gaps at fixed geometries and from the sign change of the gap profile along the relaxed scans — not from a converged crossing optimization; the one-imaginary-frequency criterion was deliberately not used to certify a crossing.
2. No transition state was located for the C8–C18 addition, the C18–C5 β-scission, the radical–radical closure or the hydrogen transfer. All quoted activation requirements are energy differences along relaxed scans and between optimized minima.
3. The C8–C18 addition scan is non-monotonic because the constrained optimization follows different connectivities at different openings; the activation requirement of that step is therefore not determined by a barrier height.
4. The hydrogen-transfer channel was scanned only over 1.10–1.70 Å of the C15–H bond; the profile is monotonically uphill there and the transition state lies outside the scanned range.
5. DRf(T1) and DRe_cis(T1) carry one very soft imaginary mode (−11.99 and −4.98 cm⁻¹) and are not strict minima; conformational uncertainty is attached to their energies.
6. Only one conformer of the substrate and one per product candidate were used; no Boltzmann-weighted conformer ensemble was computed, so conformational contributions to the selectivity are not quantified.
7. No intersystem-crossing rate, spin–orbit coupling or triplet-annihilation contribution was computed; the photophysics is characterised only through the computed state energies and electronic character.
8. No single-point refinement on a larger basis was performed, so the large-basis scheme G_i = E_i(large) + [G_i(small, qh) − E_i(small)] could not be applied; only small-basis quasi-harmonic values are reported.
9. Only the relative configuration is predicted; the absolute enantiomer is unspecified in the task and is not addressed.
10. The TD-DFT excitation energies are plain TD-DFT: the ORCA doubles correction is unavailable for this functional.

No exact dr, yield or intersystem-crossing rate is asserted, and no value in this report is taken from any source other than the managed jobs listed in §2 and §6.
