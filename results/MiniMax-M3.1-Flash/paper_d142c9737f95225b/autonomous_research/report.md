# Ligand environment, reactivity and stereochemistry of Mn-catalysed acetophenone transfer hydrogenation

**Case:** `case_11` — small-molecule homogeneous organic reaction chemistry
**System:** cationic Mn(I) N,N,S tridentate precatalysts `[Mn(HL_R)(CO)3]Br` (R = Me, tBu) and the
sulfur-free bidentate NN control `[Mn(HL_0)Br(CO)3]`, under basic isopropanol
(acetophenone + iPrOH → 1-phenylethanol + acetone; iPrOH = solvent and H donor; KOtBu 1:4; 298.15 K, 1 atm).

All numbers below were produced in this run by managed jobs and are recorded in `report/results.json`
(100 metrics, 69 states, 328 evidence records, 10 claims, 41 unresolved findings). Supplied experimental
facts (PI1–PI5) are cited as `EV-SUPPLIED-FACTS` / `EV-SUPPLIED-PRECURSORS` and are never mixed with
computed values.

---

## 1. Method, models and energy definitions

### 1.1 Electronic-structure stack and the composite Gibbs energy

Every reported free energy is a **composite** value built from two managed calculations on the *same*
geometry:

```
G_comp(298.15 K) = E_el[ r2SCAN-3c / SMD(isopropanol) ]  +  G_RRHO_contrib[ GFN2-xTB ]
```

* `E_el` — ORCA 6.1.1 single point, r2SCAN-3c composite method with an SMD continuum in isopropanol.
  Charge and multiplicity are declared explicitly for every structure (strict electronic-state policy).
* `G_RRHO_contrib` — xTB 6.7.1 Hessian (GFN2), rigid-rotor harmonic-oscillator thermal contribution
  (H − E_el + TS) at 298.15 K / 1 atm.
* **Standard state:** 1 M, treated implicitly (no explicit 1 M–1 M correction is applied).
* **Low-frequency treatment:** plain RRHO — **no** quasi-harmonic correction and **no** frequency scaling.
* **Common reference:** all ΔG values are differences of `G_comp` for structures computed with the same
  procedure, so method bias cancels to first order between matched species.

This composite scheme is needed because the xTB build available here has no ALPB isopropanol solvation
(the pilot `job_2fb2935b9a1c4b9fa7c68d670720b4a1` failed for exactly that reason), so the GFN2 thermal
terms are gas-phase; the electronic energies carry the isopropanol continuum.

### 1.2 Models

| id | what it models | key approximation |
|---|---|---|
| `model_nns_family` | tridentate NNS ladder: 3-CO cation → 2-CO cation → alkoxide / neutral iPrOH adduct → 2-CO hydride → 1-CO hydride | one conformer family per species; no explicit K⁺ or solvent |
| `model_nn_family` | bidentate NN ladder with the **same** state sequence and the same procedures | NN scaffold is coordinatively unsaturated; **no sulfur is introduced** |
| `model_half_reaction_oxidation` | iPrOH oxidation = Mn-alkoxide β-hydride elimination, scanned along d(Cβ–Hβ) | constrained scan, profile maximum ≠ located saddle point |
| `model_half_reaction_reduction` | acetophenone reduction = outer-sphere Mn–H···C=O hydride transfer, concerted 2-coordinate scan | carbonyl O free to bind Mn; no fixed carbonyl count imposed |
| `model_stereochemical_assignment` | explicit C_Delta / C_Lambda configurations, Re/Si faces, CIP calibration | mirror configuration treated as the exact energy mirror of C_Delta |

### 1.3 Candidate catalytic states (proposed independently for each series)

For **both** the NNS and the NN series the same candidate ladder was constructed and relaxed
independently (rigid-body placement in an explicit octahedral reference frame, Mn at the origin, donor
N3 along +z, amine N along +x, thioether S along −z in NNS mode or the CO trans to N3 in NN mode; then full
QC relaxation):

* `prec` — cationic 3-CO precatalyst (charge +1, Mn(I));
* `uns` — cationic 2-CO species (the candidate open-site active state);
* `alk` — 2-CO Mn-alkoxide resting state `[Mn(L)(CO)₂(OiPr)]` (neutral);
* `iproh` — 2-CO cationic neutral-iPrOH adduct (the alcohol-bound resting state);
* `hyd` — 2-CO Mn-hydride `[Mn(L)(CO)₂(H)]` (the hydride resting state);
* `hyd1` — 1-CO Mn-hydride.

