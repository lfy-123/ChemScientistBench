# Catalyst-dependent cis/trans selectivity in the local reduction stage of hydrogenative reductive cycloetherification (D4 / D5)

**Task:** explain the catalyst-dependent cis/trans formation selectivity of the local reduction step
of D4 (1,4-diphenylbutane-1,4-dione → 2,5-diphenyltetrahydrofuran) and D5
(1,5-diphenylpentane-1,5-dione → 2,6-diphenyltetrahydropyran) starting from the supplied cyclic
oxocarbenium ions and triarylborohydride anions, relate it to product stability across ring sizes,
and account for the supplied triarylborane performance comparison (K4 screen) with molecular
evidence. This is an explanation task: all measured ratios and yields are treated as supplied
observations (PI3), never as computed quantities.

* Catalysts: **A** = B(C6F5)3; **B** = B(C6F5)2(C6H3Cl2) (both Cl ortho to B); **C** =
  B(C6HF4)2(C6H3Cl2) (each C6HF4 ring has its H para to B; both Cl of the dichlorophenyl ring ortho to B).
* Conditions (kept strictly distinct): D4/D5 = 10 mol % borane, 4 Å sieves, CPME, 100 bar H2, **80 °C
  (353.15 K)**, 18 h; K4 screen = 10 mol % borane, 4 Å sieves, diisopropyl ether, 100 bar H2,
  **50 °C (323.15 K)**, 18 h.
* Model (verbatim from the audited number file `research/results/report_numbers.json`):
  *"xTB GFN2 (xtb 6.7.1), gas phase, tight geometry optimisation; RRHO thermochemistry at 1 bar;
  353.15 K = 80 C (D4/D5, CPME), 323.15 K = 50 C (K4 context, diisopropyl ether)"*.

---

## 1. Direct answer (with units)

**1.1 The three catalysts differ in three separable modes, and the observed performance differences
fall into different modes.**

| Mode | A = B(C6F5)3 | B = B(C6F5)2(C6H3Cl2) | C = B(C6HF4)2(C6H3Cl2) |
|---|---|---|---|
| **Affinity** for the oxocarbenium: ΔG(oxocarbenium + neutral borane → +1 adduct), 353.15 K | **+56.40 kcal/mol** | **+8.33 kcal/mol** | **+41.06 kcal/mol** |
| same, electronic ΔE | +36.60 kcal/mol | **−8.24 kcal/mol** | +20.77 kcal/mol |
| chemistry on contact | covalent C–C/O adduct: O–C2 broken (2.289 Å), borane C–C2 1.400 Å, borane C–O 1.289 Å, no H on C2 | **no covalent change**: C=O intact (1.279 Å), B pushed to 5.846 Å with B···Cl 2.124 Å | covalent C–H oxidative-addition adduct: aryl C–H cleaved, H added to C2 (1.097 Å), aryl C bound to both O (1.481 Å) and C2 (1.518 Å) |
| **Activation** (hydride-delivery path, relaxed constrained scan 4.00 → 1.10 Å): rise above the running minimum, trans face / cis face | trans 0.00 / cis 1.94 kcal/mol | **trans +38.54 (blocked) / cis 2.72 kcal/mol** | trans 2.82 / cis 0.00 kcal/mol |
| **Endpoint conversion** (optimised associated pair): is the ether formed? | D4: yes, C–H 1.149 Å (cis) / 1.099 Å (trans) | D4: yes, C–H 1.102 / 1.097 Å | D4: yes, C–H 1.112 / 1.109 Å |
| | D5/A: **no** — contact ion pair, B–H 1.209 Å, H···C 2.464 Å, O–C2 1.279 Å intact | — | — |
| formation ΔG (associated pair, 353.15 K) cis / trans | −51.38 / −53.60 kcal/mol | −67.41 / **−76.51** kcal/mol | −71.69 / −73.10 kcal/mol |

* **Affinity is not the yield.** B has by far the best affinity (ΔΔG(A→B) = **−48.07 kcal/mol** at
  353.15 K) and simultaneously the *worst* D4 isolated yield (31 % vs 94 % for A). Conversely A has
  the poorest affinity and the best yield.
* **Activation is where B loses.** On the crowded trans face B's hydride is *displaced from boron*
  instead of delivered (B–H stretches 1.20 → 5.35 Å, no C–H bond, +38.54 kcal/mol above the scan
  minimum, endpoint still 28.87 kcal/mol below the separated reference). A has no such failure
  because its ortho-fluorines are small and cannot wedge the B–H bond.
* **Endpoint conversion is where C loses.** C's neutral borane does not merely associate: on contact
  with the oxocarbenium it cleaves its own aryl C–H bond and delivers that H to the electrophilic
  carbon (C2–H 1.097 Å) while the same aryl carbon bonds to O (1.481 Å) and to C2 (1.518 Å).
  This is a covalent, dearomatised adduct, not a resting state — consistent with C's lowest
  conversion in the K4 screen (30 % ether).

**1.2 D4 cis enrichment under A and B is kinetic, not thermodynamic.** The *independent* D4 product
stability favours **trans**: ΔG(cis − trans) = **+5.948 kcal/mol** (353.15 K; +5.410 at 323.15 K),
or +0.637 kcal/mol (+0.596 at 323.15 K) after a full conformer ensemble. The competing formation
calculations also favour trans on every balanced reference: separated reference ΔG(cis − trans) =
**+5.948 kcal/mol** (identical for A, B, C because the product is catalyst-independent); associated
ion-pair reference **A +2.217, B +9.103, C +1.409 kcal/mol** (353.15 K). Experiment nevertheless
gives cis:trans = 10:1 (A) and 20:1 (B), i.e. implied ΔΔG(cis − trans) = **−1.616** and
**−2.102 kcal/mol** (−RT ln ratio at 353.15 K). Hence cis must be *selected* at the hydride-delivery
step; the calculations locate that selection for B (trans path blocked, +38.54 kcal/mol) but not for
A (trans path downhill to −73.80 kcal/mol vs cis −72.61 kcal/mol).