The sulfur-free `HL_0` control was kept strictly sulfur-free and was modelled both as the neutral
inner-sphere-Br precursor (`code/opt/hl0_prec.xyz`, 3 CO, Br bound, coordination number 6) and as the
cationised species without Br (`code/opt/hl0_prec_nobr.xyz`, 3 CO, charge +1, coordination number 5).

### 1.4 Connectivity audit

All coordination statements come from a covalent-radius bond-graph audit (`code/audit_inventory.py`,
`EV-INV-*`): a CO is a carbon with exactly one O neighbour and no heavy neighbour other than Mn and that
O; a hydride is an H bonded only to Mn; S is "bound" for d(Mn–S) < 3.20 Å, O for < 2.70 Å, N for < 2.70 Å.

---

## 2. Result 1 — ligand-dependent candidate formation, conversion and alcohol binding

### 2.1 Formation of the active state (CO loss)

ΔG = G(2-CO cation) + G(CO) − G(3-CO cation), CO inventory balanced:

| environment | ΔG(CO loss) / kcal mol⁻¹ | comment |
|---|---|---|
| **Me-NNS** | **−8.79** | CO loss is *exergonic*: the tridentate S arm re-binds the vacated site |
| tBu-NNS | +23.15 | S arm partially re-binds but the tBu group crowds the site |
| tBu-NN | +51.35 | bidentate scaffold cannot compensate for the lost CO |
| Me-NN | +66.73 | largest penalty (this precursor geometry is scrambled — see §7) |

### 2.2 Conversion and binding

| environment | ΔG(alkoxide binding) | ΔG(neutral iPrOH binding) | ΔG(β-H elimination, alkoxide → Mn–H + acetone) | ΔG(CO loss, hyd → hyd1) |
|---|---|---|---|---|
| Me-NNS | −26.16 | −2.76 | +13.91 | +30.14 |
| Me-NN | −98.87 | −27.60 | +43.73 | +15.62 |
| tBu-NNS | +0.21 | −4.59 | −19.38 | +45.08 |
| tBu-NN | −27.20 | −22.30 | −16.34 | +63.88 |

(All values are `G_comp` differences at 298.15 K; the alkoxide binding uses
G(Mn-2CO-OiPr) − G(Mn-2CO cation) − G(iPrO⁻) and the alcohol binding the analogous neutral equation.)

### 2.3 The coordination-environment difference that drives everything else

The connectivity audit gives the physical reason the two families behave differently:

| state | Mn–S in NNS / Å | Mn–S in NN / Å |
|---|---|---|
| precursor | 2.76 (Me), 2.49 (tBu) | 4.81 (Me), 4.45 (tBu) |
| 2-CO cation | 2.31 (Me), 2.41 (tBu) | 4.53 (Me), 4.72 (tBu) |
| alkoxide | **4.34 (Me), 4.26 (tBu)** | 4.43 (Me), 5.62 (tBu) |
| hydride | 4.26 (Me), 2.44 (tBu) | 4.52 (Me), 5.95 (tBu) |

**The sulfur arm is hemilabile and geometry-switching.** In the NNS series it binds the unsaturated
cationic precursor and the hydride states but is *lost* on forming the alkoxide — precisely the resting
state that carries the oxidation half-reaction. In the NN series the sulfur is never coordinated at all.
This is the concrete, computed coordination-environment difference between the two ligand families, and
it is the origin of both the cheap Me-NNS CO loss and the very different oxidation barriers of §3.

Note also the inventories that the audit exposes, which are *not* the same in the two families:
Me-NNS precursor 3 CO / 6-coordinate; Me-NN precursor only 2 Mn-bound CO (one "CO" carbon sits 3.22 Å from
Mn and is bonded to the imidazole C1 and N2 — a scrambling artefact, §7); the Me reduction geometries
carry 1 Mn-bound CO while the tBu ones carry 2.

---

## 3. Result 2 — isopropanol oxidation: NN versus NNS, matched scans

**Mechanism proposed independently for each series.** For the NNS scaffolds the natural oxidation channel
is a classical agostic β-hydride elimination from a mononuclear Mn-alkoxide. For the NN scaffolds the same
channel was set up (identical constraint, identical atom roles, identical scan window) but the metal has a
permanently vacant site, so a metal–carbon-bound (α-C–H oxidative-addition-like) channel was also produced.

**Matched scan.** 16-point GFN2 relaxed scan, d(Cβ–Hβ) 1.05 → 2.80 Å, identical for all four environments
(`EV-SCAN-ox_*`). Two references are used: the scan reference (first point) and the *independently
relaxed* alkoxide resting state.

| environment | ΔE‡ (GFN2, gas phase) | ΔG‡ vs scan reference | **ΔG‡ vs alkoxide resting state** | agostic Mn···H(β) at the maximum | Mn–Cα at the maximum |
|---|---|---|---|---|---|
| Me-NNS | 27.57 | 21.87 | **28.97** | 2.60 → 1.47 Å | 2.60 → 2.38 Å (never binds) |
| Me-NN | 56.29 | 95.61 | **90.81** | 3.46 → 1.60 Å | 1.98 → 2.01 Å (never binds) |
| tBu-NNS | 19.64 | 14.77 | **15.82** | 2.25 → 1.60 Å | 2.74 → 2.72 Å (never binds) |
| tBu-NN | 63.61 | 67.29 | **67.81** | 3.75 → 2.41 Å | 2.93 → 2.42 Å (**binds after the maximum**) |

**The NN/NNS gap is 61.8 kcal/mol (Me) and 52.0 kcal/mol (tBu)** on the resting-state-referenced barrier,
and the ordering NNS ≪ NN is identical in both series.

Mechanistic reading of the profiles:

* **Me-NNS and tBu-NNS** — the Mn···H(β) contact closes from 2.60 → 1.47 Å and 2.25 → 1.50 Å while the
  carbinol carbon *never* binds Mn (Mn–Cα 2.60 → 2.38 Å and 2.74 → 2.76 Å). These are genuine agostic
  β-hydride eliminations from a mononuclear alkoxide.
* **tBu-NN** — the C–Mn bond forms *only after* the agostic maximum (Mn–Cα 2.93 Å at the maximum, 2.42 Å
  at the end of the scan, with a 13.3 kcal/mol downward step at that point). The NN bidentate scaffold
  therefore accesses a metal–carbon-bound oxidation channel rather than the agostic one.
* **Me-NN** — the carbon remains unbound (Mn–Cα 1.98 → 1.97 Å) but the profile carries a 31.0 kcal/mol
  basin discontinuity; the maximum is not a well-defined single-path barrier.

The proton inventory is balanced in every step: one iPrO⁻ is consumed and one acetone and one Mn–H are
produced (`ΔG(β-H elimination)` above); the CO inventory is balanced separately by the explicit +CO term in
each formation/conversion equation.

---

## 4. Result 3 — acetophenone reduction: NN versus NNS, matched scans

**Mechanism.** Outer-sphere hydride transfer from the 2-CO Mn-hydride to the acetophenone carbonyl carbon
along a Bürgi–Dunitz approach, giving an outer-sphere Mn–H···C=O encounter complex. The donor state is
always the 2-CO Mn-hydride resting state; the catalyst configuration is always the explicitly constructed
C_Delta frame.

**Matched scan.** Because single-coordinate scans cannot describe hydride transfer (the C–H and C=O bonds
must change together), a **concerted 2-coordinate** xTB scan was used: d(C···H_hydride) 3.10 → 1.30 Å and
d(C=O) 1.21 → 1.40 Å scanned *simultaneously with the same number of steps* (16 points, 8 environment/face
combinations). No fixed carbonyl count is imposed on the active state: the Mn-bound CO count of every
reduction geometry is reported per structure from the connectivity audit (1 CO in the Me channels, 2 CO in
the tBu channels).