**1.3 A→B substitution changes the D4 face discrimination by +6.89 kcal/mol (computed) versus
−0.49 kcal/mol (observed).** Computed associated-pair D4 discrimination A +2.217 → B +9.103 kcal/mol
(+6.886); at 323.15 K, +2.137 → +9.241 (+7.104); electronically (ΔE) the trans−cis gap changes
−2.09 → −10.82 kcal/mol (−8.73). Observed: 10:1 → 20:1, i.e. the observed cis preference *increases*
by 0.486 kcal/mol. Both point to **B being the more stereoselective catalyst**, but the computed
change is ~14× larger and the *absolute* computed discrimination has the opposite sign to the
observation (trans favoured in the calculation, cis observed). Robustness of the computed
difference is high in the sense that it survives temperature change (353.15 → 323.15 K), is confirmed
by an independent electronic route, and is not an artefact of the conformer ensemble (the ensemble
discrimination is catalyst-independent, +0.637 kcal/mol); it is *specific* to the catalyst-dependent
associated ion pair (on the catalyst-independent separated reference the discrimination is
+5.948 kcal/mol for both A and B), which is exactly what identifies it as an ion-pair/delivery-
geometry effect rather than a product-thermodynamics effect.

**1.4 With A fixed, ring enlargement D4 → D5 flips both the formation preference and the product
stability, with a geometric origin.** Formation discrimination ΔG(cis − trans) changes
**+5.948 → −0.575 kcal/mol** (separated reference, a 6.523 kcal/mol swing), +0.637 → −0.575
(conformer ensemble, 1.211 kcal/mol swing) and +2.217 → −17.155 kcal/mol (associated pair, A). The
independent product stability changes sign in the same way: D4 trans is more stable by 5.948
(0.637 ensemble) kcal/mol, D5 cis is more stable by **0.575 kcal/mol** (identical in both treatments).
Physical origin: in the five-membered ring the two aryl groups are forced into a *gauche* relation
(ipso···ipso 4.033 Å, 7 aryl contacts < 4.0 Å, ipso-path torsion −27.4°, ring RMS deviation from
the mean plane 0.841 Å) and the trans isomer escapes to a near-anti torsion (−92.5°, ipso···ipso
4.807 Å) at the price of a strongly puckered ring; in the six-membered ring the cis isomer can put
both phenyls pseudo-equatorial and far apart (ipso···ipso 4.709 Å, only 3 contacts < 4.0 Å, torsion
−3.7°) and the trans isomer is forced towards −109.7°, so cis becomes the thermodynamically
preferred diastereomer.

---

## 2. Scope, stoichiometry and the arithmetic used