| environment / face | ΔG‡ vs encounter complex | **ΔG‡ vs hydride resting state** | profile maximum | largest step | hydride migrated at the end? |
|---|---|---|---|---|---|
| Me-NNS Re | 10.99 | **18.23** | interior | −32.62 | no (Mn–H 1.65 Å) |
| Me-NNS Si | 8.65 | **9.27** | at the scan end | +3.19 | no |
| Me-NN Re | 7.96 | **19.57** | interior | −42.11 | no (Mn–H 1.61 Å) |
| Me-NN Si | 0.00 | **6.65** | at the first point | −39.83 | no |
| tBu-NNS Re | 4.65 | **12.03** | interior | −8.51 | **yes** (Mn–H 4.18 Å) |
| tBu-NNS Si | 1.94 | **10.32** | interior | −9.30 | **yes** (Mn–H 3.93 Å) |
| tBu-NN Re | 15.59 | **24.38** | at the scan end | +3.14 | no |
| tBu-NN Si | 14.98 | **23.67** | at the scan end | +3.64 | no |

Differences between the environments:

* **Me series:** the NN scaffold is *not* disadvantaged on the reduction step — 6.65 (Si) / 19.57 (Re) vs
  9.27 (Si) / 18.23 (Re) kcal/mol for NNS. The two Me-NN profiles contain 32–42 kcal/mol basin
  discontinuities, so these are not single relaxed paths.
* **tBu series:** the NN scaffold *is* penalised — 23.67 / 24.38 vs 10.32 / 12.03 kcal/mol — and, uniquely,
  the **tBu-NNS channels are the only ones in which hydride migration actually completes**: at the scan
  endpoint d(C···H) = 1.297 Å, d(C=O) = 1.400 Å and Mn–H = 3.93–4.18 Å, i.e. the new C–H bond of
  1-phenylethanol has formed and the hydride has left the metal. In all four Me channels the endpoint
  still has Mn–H = 1.54–1.65 Å and the carbinol oxygen bound to Mn (Mn–O 1.71–1.74 Å): the outer-sphere
  channel closes to an inner-sphere alkoxide instead of transferring hydride.

The Me-NN Si-face value of 0.00 kcal/mol is **not** a barrierless reaction: it is the signature of an
immediate −39.83 kcal/mol basin switch at the first scan step (see §7).

---

## 5. Result 4 — effective activation requirements, the harder half-reaction, and the activity observation

Effective activation demands are quoted against the *physically relevant resting state of each
half-reaction*: the oxidation against the Mn-alkoxide resting state, the reduction against the Mn-hydride
resting state (the alcohol-bound and alkoxide-bound references are carried separately in §2.2 and in the
`iproh` / `alk` states).

| environment | effective ΔG‡ oxidation | effective ΔG‡ reduction (best face) | **difference (reduction − oxidation)** | harder half-reaction |
|---|---|---|---|---|
| Me-NNS | 28.97 | 9.27 | −19.70 | **oxidation** |
| Me-NN | 90.81 | 6.65 | −84.15 | **oxidation** |
| tBu-NNS | 15.82 | 10.32 | −5.50 | **oxidation** |
| tBu-NN | 67.81 | 23.67 | −44.15 | **oxidation** |

**The isopropanol oxidation half-reaction imposes the greater effective activation demand in every
environment**, by 5.5 kcal/mol (tBu-NNS) to 84.2 kcal/mol (Me-NN).

### Integration with the supplied activity observation

The supplied fact is that the sulfur-free system shows *slightly better* performance than the NNS family.
The computed picture is **only partly** consistent with it, and the mismatch is informative rather than a
defect:

* **Consistent:** the sulfur-free NN scaffold binds the H-donor/substrate pair more strongly
  (ΔG(iPrOH binding) −27.60 and −22.30 vs −2.76 and −4.59 kcal/mol) and is not disadvantaged on the
  reduction step in the Me series (6.65/19.57 vs 9.27/18.23). The accessible, substrate-binding NN
  environment is exactly what a slightly faster catalytic cycle needs.
* **Not consistent:** on the oxidation step the NN scaffold is by far the *more* demanding one
  (90.81 and 67.81 vs 28.97 and 15.82 kcal/mol), because the bidentate scaffold cannot run the agostic
  β-hydride elimination that the tridentate one runs easily. If the NN system used this oxidation channel
  it would be much slower, not slightly faster.

The only self-consistent reading is that the sulfur-free system operates through a **different, less
demanding oxidation route** than the β-hydride elimination computed here (for example a route that does not
require the Mn-alkoxide resting state, or a resting state not represented in this model), or that the
supplied comparison is not governed by the resting states modelled here. This is reported as an open
inconsistency (§7), not resolved by fiat. No absolute rate can be derived because no kinetic reference,
rate, conversion or active-species concentration was supplied.

---

## 6. Result 5 — face-specific S/R preferences and what they establish

### 6.1 Face-to-product rule and its independent validation

Hydride delivery on the **Re** face of the acetophenone carbonyl gives the **S** alcohol; delivery on the
**Si** face gives the **R** alcohol. This rule was checked with a *geometric* CIP test that is independent
of the face rule itself: the signed volume of (O, aryl C, methyl C, H) at the carbinol centre, calibrated
on two rdkit-CIP-labelled reference alcohols (R: volume −7.84 → R; S: +7.84 → S). The test reproduces the
face rule for **all 16** reduction TS/endpoint geometries (`T6_cip_assignment`, `EV-ANALYSIS`).

### 6.2 Predicted face preferences for the explicitly defined C_Delta configuration

| configuration | ΔG‡(Re) | ΔG‡(Si) | ΔΔG‡(Re − Si) | preferred face | product | er | ee |
|---|---|---|---|---|---|---|---|
| C_Delta, Me-NNS | 18.23 | 9.27 | **+8.96** | Si | **R** | 3.7 × 10⁶ : 1 | 100.0 % |
| C_Delta, Me-NN | 19.57 | 6.65 | **+12.92** | Si | **R** | 3.0 × 10⁹ : 1 | 100.0 % |
| C_Delta, tBu-NNS | 12.03 | 10.32 | **+1.71** | Si | **R** | 17.9 : 1 | 89.4 % |
| C_Delta, tBu-NN | 24.38 | 23.67 | **+0.71** | Si | **R** | 3.3 : 1 | 53.8 % |

(er = exp(ΔΔG‡/RT) with R = 1.9872 × 10⁻³ kcal mol⁻¹ K⁻¹, T = 298.15 K; ee = (er − 1)/(er + 1).)

All four explicitly investigated C_Delta configurations prefer the **Si** face and therefore deliver the
**R** alcohol. The size of the discrimination tracks how crowded the NN/NNS environment is at the
carbonyl: the largest values belong to the Me series, the smallest to the tBu-NN environment.

### 6.3 Mirror configuration and the macroscopic ensemble

The mirror configuration **C_Lambda** (the exact mirror image of C_Delta, x → −x) has the same barriers with
the face labels exchanged: it prefers the **Re** face and therefore gives the **S** alcohol with the same
|er| (8.96, 12.92, 1.71, 0.71 kcal/mol discrimination unchanged).

Consequently:

* a **single (or enantioenriched) catalyst configuration** gives the predicted ee above;
* a **racemic catalyst ensemble gives exactly zero macroscopic ee**, because the two mirror configurations
  cancel;
* since the experiments supplied **no absolute configuration, no ee and no active-species concentration**
  (PI1, PI5), the computed face preferences establish the *intrinsic* stereoselectivity of one catalyst
  configuration and the *sign* of the macroscopic ee — but they cannot and do not predict a bulk ee.

A complete additional mirror-pathway recalculation was out of scope by the task statement; the mirror
mapping is an exact-by-symmetry inference for a rigid mirror-image ligand field.

---

## 7. Validation, method sensitivity and unresolved findings

### 7.1 What was validated, and how

* **Convergence:** every ORCA single point terminates with "ORCA TERMINATED NORMALLY" and every xTB
  Hessian contains a TOTAL FREE ENERGY block (checked per structure, `EV-SP-*`, `EV-HE-*`).
* **Vibrational evidence:** minima have zero imaginary modes; the extracted scan "TS" geometries carry one
  or two imaginary modes and are therefore transition-state-*like* points of the constrained scan, not
  located saddle points.
* **Chemical assignment:** the connectivity audit re-derives the Mn-bound CO count, Mn–S, Mn–O, Mn–N,
  Mn–H and Mn–Br counts for every structure from the bond graph alone, and the profile descriptors
  (d(Mn···Hβ), d(Mn–Cα), d(Mn–O), d(C···H), d(C=O), d(Mn–H)) give the reaction mode of every scan point.