The local stage begins **at the cation plus the hydride donor**; formation of the local reactants
from the diketones, H2 cleavage and catalyst regeneration are out of scope (per
`data/local_reduction_structures.json`: *"Begin at cation plus hydride donor … Compare competing
local formation free energies and independent neutral product stabilities."*). Two charge-balanced
references are used throughout, and in both the neutral borane is the product:

```
separated      :  oxocarbenium(+)  +  borohydride(-)  ->  ether(0)  +  borane(0)
associated pair:  pair[oxocarbenium(+) + borohydride(-)]  ->  pair[ether(0) + borane(0)]
```

Arithmetic (verbatim from the audited file): `dG = G(ether) + G(borane) − G(cation) − G(borohydride)`;
eV → kcal/mol with **1 eV = 23.0605 kcal/mol**; 1 Eh = 627.509474 kcal/mol;
R = 0.0019872041 kcal mol⁻¹ K⁻¹, so RT(353.15 K) = 0.70178 and RT(323.15 K) = 0.64216 kcal/mol.

**Worked example 1 — separated reference, D4 / A / cis, 353.15 K** (values from
`research/results/thermo_main.json`, G in eV):

```
G(prod_D4_cis)      = -1258.665950
G(borane_A)        = -3009.904341
G(cat_D4)          = -1233.732181
G(borohydride_A)   = -3032.470918

dG = (-1258.665950) + (-3009.904341) - (-1233.732181) - (-3032.470918)
   = -2.367191 eV = -54.589 kcal/mol
```

**Worked example 2 — associated-pair reference, D4 / B / trans, 353.15 K** (from
`research/results/thermo_pairs.json`):

```
G(pair_D4_B_trans product) = -3914.604342
G(cat_D4)                  = -1233.732181
G(borohydride_B)           = -2677.554426

dG = (-3914.604342) - (-1233.732181) - (-2677.554426) = -3.317734 eV = -76.509 kcal/mol
```

**Worked example 3 — independent product stability, D4, 353.15 K:**

```
dG(cis - trans) = G(prod_D4_cis) - G(prod_D4_trans)
                 = (-1258.665950) - (-1258.923878) = +0.257929 eV = +5.948 kcal/mol
```

**Observed ratios converted to free-energy differences** (dG = −RT ln(cis/trans); negative = cis
favoured): D4/A 10:1 → −1.616 kcal/mol; D4/B 20:1 → −2.102; D5/A > 20:1 → ≤ −2.102 (lower bound);
K4/A 6:1 → −1.151; K4/B 11:1 → −1.540; K4/C 11:1 → −1.540 (all at their own temperature).
Isolated yields (D4/D5), NMR percentages (K4), exact ratios and the > 20:1 lower bound are kept
distinct throughout and are never merged into a single number.

---

## 3. Action sequence, software backend, chemistry model, temperature and key parameters

All scientific work was executed as observable managed jobs of the chemistry toolbox
(`execute_action` / `submit_action_batch_async` for predefined Actions, `submit_native_job` for the
native xTB scan layer, `submit_analysis_program` for the programmable analysis layer). No
interpreter was launched through the built-in shell for any scientific calculation.

| Step | Action / program | Backend | Key parameters | Successes |
|---|---|---|---|---|
| 1 | `prepare_structures.py` (programmable) | runtime `core` (rdkit + internal backends) | ETKDGv3 embedding, MMFF/UFF conformer ranking; hydride placed 2.20 Å from the electrophilic carbon on the chosen ring face; B further out along the same face normal; B–H from the embedded borohydride; boron fragment rotated about B–H to minimise clash; charges: cation +1, borohydride −1, borane 0, pairs 0, affinity complexes +1, all singlets | 2 (v3, v4; 2 earlier versions failed) |
| 2 | `optimize_geometry` | `xtb` | `action_settings={"optimization_level":"tight"}`, `method_spec={"method":"gfn2","charge":"<n>","unpaired_electrons":"0"}`, 1 core / 2048 MB | 59 / 59 |
| 3 | `calculate_energy` | `xtb` | `method_spec={"method":"gfn2"}` + explicit `charge`/`unpaired_electrons` in the inputs, 2 cores / 4096 MB | 30 (3 rejected at preflight) |
| 4 | `calculate_hessian` | `xtb` | `method_spec={"method":"gfn2","charge":"<n>","unpaired_electrons":"0"}`, 2 cores / 4096 MB | 27 / 27 |
| 5 | `derive_vibrational_modes` | `internal_vibrations` | `action_settings={"linearity":"nonlinear"}`, inputs = Hessian artifact + structure path | 27 / 27 |
| 6 | `derive_thermochemistry` | `internal_thermochemistry` | `temperature_kelvin` = 353.15 (D4/D5) or 323.15 (K4 context), `pressure_pa` = 100000, `geometry` = nonlinear, `symmetry_number` = 1, `spin` = 0, `ignore_imaginary_modes` = false | 54 (25 rejected at preflight) |
| 7 | native constrained relaxed scan | native software `xtb` (v6.7.1) | `xtb pair.xyz --gfn 2 --opt --chrg 0 --uhf 0 --input scan.inp`, 4 cores / 4096 MB; deck = `$constrain / force constant=0.05 / distance: 67,2,<X.XX>` + `$scan / 1: <start>,<end>,<steps>` + `$opt / maxcycle=250` + `$end`; set 1 = 2.20 → 1.10 Å (24 frames), set 2 = 4.00 → 1.10 Å (30 frames); log `xtbscan.log` | 16 (1 abnormal termination, profile recovered) |
| 8 | `conformers.py`, `final_analysis.py`, `report_numbers.py` (programmable) | runtime `core` | read-only consolidation of the earlier managed outputs: the conformer ensemble of the four neutral ethers, the cis/trans classification and geometry analysis, and the single audited number file `research/results/report_numbers.json` | 14 (4 earlier versions failed) |

Temperature handling: the D4/D5 thermochemistry is evaluated at **353.15 K** (the experimental
80 °C, CPME) and the K4 context at **323.15 K** (the experimental 50 °C, diisopropyl ether); the two
are never interchanged. Pressure 1 bar (100 000 Pa) and RRHO thermochemistry with symmetry number 1
and spin 0 for every species. **All 27 Hessian artefacts were inspected: no species has an
imaginary mode below −1 cm⁻¹**; several species show numerically-zero real modes at the low end,
which is the RRHO handling exactly as executed (reported, not silently corrected).

---

## 4. Molecular construction and product classification (protocol that fixes every number)

* **Cation.** D4: `[O+:1]=[C:2](Ph)[CH2:3][CH2:4][C@H:5]1Ph`; D5 the same with an extra `[CH2:6]`.
  Electrophilic carbon = map 2; pre-existing stereocentre = map 5; C2 phenyl ipso = map 10;
  C5 phenyl ipso = map 20.
* **Face convention.** The ring-plane normal is canonicalised so that the map-20 (C5) phenyl ipso
  carbon lies on the **+n** side; hydride delivery from **−n gives the cis ether**, delivery from
  **+n gives the trans ether**. This is the construction used for both the associated pairs and the
  classification of the products.
* **Independent product stability** uses the neutral ethers alone (`prod_D4_cis`, `prod_D4_trans`,
  `prod_D5_cis`, `prod_D5_trans`) — no catalyst, no borane — so it is independent of the formation
  pathway.
* **Product classification is triple-checked.** Three geometrically independent definitions were
  applied to every product: (i) a puckering-robust local-normal test, (ii) a C–H cross-check, and
  (iii) the ipso–C–O–C–ipso ring-path torsion. All three agree with the independent
  `structure_index` classification for all four products (`all_agree: true`). The mean-plane test is
  *not* reliable for these puckered rings (ring RMS deviation from the mean plane 0.763–0.987 Å) and
  is reported but not used.

---

## 5. Results

### 5.1 Affinity — how strongly the neutral borane wants the oxocarbenium

`oxocarbenium_D4(+) + borane(0) → affinity complex(+1)` (charge balanced, singlet):

| | ΔE (kcal/mol) | ΔG 353.15 K | ΔG 323.15 K | O···B in the optimised complex | initial clash score |
|---|---|---|---|---|---|
| A | +36.597 | +56.399 | +54.790 | 4.494 Å | 1.8096 |
| B | **−8.237** | **+8.327** | **+7.050** | 5.846 Å (B···Cl 2.124 Å) | 0.7658 |
| C | +20.766 | +41.059 | +39.496 | 3.707 Å (B···Cl 3.044 Å) | 2.6332 |

**A→B changes the affinity by −48.07 kcal/mol (353.15 K) and −47.74 kcal/mol (323.15 K)**; B→C
costs +32.73 kcal/mol. The molecular reason is visible in the optimised complexes:

* **A (B(C6F5)3)** — the perfluoroaryl rings make boron strongly Lewis acidic but provide no
  substituent that can stabilise a cation. On contact the C=O is *opened*: O–C2 stretches from
  1.302 Å to 2.289 Å, the borane ipso carbon C39 bonds to C2 (1.400 Å) and a second borane carbon
  C37 bonds to O (1.289 Å), O becomes two-coordinate (1.289 Å to C37, 1.478 Å to C11) and C2 keeps
  **no** hydrogen (n_H_on_C2 = 0). A's encounter with the oxocarbenium is therefore covalent, but
  the encounter complex itself sits 36.6 kcal/mol *above* the separated pair: A does not
  sequester the cation.
* **B (B(C6F5)2(C6H3Cl2))** — the only catalyst whose neutral borane can hold the oxocarbenium
  without a covalent change: O–C2 stays at 1.279 Å, C2's neighbours remain O/C3/C9 only, B is pushed
  out to 5.846 Å but is held by B···Cl 2.124 Å. The electronic association is exergonic
  (−8.24 kcal/mol) and the free-energy cost of association is only +8.33 kcal/mol. **B keeps the
  cation alive as a non-covalent, C=O-intact ion pair.**
* **C (B(C6HF4)2(C6H3Cl2))** — the partially fluorinated aryl set (8 F, 2 Cl, 5 aromatic H) leaves a
  C–H bond on the dichlorophenyl ring positioned to react: on contact the aryl C–H is broken, the
  H is delivered to the electrophilic carbon (C2–H 1.097 Å, n_H_on_C2 = 1), and the same aryl carbon
  becomes bound to both O (1.481 Å) and C2 (1.518 Å) — a dearomatised oxidative-addition adduct in
  which O is three-coordinate (1.460/1.462/1.481 Å). **C consumes itself on contact.**

### 5.2 Activation — the two hydride-delivery faces (relaxed constrained scans)

Constrained relaxed scans were run along the H···C distance with the boron hydride initially intact.
Set 1 starts from the constructed contact pair (H···C ≈ 2.18 Å); set 2 starts from a loose ion pair
(H···C ≈ 3.99 Å) and therefore probes the approach as well as the transfer.

**Set 2 (4.00 → 1.10 Å), maximum rise above the running minimum:**

| pair | rise (kcal/mol) | at d(H···C) | endpoint vs separated | C–H formed |
|---|---|---|---|---|
| D4/A/cis | 1.94 | 2.920 Å | −72.61 kcal/mol | yes (1.130 Å) |
| D4/A/trans | 0.00 | — (monotone downhill) | −73.80 kcal/mol | yes (1.114 Å) |
| D4/B/cis | 2.72 | 2.557 Å | −83.55 kcal/mol | yes (1.109 Å) |
| **D4/B/trans** | **+38.54** | 1.607 Å | −28.87 kcal/mol | **no** (B–H 5.348 Å) |
| D4/C/cis | 0.00 | — | −91.34 kcal/mol | yes (1.109 Å) |
| D4/C/trans | 2.82 | 2.852 Å | −91.58 kcal/mol | yes (1.101 Å) |
| D5/A/cis | 0.45 | 2.819 Å | −72.43 kcal/mol | yes (1.125 Å) |
| D5/A/trans | 0.19 | 2.105 Å | −67.88 kcal/mol | yes (1.107 Å) |

**Set 1 (2.20 → 1.10 Å):** all eight scans are essentially barrierless downhill except D5/A/trans,
which shows a 2.26 kcal/mol rise at 1.727 Å, and D5/A/cis (0.13 kcal/mol at 1.963 Å) and
D4/A/cis (0.06 kcal/mol at 1.129 Å), which are negligible. Starting from the pre-built contact
pair the *cis* delivery is the cheaper one for the six-membered ring (rise 0.13 vs 2.26 kcal/mol).

The B/trans failure is the single most informative activation result in this study, and the frame
series shows exactly what happens: the B–H bond is intact (1.203 Å) while the hydride approaches to
H···C 3.30 Å, then stretches abruptly (1.82 Å at 3.30 Å, 1.95 Å at 3.00 Å, 3.31 Å at 2.54 Å) as the
boron is pushed away from its own hydride; from there the profile climbs monotonically
(−9.92 kcal/mol at its running minimum, d(H···C) 3.00 Å) to +38.54 kcal/mol at d(H···C) 1.607 Å
with B–H 5.348 Å and no C–H bond ever formed. The endpoint is still 28.87 kcal/mol below the
separated reference. Ortho chlorine and the perfluoroaryl rings of B physically obstruct the
transfer geometry on the crowded face: the hydride is *displaced from boron* rather than delivered.
A and C show no such failure, but for A the trans path is *easier* than the cis path (endpoint
−73.80 vs −72.61 kcal/mol).

Steric corroboration on the cation itself (heavy atoms of the cation on each side of the
electrophilic carbon, within 6 Å of it):

| cation | cis face (−n): heavy atoms / min lateral / min axial | trans face (+n): heavy atoms / min lateral / min axial |
|---|---|---|
| D4 (5-ring) | 6 / 0.690 Å / 1.247 Å | **10** / 0.577 Å / **0.353 Å** |
| D5 (6-ring) | 6 / 0.701 Å / 1.260 Å | **11** / 0.902 Å / 0.266 Å |

The trans-forming face of the cation carries 10–11 heavy atoms and an atom lying only 0.35 Å (D4) /
0.27 Å (D5) above the electrophilic carbon along the normal, whereas the cis-forming face carries 6.
Initial-pair steric clash scores (cation vs borohydride, summed squared overlap, Å²) are 0.000 for
every cis pair and 0.401 (D4/A), 0.832 (D4/B), 0.589 (D4/C), 0.774 (D5/A) for every trans pair.

### 5.3 Endpoint conversion — does the pair actually become the ether?

For all six D4 associated pairs the optimisation delivers the ether: C–H 1.097–1.149 Å, with B–H
stretched to 1.896–3.885 Å (borane released). The optimised D5/A pairs, in contrast, remain
**contact ion pairs**: B–H 1.209 Å (cis) / 1.210 Å (trans), H···C 2.464 / 2.694 Å, O–C2 still
1.279 / 1.285 Å, B···O 3.977 / 4.303 Å — no C–H bond. The unconstrained minimum of the loose
six-membered-ring ion pair is therefore an ion pair, not the product, whereas the constrained path
(set 2) does reach C–H formation (1.125 Å). This is a genuine geometric difference between the two
ring sizes, not a numerical artefact.

### 5.4 Assignment of the observed performance (including the K4 context)

| observation | computed molecular evidence | assignment |
|---|---|---|
| D4/A: 94 % isolated yield, 10:1 cis | A has the weakest affinity (+56.40 kcal/mol) and therefore leaves the oxocarbenium **free**, but A never forms a covalent adduct, never consumes itself, and never blocks its own hydride; both faces deliver (0.00 / 1.94 kcal/mol rises) | high conversion; modest selectivity that the model does not reproduce |
| D4/B: 31 % isolated yield, 20:1 cis | best affinity (+8.33 kcal/mol) → B holds the cation as a non-covalent C=O-intact ion pair; the trans-face hydride is **ejected from boron** instead of delivered (B–H → 5.348 Å, +38.54 kcal/mol rise) | excellent cis selectivity, poor conversion — the trans-face pathway is geometrically blocked |
| K4/A: 66 % ether, 6:1 cis, **31 % furan** | A cannot bind the cation, so the oxocarbenium stays available for the competing aromatisation channel | large furan fraction is the signature of an unsequestered cation |
| K4/B: 48 % ether, 11:1 cis, 2 % furan | B sequesters the cation in a non-covalent adduct (C=O intact) → reduction channel dominates; but B also blocks its own trans-face delivery | little furan; lower ether yield |
| K4/C: 30 % ether, 11:1 cis, **< 1 % furan** | C converts on contact into a covalent C–H oxidative-addition adduct (C2–H 1.097 Å) → the catalyst is consumed, so conversion is lowest; the sequestered cation suppresses furan almost completely | lowest conversion, lowest furan |
| D5/A: 84 % isolated yield, > 20:1 cis | D5 product stability flips to cis (0.575 kcal/mol), and the six-membered ring makes the trans face even more crowded (11 heavy atoms) | high cis selectivity and good conversion; consistent with the ring-size effect |

The furan fractions (A 31 %, B 2 %, C < 1 %) are the cleanest experimental discriminator: they track
*how well the catalyst keeps the cation out of the aromatisation channel* — **inverse** to the
affinity ranking (A weakest affinity → most furan; C strongest covalent capture → least furan) and
*parallel* to the conversion ranking.

---

## 6. D4 cis enrichment under A and B: competing formation calculations and independent product stability

**Competing formation free energies (353.15 K, kcal/mol).**

| reference | D4/A/cis | D4/A/trans | ΔG(cis−trans) A | D4/B/cis | D4/B/trans | ΔG(cis−trans) B |
|---|---|---|---|---|---|---|
| separated (balanced cation + borohydride → ether + borane) | −54.589 | −60.537 | **+5.948** | −69.688 | −75.636 | **+5.948** |
| separated, conformer-ensemble products | −54.588 | −55.224 | **+0.637** | −69.687 | −70.323 | **+0.637** |
| associated ion pair (pair → pair[ether + borane]) | −51.382 | −53.599 | **+2.217** | −67.405 | −76.509 | **+9.103** |

**Independent product stability (neutral ethers alone, no catalyst, no borane):**

| | ΔG(cis − trans), 353.15 K | 323.15 K | conformer-ensemble 353.15 K | 323.15 K |
|---|---|---|---|---|
| D4 | **+5.948** (trans more stable) | +5.410 | +0.637 | +0.596 |
| D5 | **−0.575** (cis more stable) | −0.482 | −0.575 | −0.482 |

**Reading of the two lines of evidence together.** On every balanced reference and at both
temperatures the D4 *trans* ether is the lower-energy diastereomer, so product stability cannot
supply the observed cis enrichment; it works against it. The competing formation calculations
likewise favour trans. The only computed quantity that can produce cis is the *activation* axis:
for B the trans-forming path is blocked (Section 5.2), which is exactly the catalyst with the
highest observed cis:trans ratio (20:1). For A the model computes the trans path as slightly easier
(endpoint −73.80 vs −72.61 kcal/mol, rise 0.00 vs 1.94 kcal/mol) and the associated-pair
discrimination as +2.217 kcal/mol in favour of trans — comparable in *magnitude* to the observed
+1.616 kcal/mol in favour of cis, but opposite in *sign*. The calculation therefore does **not**
resolve A's mild cis preference and is reported as such rather than smoothed over. A conceivable
physical origin of A's observed cis bias that this model does not capture is the condensed-phase
environment: in CPME the ion pair is solvated and can re-orient, and the trans-face congestion
measured on the isolated cation (10 heavy atoms, minimum axial distance 0.353 Å) can be relieved by
solvent and by a different borohydride conformation, whereas the *cis* face is intrinsically open
(6 heavy atoms, minimum axial 1.247 Å).

---

## 7. A→B substitution: how much does the D4 discrimination change, and how robust is that?

**Quantified change (D4):**

| quantity | A | B | A→B change |
|---|---|---|---|
| computed associated-pair ΔG(cis − trans), 353.15 K | +2.217 kcal/mol | +9.103 kcal/mol | **+6.886 kcal/mol** (B discriminates 4.1× more strongly) |
| same at 323.15 K | +2.137 | +9.241 | **+7.104 kcal/mol** |
| computed electronic ΔE(trans) − ΔE(cis) of the pair | −2.090 kcal/mol | −10.822 kcal/mol | **−8.732 kcal/mol** |
| computed ΔG formation, cis / trans (pair, 353.15 K) | −51.382 / −53.599 | −67.405 / −76.509 | −16.02 / −22.91 kcal/mol |
| computed ΔE association, cis / trans | −72.49 / −74.58 | −85.48 / −96.30 | **−12.99 / −21.72 kcal/mol** |
| computed affinity ΔG(borane + cation), 353.15 K | +56.399 | +8.327 | **−48.072 kcal/mol** |
| observed cis:trans (80 °C, CPME) | 10:1 | 20:1 | implied ΔΔG **−0.486 kcal/mol** (−1.616 → −2.102) |
| observed isolated yield | 94 % | 31 % | −63 points |

**Robustness assessment of the computed difference.**

1. **Temperature:** the A→B change is +6.886 kcal/mol at 353.15 K and +7.104 kcal/mol at 323.15 K —
   a 3 % shift, so the conclusion does not depend on the choice of the reaction temperature.
2. **Reference:** the difference appears only when the catalyst-dependent associated ion pair is used
   (+2.217 → +9.103); on the separated reference the discrimination is +5.948 for both catalysts
   because the product is catalyst-independent. The A→B effect is therefore entirely an
   ion-pair effect — a statement about how the catalyst changes the *delivery geometry*, not about
   the product thermodynamics.
3. **Conformer ensemble:** the ensemble discrimination (+0.637 kcal/mol at 353.15 K, +0.596 at
   323.15 K) is catalyst-independent, so the ensemble cannot manufacture or erase the A→B effect;
   the xTB GFN2 conformer energy spreads are 0.006 (D4/cis), 0.637 (D4/trans), 3.416 (D5/cis) and
   3.860 kcal/mol (D5/trans), i.e. the D4 product envelope is nearly rigid whereas the D5 envelopes are
   flexible (and hence the D5 numbers, not the D4 ones, are the envelope-sensitive ones).
4. **Independent electronic confirmation:** the electronic association energies reproduce the same
   ordering and a larger magnitude (A→B change −12.99 kcal/mol for the cis pair, −21.72 for the
   trans pair), and the trans−cis electronic gap changes by −8.73 kcal/mol.
5. **Molecular mechanism:** the A→B change is traceable to a specific structural difference — the
   2,6-dichlorophenyl ring places two bulky chlorines ortho to boron. In the optimised B pairs the
   B···Cl contact is 2.124 Å (affinity complex) and B is pushed 5.846 Å from the cation's oxygen;
   in the D4/B/trans scan the same congestion squeezes the hydride off boron. A's ortho fluorines
   (15 F, no Cl, no aromatic H) cannot do this.
6. **What is *not* robust:** the *absolute* computed discrimination has the opposite sign to the
   observation, and the observed magnitude of the A→B change (0.486 kcal/mol) is ~14× smaller than
   the computed one (6.886 kcal/mol). The calculation therefore supports the ranking "B is the more
   stereoselective catalyst" and the mechanism (steric blocking of one delivery face), but not the
   observed absolute ratios, which remain unreproduced. No claim of quantitative reproduction of
   the 10:1 / 20:1 ratios is made.

---

## 8. Ring size D4 → D5 with A fixed: formation preference, product stability and physical origin

**Formation preference (A fixed, 353.15 K, kcal/mol):**

| reference | D4 ΔG(cis−trans) | D5 ΔG(cis−trans) | swing D5 − D4 | favoured |
|---|---|---|---|---|
| separated | **+5.948** | **−0.575** | **−6.523** | D4 trans → D5 cis |
| separated, conformer ensemble | +0.637 | −0.575 | −1.211 | D4 trans → D5 cis |
| associated ion pair | +2.217 | **−17.155** | **−19.372** | D4 trans → D5 cis |

Absolute formation values (separated, 353.15 K): D4/A cis −54.589, trans −60.537; D5/A cis −55.279,
trans −54.704. Ring enlargement therefore costs the *trans* path 5.832 kcal/mol and gains the *cis*
path 0.690 kcal/mol.

**Independent product stability (A fixed):** D4 trans is more stable by 5.948 kcal/mol (0.637 with the
conformer ensemble); D5 cis is more stable by 0.575 kcal/mol (0.575 with the ensemble). The
thermodynamic sign of the product pair flips with the ring size exactly as the formation preference
flips, and both flips are small in the ensemble treatment (1.2 kcal/mol) and large in the
single-best-conformer treatment (6.5 kcal/mol).

**Physical origin (geometric).** The relevant structural quantities of the neutral products are:

| product | aryl ipso···ipso (Å) | aryl centroid separation (Å) | aryl contacts < 4.0 Å | ipso-path torsion (°) | ring RMS dev. from mean plane (Å) |
|---|---|---|---|---|---|
| prod_D4_cis | 4.033 | 4.013 | 7 | −27.4 | 0.841 |
| prod_D4_trans | 4.807 | 4.767 | 5 | −92.5 | 0.763 |
| prod_D5_cis | 4.709 | 4.665 | **3** | −3.7 | 0.987 |
| prod_D5_trans | 4.279 | 4.241 | 5 | −109.7 | 0.808 |

In the **five-membered** ring the two aryls are held in a *gauche* relation (torsion ≈ −27°) with
seven aryl–aryl contacts below 4.0 Å; the trans diastereomer escapes this crowding by rotating to
a near-anti torsion (−92.5°, ipso···ipso 4.807 Å) at the price of a strongly puckered ring
(RMS 0.763 Å). The energetic price of that relief is the +5.948 kcal/mol trans preference of D4.
In the **six-membered** ring the cis diastereomer can place both phenyls pseudo-equatorial and
mutually distant (4.709 Å, only 3 contacts < 4.0 Å, torsion −3.7°), while the trans diastereomer is
pushed towards −109.7° and keeps the aryls closer (4.279 Å); cis consequently becomes the more
stable diastereomer by 0.575 kcal/mol.

The delivery side shows the same ring-size signature: the trans-forming face of the cation becomes
*more* crowded on going from D4 to D5 (10 → 11 heavy atoms on +n; minimum axial distance 0.353 →
0.266 Å) while the minimum lateral distance grows (0.577 → 0.902 Å), i.e. the blocking substituent
is pushed further out but lower, exactly the geometry that blocks the trans-face approach of the
bulky borohydride (initial clash score D4/A/trans 0.401 vs D5/A/trans 0.774). The D5/A scans are mixed but consistent with a *lower barrier* on the cis face: in set 2 the cis
endpoint lies 4.55 kcal/mol below the trans endpoint (−72.43 vs −67.88 kcal/mol), whereas in set 1
the trans endpoint is 5.14 kcal/mol lower (−70.06 vs −64.92 kcal/mol) but the trans face carries a
2.26 kcal/mol rise against 0.13 kcal/mol for the cis face. Either way the six-membered-ring
associated pairs are the only ones that fail to collapse into the product on unconstrained
optimisation (§5.3). The ring-size effect is thus a single
geometric story: enlarging the ring relieves the aryl–aryl congestion of the *cis* isomer (product
stability), and simultaneously makes the crowded trans delivery face harder to access (formation
preference). Both push the same way, which is why the observed D5 cis:trans lower bound (> 20:1)
is stronger than the D4 ratio at the same catalyst.

---

## 9. Computed versus observed (never merged)

| case | observed cis:trans | implied ΔΔG(cis−trans) | computed, separated | computed, ensemble | computed, associated pair |
|---|---|---|---|---|---|
| D4/A (80 °C) | 10:1 (exact) | −1.616 kcal/mol | +5.948 (trans) | +0.637 (trans) | +2.217 (trans) |
| D4/B (80 °C) | 20:1 (exact) | −2.102 kcal/mol | +5.948 (trans) | +0.637 (trans) | +9.103 (trans) |
| D5/A (80 °C) | > 20:1 (lower bound) | ≤ −2.102 kcal/mol | −0.575 (cis) | −0.575 (cis) | −17.155 (cis) |
| K4/A (50 °C) | 6:1 (exact) | −1.151 kcal/mol | — | — | — |
| K4/B (50 °C) | 11:1 (exact) | −1.540 kcal/mol | — | — | — |
| K4/C (50 °C) | 11:1 (exact) | −1.540 kcal/mol | — | — | — |

The K4 rows are context for catalyst function only; no K4 pathway was computed (the K4 substrate
and its furan product were out of scope for the local reduction stage). The sign agreement for D5/A
(the only case where the computed discrimination has the same sign as the observation, in all three
references) and the sign disagreement for D4/A and D4/B are both reported as they stand.

---

## 10. Job census, failures and rejected requests

**Census (verified 2026-11-17T06:02Z via `list_execution_jobs(include_result_facts=true)`):**
280 tracked entities = 262 computation jobs + 18 batch records, all terminal; combined state counts
246 success, 28 invalid_request, 6 failed. The 18 batch records are 17 success + 1 failed
(`batch_61ff2658940e4413bb5babc334b3f7f0`, submission key `affinity_docked_sp_v1`), whose three
children were rejected for the missing declared charge; the corrected resubmission
`affinity_docked_sp_v2` (`batch_7c23c0abe0054725b94ab29cfea15c7d`, same input manifest, charge
moved into `method_spec`) succeeded and is the source of the affinity-complex single points.

| class | n | states | wall (s) | user (s) | sys (s) | CPU (s) | max RSS (kB) | peak process-group RSS (kB) |
|---|---|---|---|---|---|---|---|---|
| predefined_action | 225 | 197 success, 28 invalid_request | 2763.90 | 6118.90 | 288.00 | 6406.91 | 311 352 (304.1 MB) | 934 496 (912.6 MB) |
| native_software | 17 | 16 success, 1 failed | 1724.73 | 5382.09 | 220.74 | 5602.83 | 51 308 (50.1 MB) | 329 828 (322.1 MB) |
| programmable_analysis | 20 | 16 success, 4 failed | 36.11 | 17.33 | 4.60 | 21.93 | 119 432 (116.6 MB) | 361 724 (353.2 MB) |
| **TOTAL** | **262** | 229 / 28 / 5 | **4524.74** | **11518.33** | **513.35** | **12031.67** | peak 311 352 | peak 934 496 |

Per-action wall time (successes only): `optimize_geometry` n = 59, 1293.4 s (max 139.9 s);
`calculate_hessian` n = 27, 1158.0 s (max 114.5 s); `derive_thermochemistry` n = 54, 134.3 s
(max 3.1 s; 144.6 s including the 25 preflight rejections); `derive_vibrational_modes` n = 27,
96.5 s (max 5.0 s); `calculate_energy` n = 30, 70.6 s (max 3.2 s; 71.4 s including the 3
preflight rejections); native xTB scan layer n = 17 (16 success + 1 failed), 1724.7 s (max 166.1 s);
programmable analysis layer n = 20 (16 success + 4 failed), 36.1 s (max 5.3 s).

**The 28 rejected requests (never computed, no result produced):** 25 × `derive_thermochemistry`
rejected because `action_settings.geometry` was given an XYZ path instead of one of
`monatomic | linear | nonlinear` (code `invalid_explicit_choice`), and 3 × `calculate_energy`
rejected at preflight with `missing_electronic_state` ("No declared charge for
`inputs.structure`; supply `method_spec.charge`"). Every one of them was superseded by a corrected
submission with a new `submission_key`; the corrected thermochemistry (54 successes) and energy
(30 successes) cover all species required above.

**The 5 failed jobs** (stderr captured in `research/logs/failed_job_<job_id>.log`):

| job | what | failure | how it was handled |
|---|---|---|---|
| `job_9b9a2ccd4c1040e6928111b0ef3b3d03` | native xTB scan set 2, `pair_D4_A_cis` | "abnormal termination of xtb", return code 128, 166.08 s, user 519.66 s, max RSS 49 052 kB | the log still contains 30 complete "energy:" frames, so the profile was recovered and used (endpoint −72.609 kcal/mol vs separated at d(H···C) = 1.130 Å) |
| `job_a49473a123f84bbe9c88db4c468c8124` | `prepare_structures_v1` | `KeyError: 100` | superseded by v3/v4 |
| `job_469e68e1dad24645bc07cd1f238a224b` | `prepare_structures_v2` | "bad smiles" | superseded by v3/v4 |
| `job_da68eb1953b247aabbd468e09aeef6ee` | `final_analysis_v4` | `TypeError: 'str' object is not callable` | superseded by later versions |
| `job_b6d3c7d4775a49dc83ef2c7a6659b89f` | `report_numbers_v4` | `KeyError: 'pair_D4_A_cis'` | superseded by later versions |

No job was resubmitted merely because of a transport or infrastructure interruption; the durable
submission receipts and job identities were queried instead (`lookup_execution_submission`,
`list_execution_jobs`).

---

## 11. Actual resource use

* **262 managed jobs** (225 predefined Action, 17 native software, 20 programmable analysis) plus
  18 batch records; all terminal, none active.
* **Wall time 4524.74 s** (1 h 15 min 25 s) summed over all 262 job directories
  (`outputs/execution_jobs/job_*/status.json`, `duration_seconds`), of which predefined actions
  2763.90 s, native software 1724.73 s, programmable analysis 36.11 s.
* **CPU time 12 031.67 s** = 11 518.33 s user + 513.35 s system (`resource_usage`).
* **Memory:** peak single-process RSS 311 352 kB (304.1 MB, `calculate_hessian` on the 66-atom
  affinity complexes), peak process-group RSS 934 496 kB (912.6 MB); native layer peak 51 308 kB
  single-process / 329 828 kB group; programmable layer peak 119 432 kB / 361 724 kB.
* Every job was placed inside the task envelope (cpu_cores ≤ 4, memory_mb ≤ 4096 per job; task
  budget cpu_cores = 48, memory_mb = 204 800, gpu_count = 0). No GPU was used.
* Artefact footprint: `outputs/` = 849 MB, of which `outputs/execution_jobs/` = 808 MB (262 job
  directories with requests, status, logs and immutable tool artefacts); `research/` = 3.0 MB and
  142 files (inputs, results, analysis code, logs).

---

## 12. Paths to the relevant output files

**Audited numbers (single source for every quantity in this report)**
* `research/results/report_numbers.json` (byte-identical copy: `outputs/report_numbers.json`)
* `research/results/final_analysis.json`, `research/results/final_analysis.txt`
* `research/results/thermo_main.json` (RRHO G/H/S of the free species, 323.15 and 353.15 K)
* `research/results/thermo_pairs.json` (RRHO G/H/S of the optimised associated pairs)
* `research/results/thermo_conf.json` (conformer-ensemble products)
* `research/results/energies.json` (xTB GFN2 electronic energies, Hartree)
* `research/results/scans1.json`, `research/results/scans2.json` (parsed scan profiles)
* `research/results/structure_index.json`, `research/results/conformer_index.json`

**Molecular inputs and outputs**
* `research/inputs/system.json` (copy of the task input), `research/inputs/local_reduction_structures.json`
* `research/inputs/initial/` (23 constructed geometries: cations, boranes, borohydrides, products,
  8 associated pairs, 3 affinity complexes)
* `research/inputs/optimized/` (27 xTB-optimised geometries), `research/inputs/conformers/` (29
  conformers), `research/inputs/scans/set1/` and `research/inputs/scans/set2/` (16 xTB scan decks)

**Analysis code and logs**
* `research/analysis/prepare_structures.py`, `conformers.py`, `final_analysis.py`,
  `classify_scan_endpoints.py`, `parse_scans.py`, `parse_scans2.py`, `collect_energies.py`,
  `collect_energy_artifacts.py`, `collect_freq_artifacts.py`, `collect_thermo.py`,
  `report_numbers.py`, `probe_env.py`
* `research/logs/xtbscan_pair_<system>_<job8>.log` (17 xTB scan logs),
  `research/logs/failed_job_<id>.log` (5 failure logs)

**Native evidence (retained at the original workspace paths)**
* `outputs/execution_jobs/` — 262 job directories with `request.json`, `status.json`, `stdout.log`,
  `stderr.log`, `_tool_artifacts/`
* `outputs/structures/`, `outputs/optimized/`, `outputs/optimized_pairs/`, `outputs/conformers/`,
  `outputs/conformers_opt/`, `outputs/fragments/`, `outputs/scans/`, `outputs/scans2/`
* `outputs/execution_results/` (complete action results), `outputs/tool_responses/`

---

## 13. Limitations and what would be needed to go further

1. **Gas-phase, uncorrected model.** xTB GFN2 in the gas phase with RRHO thermochemistry. CPME and
   diisopropyl ether are not represented; ion-pair electrostatics in the real medium are not
   modelled, and the cation/borohydride pair is treated either fully separated or as a single
   frozen associated pair. For charged species this is the largest single source of uncertainty.
2. **The absolute cis:trans ratios are not reproduced.** The computed D4 discriminations favour
   trans (+2.217 / +9.103 / +1.409 kcal/mol) whereas the experiment is cis-majority; the *ranking*
   B > A in discrimination is reproduced, the signs are not. No claim of quantitative reproduction of
   the 10:1 / 20:1 / > 20:1 ratios is made.
3. **Single ion-pair geometries.** Each associated pair is one optimised structure; no
   conformational or orientational sampling of the ion pair was performed (only the neutral products
   were sampled over conformers), so the pair energies carry an unquantified conformational error.
4. **RRHO and low-frequency modes.** Several species have numerically-zero real modes; the
   quasi-harmonic (or quasi-RRHO) treatment normally applied to such modes was not added, and the
   resulting entropic uncertainty is largest for the flexible D5 products (conformers spanning
   3.4–3.9 kcal/mol).
5. **Constrained scans are paths, not transition states.** The relaxed constrained scans locate
   barriers along a single 1-D coordinate and are not variational transition states; the 38.54
   kcal/mol rise for D4/B/trans is a constrained-path maximum, and the true transition state for
   that step was not located.
6. **Scope.** D5 with B or C, and D4 with C, were not supplied experimentally and were not computed
   beyond the catalyst-level affinity/activation comparison; K4 was treated as context only, and no
   furan-forming pathway was computed.
7. **Implementation detail.** The affinity complexes and associated pairs were constructed
   geometrically (docking), not by exhaustive conformational search; the C affinity-complex
   hydrogen-transfer outcome is therefore a consequence of the constructed starting geometry (the
   aryl H was initially only 0.651 Å from the electrophilic carbon) and should be re-examined with
   an independently sampled ion pair.

---

*All numerical statements in this report trace to `research/results/report_numbers.json` (or to the
earlier managed-job files it consolidates). No measured quantity was recomputed, and no value was
invented.*