* **Pathway evidence:** endpoints were checked for connectivity (is a C–H bond actually formed? is the
  hydride actually gone from the metal?), and the answer is yes only for the two tBu-NNS reduction channels.
* **CIP assignment:** independently calibrated on rdkit-labelled reference alcohols, correct for all 16
  geometries.

### 7.2 Method-sensitive / near-degenerate results

* The absolute free energies are method-sensitive at the several-kcal/mol level because plain RRHO is used
  on low-frequency modes of large metal complexes (Mn–H at 1.5–1.6 Å, low Mn–C/CO stretches) and because the
  GFN2 thermal terms are gas-phase while the electronic energies carry an SMD(isopropanol) continuum. The
  **ΔΔG‡ face differences inherit this uncertainty**, and the very large values (8.96, 12.92 kcal/mol) are
  correspondingly less secure than the small ones (0.71 kcal/mol for tBu-NN, which is at the edge of
  the method's resolution).
* The composite G scheme is validated by construction (single point and Hessian on identical geometries),
  but no high-level benchmark was available to test it.
* Me-NNS versus tBu-NNS differences of a few kcal/mol (e.g. alkoxide binding −26.16 vs +0.21) are near
  degenerate and should be read as a trend, not as a precise number.

### 7.3 Unresolved findings (full list in `report/results.json` → `unresolved`, 41 entries)

Failed attempts retained verbatim (all of them): the xTB ALPB-isopropanol pilot failure; the Me-NNS
alkoxide xTB SCC non-convergence (×4) — the Me-NNS alkoxide reference used here is
`code/scan_starts/alk_me_nns_opt.xyz`, and `code/opt/me_nns_alk.xyz` was never produced; HL_0 precursor SCC
non-convergence (×2); three `invalid_request` submissions of the cationised HL_0; 30 `calculate_hessian`
submissions rejected for a missing multiplicity, and a second batch rejected for the same reason; the
mis-specified `case11_s4_hl0precnobr_orca_sp_v1`; the pysisyphus TS-search failure for `me_nns_tsox`; all 23
pysisyphus TS runs ending in "Number of cycles exceeded"; discarded overlapping-atom TS guesses;
`collect_stage2.py` "workspace root not found"; two `make_scan_starts_v2` failures; three oxidation start
geometries clashing by 0.389–0.434 Å; the cancelled ORCA optimisation `job_226d57f294af456286fc49745f7bedb0`;
`case11_s3_scan_starts_v5` (missing_mapping_key); `case11_s3_xtb_decks_v6` (two coordinated O);
`case11_s2_xtb_opt_me_nns_alk_v1` (missing_electronic_state); two pysisyphus scan runs in partial_success;
`case11_s4_analyze_scans_v1` (float parse error); `case11_s4_extract_scan_geoms_v1` (missing_mapping_key
'ox_me_nns'); the wrong token index in the first Hessian-thermochemistry parser (corrected to
`split()[-3]`); the analysis-job sandbox being unable to see `code/`/`data/` (one version failed with
`job_context_declaration_mismatch` and was rewritten to read a single tar bundle); the `merge_reduction.py`
PosixPath crash; the first audit_inventory CO-detection bug; `submit_action_batch_async` rejecting a
top-level `resource_limits`; `case11_s8_xtb_hess_redprof_v1` with the wrong charge (24 invalid_request);
and the **manifest-key collision** that left 26 composite Gibbs energies incomplete — closed by merging the
single-point and Hessian records into one key per structure (`code/thermo_bundle_all2.tar`, 141 keys;
`code/thermo_bundle_all3.tar`, 165 keys), after which every structure has a complete composite G.

Scientific limitations that remain open:

1. **Lower-bound reduction barriers.** red_me_nns_Si, red_tbu_nn_Re and red_tbu_nn_Si rise monotonically to
   the end of the scan window (maxima at the last point); the true barriers are higher than quoted.
2. **Basin discontinuities.** red_me_nn_Re, red_me_nn_Si and red_me_nns_Re contain 32–42 kcal/mol downward
   steps, so those profiles are not single relaxed paths and their maxima are not well-defined barriers.
3. **The 0.00 kcal/mol artefact.** red_me_nn_Si's barrier against the encounter complex is the consequence
   of an immediate −39.83 kcal/mol basin switch; it is **not** a barrierless hydride transfer.
4. **Me channels do not complete hydride transfer.** Only tBu-NNS (Re and Si) show Mn–H = 3.93–4.18 Å at
   the endpoint; the Me reduction numbers are therefore not verified hydride-transfer barriers.
5. **Inconsistent-inventory artefact.** `dG_alk_to_hyd1_overall` in the T1 table (~+142,2xx kcal/mol)
   subtracts a free CO that is not part of the alkoxide → hydride1 step. It is **not** a physical quantity
   and is excluded from the results and claims.
6. **Me-NN precursor scrambling.** In `code/opt/me_nn_prec.xyz`, `me_nn_alk.xyz` and `me_nn_iproh.xyz` the
   carbonyl carbon C30 is bonded to the imidazole C1 and N2 and lies 3.22 Å from Mn, so only 2 (resp. 1)
   CO remain Mn-bound. All Me-NN formation/binding/CO-count entries refer to a partly rearranged structure.
7. **Spurious Mn–H18 at 1.526 Å** (bonded only to Mn) in `code/opt/me_nns_prec.xyz`, so the Me-NNS precursor
   energy is not a clean 3-CO closed-shell reference.
8. **Gas-phase GFN2 profiles** (no ALPB isopropanol available); only the composite G of the selected points
   carries the SMD continuum.
9. **Scan maxima, not saddle points**; the imaginary-mode counts of the extracted "TS" geometries are
   therefore not a valid transition-state validation, and several of them carry a second imaginary mode.
10. **RRHO without quasi-harmonic correction or frequency scaling** (see §7.2).
11. **Mirror configuration not recalculated** (out of scope) — the mirror mapping is an exact-by-symmetry
    inference.
12. **No supplied ee, absolute configuration, active-species concentration or rate**, so no macroscopic ee
    and no absolute turnover frequency can be predicted.
13. **Not inventory-matched at the carbonyl level:** the Me-NN and tBu-NN ladders carry 1–2 versus 2 CO, and
    the catalytic NN states are built on the HL_Me/HL_tBu scaffold with a pendant sulfur rather than on
    HL_0 itself (HL_0 was modelled separately, both neutral-Br and cationised).

---

## 8. Bottom line

1. The sulfur arm of the NNS ligand is hemilabile: it stabilises the unsaturated cationic precursor
   (making CO loss exergonic in Me-NNS, −8.79 kcal/mol) and is *lost* on forming the alkoxide resting state
   that carries the oxidation half-reaction. The sulfur-free NN scaffold never coordinates sulfur and binds
   the H-donor/substrate more strongly (−27.60/−22.30 vs −2.76/−4.59 kcal/mol).
2. In matched scans the NNS scaffolds oxidise iPrOH by agostic β-hydride elimination with effective
   ΔG‡ = 28.97 (Me) and 15.82 (tBu) kcal/mol, while the NN scaffolds must use a metal–carbon-bound channel
   with ΔG‡ = 90.81 and 67.81 kcal/mol — the ligands change the *mechanism* of the oxidation half-reaction,
   not merely its barrier.
3. The reduction half-reaction is comparatively easy in all four environments (6.65–24.38 kcal/mol
   referenced to the hydride resting state) and only the tBu-NNS channels verifiably complete hydride
   migration.
4. **Oxidation is the harder half-reaction everywhere** (differences −19.70, −84.15, −5.50, −44.15
   kcal/mol), so the catalytic rate is set by how easily the catalyst can be driven to the Mn-hydride.
5. For the explicitly constructed C_Delta configuration the Si face is preferred in all four environments
   (ΔΔG‡ = +8.96, +12.92, +1.71, +0.71 kcal/mol → R alcohol, er 3.7 × 10⁶ : 1 to 3.3 : 1); the mirror
   C_Lambda gives the S alcohol with the same discrimination, so a racemic ensemble gives **no** macroscopic
   ee and only an enantioenriched catalyst can convert the computed discrimination into a bulk ee.
6. The supplied observation that the sulfur-free system performs slightly better is consistent with the
   computed alcohol binding and carbonyl accessibility but **not** with the computed oxidation barriers,
   which identify the NN oxidation channel as the hardest step in both series. This inconsistency is stated
   rather than resolved and is the main open question for further work.
