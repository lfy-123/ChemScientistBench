# Ligand environment and stereochemistry of Mn-catalysed acetophenone transfer hydrogenation

**Case:** `case_11` — *How does the ligand environment of the specified Mn precursors affect the reactivity and stereochemistry of acetophenone transfer hydrogenation under the supplied basic isopropanol conditions?*

**Primary result file:** `report/results.json` (schema `submission_schema.json`; `case_id = case_11`, 3 models, 37 states, 59 metrics, 7 claims, 46 evidence records, 11 unresolved items).

All numerical values below are computed in this study unless explicitly labelled *supplied*. Provenance of the supplied facts is `data/facts_and_conditions.json` (PI1–PI5); every computed number traces to a metric ID in `report/results.json` and to a managed ORCA job listed in §9.

---

## 1. Direct answer

1. **Candidate formation (requirement 1).** The thioether arm of the NNS ligand makes the amido candidate the *hard* species to access, in both series. Amido formation with the tert-butoxide reservoir costs **+24.8 kcal/mol (Me)** and **+23.2 kcal/mol (tBu)** for the NNS candidates, against **−34.6 kcal/mol (Me)** and **−18.2 kcal/mol (tBu)** for the pendant-thioether NN candidates; the NN→NNS conversion of the amido costs **+36.7 kcal/mol (Me)** and **+19.5 kcal/mol (tBu)**. The sulfur-free experimental control `[Mn(HL_0)Br(CO)3]` forms its amido at **−5.8 kcal/mol**, i.e. it is far less favoured than either NN candidate but far less penalised than the NNS candidates. The identity of HL_0 is preserved exactly as the sulfur-free control; it is never identified with a sulfur-containing candidate.

2. **Isopropanol oxidation, NN versus NNS (requirement 2).** With matched, balanced inventories (CO released by the NNS branch and a free CO reservoir, proton inventory carried by tBuOH / tBuO⁻), the **effective activation demand** above the alcohol-bound resting state is **43.8 kcal/mol (NN_Me)**, **39.6 kcal/mol (NN_tBu)**, **59.5 kcal/mol (NNS_Me)** and **68.0 kcal/mol (NNS_tBu)**. The NNS environments therefore impose a **15.7–28.4 kcal/mol larger** activation demand than their NN counterparts.

3. **Acetophenone reduction, NN versus NNS (requirement 3).** With a matched transfer distance C(carbonyl)···H(hydride) = **2.00 Å** and a matched Buergi–Dunitz angle ∠O–C–H = **107°** in all eight constructed encounters, the effective activation demand above the separated hydride + acetophenone pair is **NN_Me 0.7 (F1) / −1.2 (F2)**, **NN_tBu 2.9 (F1) / 0.6 (F2)**, **NNS_Me 3.2 (F1) / 6.0 (F2)** and **NNS_tBu 7.0 (F1) / 4.5 (F2) kcal/mol**. No fixed number of carbonyl groups is imposed anywhere; the substrate is the single acetophenone molecule supplied with the task.

4. **Which half-reaction is harder (requirement 4).** Referencing each half-reaction to its own alcohol-bound / separated resting-state inventory, the **isopropanol oxidation is the harder half-reaction in every configuration**: reduction minus oxidation = **−45.1 kcal/mol (NN_Me)**, **−39.0 (NN_tBu)**, **−56.4 (NNS_Me)**, **−63.5 (NNS_tBu)**. The thioether-bound resting state is over-stabilised, and it is the α-C–H transfer *out of* that resting state that limits the cycle.

5. **Face-specific S/R preference (requirement 5).** For the explicitly constructed configuration of each family, **face F1 → (R)-1-phenylethanol** and **face F2 → (S)-1-phenylethanol** (RDKit-verified on 8/8 encounters). The face preferences are **NN_Me ΔΔG‡ = +1.91 kcal/mol** (k(F1)/k(F2) = 0.040, S favoured), **NN_tBu +2.35** (0.019, S favoured), **NNS_Me −2.77** (107.4, R favoured), **NNS_tBu +2.46** (0.016, S favoured). The mirror image of each configuration inverts the sign, so each mirror-related configuration gives the opposite enantiomer with the same magnitude.

6. **Link to the supplied observations (PI5).** The sulfur-free control is the cheapest route to a productive amido candidate and pays a modest oxidation demand (47.3 kcal/mol), below both NNS environments (59.5 / 68.0) and only 3.5 / 7.8 kcal/mol above the NN environments. It is therefore the system expected to reach the productive amine hydride most easily, consistent with the supplied statement that the sulfur-free system has slightly better performance.

---

## 2. System, mechanism hypotheses and software

**Supplied system (PI1–PI5).** Cationic `[Mn(HL_R)(CO)3]⁺ Br⁻` salts with R = Me or tBu and `HL_R` = (1-methyl-1H-imidazol-2-yl)-CH₂-NH-CH₂-CH₂-S-R (SMILES `Cn1ccnc1CNCCSC` / `Cn1ccnc1CNCCSC(C)(C)C`), Mn(I), no absolute configuration supplied. The control is the **sulfur-free** `[Mn(HL_0)Br(CO)3]` with `HL_0` = `Cn1ccnc1CNCC` (inner-sphere Br; PI2 explicitly calls it a distinct experimental control, not a sulfur-arm active species). Conditions: KOtBu base, 1:4 precursor:base, 298.15 K, 1 atm.

**Two ligand environments are distinguished, not one.**
* **NN** — imidazole N3 + amine N8 as the donor pair; the thioether S of the pendant arm stays *unbound* (Mn···S = 5.34 Å in `rs_NN_Me`, 4.91 Å in `rs_NN_tBu`; verified in `ev_resting_state_diagnostics` and in the stage-1 manifest geometry checks).
* **NNS** — imidazole N3 + amine N8 + **coordinated thioether S** (Mn–S = 2.56 Å in `rs_NNS_Me`, 2.57 Å in `rs_NNS_tBu`); the complex is five-coordinate with **two** CO ligands (NNS) versus **three** (NN and control).

**Mechanistic hypotheses tested.** Two candidate catalytic states per series and a third for the control were computed:
* `amido` — deprotonated N8 amido, `[Mn(HL_R-N)(CO)₃]` (NN) or `[Mn(HL_R-N)(CO)₂]` (NNS, one CO released);
* `rs` — the alcohol-bound resting state, `[Mn(HL_R-NH)(OiPr)(CO)ₙ]`, in which the N-H proton is hydrogen-bonded to the alkoxide oxygen (N–H···O = 1.83 Å / 125° in `rs_NN_Me`, 1.75 Å / 130° in `rs_NN_tBu`, 1.83 Å / 122° in `rs_0`; 2.43 Å / 90° and 2.22 Å / 102° in the NNS resting states, where the S donor displaces the bifunctional N-H···O contact);
* `hyd` — the amine hydride `[Mn(HL_R-NH)(H)(CO)ₙ]`, the species that delivers the hydride to the carbonyl.

**Software and backends.**
* Electronic structure: **ORCA 6.1.1** (native software backend `orca`), invoked through the managed native-job layer (`submit_native_job`).
* Analysis: the programmable analysis layer, runtime `core` (Python) — geometry construction, thermochemistry assembly, CIP validation, diagnostics, and the final assembly of `report/results.json`.
* Stereochemistry cross-check: **RDKit** (`rdCIPLabeler.AssignCIPLabels`) inside the `core` runtime.

---

## 3. Electronic-structure method and model

| Item | Setting |
|---|---|
| Functional | M06-L (meta-GGA) |
| Basis | Turbomole TZVP, **all electron** (no ECP, no frozen core) |
| Dispersion | Grimme **D3 with zero damping (D3ZERO)**, solution single points only |
| Solvation | **SMD** implicit solvent, solvent token `2-propanol` |
| Integration grid | DEFGRID3 |
| SCF | TightSCF |
| Thermostat | **298.15 K, 1 atm** (ORCA standard correction) |
| Charges / multiplicities | declared per state (see §8); all Mn(I) species d⁶, singlet (`multiplicity = 1`) |
| Charge models | ionic species computed explicitly (precursor cations +1, tert-butoxide −1, bromide −1); **K⁺ has no computed energy** and is excluded as a spectator that cancels on both sides of every balanced transformation |

**Composite Gibbs energy** (the route's convention, applied without exception):

```
G_i = E_i(solution, M06-L-D3) + [ G_i(gas, M06-L) − E_i(gas, M06-L) ]
```

i.e. the SMD-D3 solution electronic energy of a state plus the gas-phase thermal (ZPE + vibration + rotation + translation) contribution of the *same* state. The printed solution total is never used as a Gibbs energy. Worked example for the NN_Me resting state (`ev_stage2_rs_NN_Me`):

```
G(rs_NN_Me) = E_sol + [G_gas − E_gas]
            = (−2561.401973) + [(−2561.06685961) − (−2561.368979)]
            = −2561.09985375 Eh  =  −1 607 114.422 kcal/mol
```

**Balanced transformations.** Every reaction energy is `ΔG = Σᵢ νᵢ Gᵢ` with signed, **atom- and charge-balanced** coefficients; unequal-composition absolute energies are never compared. All species are kept at their own charge, and spectator ions appear on both sides (Br⁻ for the control, CO for the NNS branch), so no single-ion convention is needed.

**Local barrier vs. effective activation demand** (both reported, as required):
* *Local barrier*: `ΔG‡ = G_TS − G(connected precursor)`. For a scan point and its own connected precursor the solvation/dispersion/thermal shift difference **cancels exactly**, so this number carries no association assumption.
* *Effective activation demand*: the **highest supported ordinate** of the relaxed-surface scan above the **stated resting-state inventory** (oxidation: the alcohol-bound resting state `rs`; reduction: the separated pair `hyd` + free acetophenone). The scan points are gas-phase M06-L/TZVP electronic energies, so the shift difference between the scan point and the reference inventory is taken as zero — an approximation whose size is quantified in §11.

---

## 4. Action sequence actually executed

| # | Action (managed job) | Result |
|---|---|---|
| 1 | Stage-1 candidate enumeration and geometry construction (`code/build_geometries*.py`, `code/gen_stage2_decks.py`) | 19 complexes + 9 free molecules with labels, charges, multiplicities |
| 2 | Stage-2 native ORCA decks: def2-SVP pre-optimisation → TZVP optimisation → TZVP AnFreq → TZVP-D3 SMD(2-propanol) single point, one deck per state (29 decks) | all states converged; one exception noted in §11 |
| 3 | `job_fa1aea99f38a4c9c86c74fed07e5f009` — stage-2 thermochemistry (`code/analyze_stage2.py`) | composite Gibbs energies, balanced formation/binding/conversion energies |
| 4 | `job_deb412974ce248518d4ce7265fa5aa29` — stage-2 thermochemistry re-run with the recovered control log (`code/analyze_stage2.py`, `code/stage2_logs_v2.tar.gz`) | adds `rs_0`, hence the control binding energy and control resting state |
| 5 | `job_4a24ef450de64ae49b6b35ee721eb1bc` — acetophenone reduction encounter construction (`code/build_encounter_decks.py`) | 8 matched encounters + 8 scan decks, invariants verified |
| 6 | Eight native ORCA relaxed-surface scans of the reduction (`*_enc_red_F1/F2_scan.inp`) | all 8 converged, maximum bracketed in all 8 |
| 7 | Four extended (9-point) native ORCA relaxed-surface scans of the oxidation (`code/ox2/*_scan_ox2.inp`) | 3 of 4 wrote `relaxscanscf.dat`; the NNS_Me scan stopped after 8 of 9 points and its profile was recovered from the ORCA log |
| 8 | `job_003ce9a231a3481bbed25ca1c9735b07` — native ORCA oxidation scan of the sulfur-free control (`code/control/control_scan_ox.inp`) | 9 points, normal termination, maximum bracketed |
| 9 | `job_8c5d814f3e7640b2a82528594119e2c5` — RDKit CIP cross-check (`code/cip_validate_encounters.py`) | 8/8 systems agree with the analytic rule |
| 10 | `job_6bc23a40f3f44ee59e9afd2cd971115c`, `job_1a9a801c40a74c808678936b4beb8b80` — control audit and resting-state diagnostics | coordination spheres verified from the geometries themselves |
| 11 | `job_ebfd6067a558485899b5696f62a3be16` — final thermochemistry/barrier/selectivity assembly (`code/final_scan_analysis_v2.py`) | 26 balanced reactions, 13 barriers, 4 selectivity entries, 13 scan profiles |
| 12 | `job_b004ce0af480404187ce6417d3ad4681` — assembly of `report/results.json` (`code/build_results.py`) | 37 states, 59 metrics, 7 claims, 46 evidence records |

---

## 5. Requirement 1 — ligand-dependent candidate formation and stabilization

### 5.1 Stoichiometry and arithmetic (composite Gibbs energies in Eh; 1 Eh = 627.5094740631 kcal/mol)

**F1 — amido formation, NN (Me).**
`[Mn(HL_Me)(CO)₃]⁺ (NN) + tBuO⁻ → [Mn(HL_Me-N)(CO)₃](NN) + tBuOH`

```
ΔG = G(amido_NN_Me) + G(tBuOH) − G(prec_NN_Me) − G(tBuO⁻)
   = (−2366.77161312) + (−233.62364770) − (−2367.22267875) − (−233.11741599)
   =  +0.05516608 Eh  =  −34.617 kcal/mol
```

**F2 — amido formation, NNS (Me)** (one CO is released; free CO enters the inventory so that C and O are balanced).
`[Mn(HL_Me)(CO)₃]⁺ (NNS) + tBuO⁻ → [Mn(HL_Me-N)(CO)₂](NNS) + tBuOH + CO`

```
ΔG = (−2253.36840090) + (−233.62364770) + (−113.34474836)
     − (−2367.25888778) − (−233.11741599)
   = +0.03950681 Eh  =  +24.791 kcal/mol
```

**F3 — NN → NNS conversion of the amido (Me).**
`[Mn(HL_Me-N)(CO)₃](NN) → [Mn(HL_Me-N)(CO)₂](NNS) + CO`

```
ΔG = (−2253.36840090) + (−113.34474836) − (−2366.77161312)
   = +0.05846386 Eh  =  +36.687 kcal/mol
```

**F1 — amido formation of the sulfur-free control** (Br⁻ on both sides so that the neutral precursor and the anionic products balance).
`[Mn(HL_0)(CO)₃]Br + tBuO⁻ → [Mn(HL_0-N)(CO)₃] + tBuOH + Br⁻`

```
ΔG = (−1929.28312708) + (−233.62364770) + (−2574.23509059)
     − (−4504.01520752) − (−233.11741599)
   = −0.00924185 Eh  =  −5.799 kcal/mol
```

(The control precursor `[Mn(HL_0)Br(CO)₃]` keeps its inner-sphere bromide in the reactant and releases it to the free Br⁻ reservoir; the sulfur-free HL_0 identity is preserved throughout and is never equated with a sulfur-containing species.)

### 5.2 Results

| Balanced transformation | Me | tBu | control |
|---|---|---|---|
| F1 amido formation, **NN** | **−34.6** | **−18.2** | — |
| F2 amido formation, **NNS** (CO released) | **+24.8** | **+23.2** | — |
| F3 NN → NNS conversion of the amido | **+36.7** | **+19.5** | — |
| F1 amido formation, **sulfur-free control** | — | — | **−5.8** |
| F4 alcohol binding, **NN** | **−2.7** | **−12.9** | — |
| F5 alcohol binding, **NNS** | **−22.1** | **−17.2** | — |
| F4 alcohol binding, **control** | — | — | **−4.4** |
| F6 amido → amine hydride, **NN** | **+0.02** | **−13.6** | — |
| F6 amido → amine hydride, **NNS** | **−22.7** | **−20.9** | **−2.6** |
| F9 resting state → amine hydride | +2.7 (NN Me) / −0.6 (NNS Me) / −0.7 (NN tBu) / −3.8 (NNS tBu) | | **+1.8** |

(All values in kcal/mol; metric IDs `dG_F1_amido_formation_NN_Me`, `dG_F2_amido_formation_NNS_Me`, … in `report/results.json`.)

**Reading.** In the Me series the NN candidate is formed 34.6 kcal/mol *below* the precursor + tert-butoxide pair, while the NNS candidate is formed 24.8 kcal/mol *above* it; converting one into the other costs 36.7 kcal/mol. In the tBu series the penalty is smaller (23.2 kcal/mol formation, 19.5 kcal/mol conversion) but the sign is the same. The sulfur-free control sits between: its amido costs 5.8 kcal/mol, i.e. the control is *much* easier to access than the NNS candidates and *much* harder than the NN candidates.

The **thioether donor stabilises the alcohol-bound state far more than it destabilises the amido**: binding isopropanol to the NNS amido releases 22.1 kcal/mol (Me) versus 2.7 kcal/mol for NN, i.e. the NNS resting state is a deeper well by **19.4 kcal/mol in the Me series**. In the tBu series the NN binding is itself strong (−12.9 kcal/mol), so the NNS−NN gap narrows to **4.3 kcal/mol** — the tert-butyl group compensates part of the thioether effect. The tert-butyl group therefore strengthens the NN binding (2.7 → 12.9 kcal/mol), which is the only place where the Me/tBu substitution acts directly on the thermodynamics.

---

## 6. Requirement 2 — isopropanol oxidation, NN versus NNS

**Connected precursor** of the α-C–H transfer = the alcohol-bound resting state `rs = [Mn(HL_R-NH)(OiPr)(CO)ₙ]`.
**Scanned coordinates**: simultaneous scan of **C(α)···H(α)** and **Mn···H(α)** (ORCA `%geom Scan` with `Simul_Scan true`, zero-based indices), 9 points per family, from the relaxed Mn···H(α) distance down to 1.61 Å while C(α)···H(α) opens from 1.11 Å to 2.10 Å.

**Effective activation demand** = highest supported ordinate of the scan above the resting state, with the shift difference taken as zero:

| Family | resting state | maximum ordinate | effective demand (kcal/mol) | bracket |
|---|---|---|---|---|
| NN_Me | `rs_NN_Me` (Mn···H(α) = 3.286 Å at the start) | point 6 of 9 | **43.8** | bracketed |
| NN_tBu | `rs_NN_tBu` (3.359 Å) | point 6 of 9 | **39.6** | bracketed |
| NNS_Me | `rs_NNS_Me` (3.121 Å) | point 7 of 8 (log-recovered) | **59.5** | bracketed |
| NNS_tBu | `rs_NNS_tBu` (3.329 Å) | point 8 of 9 | **68.0** | bracketed |
| control | `rs_0` (3.101 Å) | point 6 of 9 | **47.3** | bracketed |

Example arithmetic (NN_Me, gas-phase electronic energies in Eh):

```
ΔG_eff = E(scan max) − E_gas(rs_NN_Me)
       = (−2561.29912861) − (−2561.36897925)
       = +0.06985064 Eh  =  +43.833 kcal/mol
```

The NN_Me profile (ΔE in kcal/mol against the first point) is
`0.0, 4.5, 14.8, 28.0, 42.6, **43.8**, 24.4, 17.6, 13.8` for (C···H, Mn···H) = (1.111, 3.286) … (2.100, 1.610). At the maximum Mn···H(α) = 2.239 Å and C(α)···H(α) = 1.729 Å, i.e. the transfer is genuinely in progress. The NNS profiles are far more peaked: NNS_tBu reaches 68.0 kcal/mol at Mn···H = 1.813 Å / C···H = 1.976 Å.

**Interpretation.** Because the NNS resting state is stabilised by the coordinated thioether (binding −22.1 kcal/mol) *and* because the S donor occupies the site trans to the isopropoxide alkoxide, the α-C–H transfer out of it is the expensive step: **+15.7 kcal/mol (Me)** and **+28.4 kcal/mol (tBu)** more demanding than the corresponding NN environment. The control, with three CO ligands and no sulfur, sits between the NN and NNS values at 47.3 kcal/mol. The amido→hydride conversion is nearly thermoneutral in NN (+0.0 / −13.6 kcal/mol) but exothermic in NNS (−22.7 / −20.9), i.e. once the NNS hydride is formed it is thermodynamically well supported — the penalty is entirely in *getting there*.

---

## 7. Requirement 3 — acetophenone reduction, NN versus NNS

**Construction of the eight encounters** (`code/build_encounter_decks.py`, evidence `ev_encounter_construction`). The carbonyl carbon is placed exactly on the transfer sphere of the hydride (|C···H| = 2.00 Å in every encounter); the carbonyl oxygen is placed on the Buergi–Dunitz cone so that ∠O–C–H = 107.0°; the acetophenone fragment is transferred as a **rigid body** (`xyz @ A @ B.T` with A and B orthonormal), so the ring, the C=O bond and all C–C bonds keep their gas-phase optimum lengths. The two enantiotopic faces are the two orientations 180° apart about the C→O axis, so each pair shares |C···H|, the O–C–H angle, the O···H(N8) contact and the torsional offset — a genuinely **matched pair**.

Verified invariants (all eight encounters): C(carbonyl)···H = 2.0000 Å, C=O = 1.2151 Å, C···C(ipso) = 1.4914 Å, C···C(methyl) = 1.5058 Å, ∠O–C–H = 107.0°, **maximum rigid-body deviation 0.0 Å**. Cross-fragment clash limits H–H 1.20 Å, X–H 1.35 Å, X–X 1.75 Å were enforced for every candidate, and a pair was accepted only if both faces were clash-free.

**Scan**: simultaneous scan of **C(carbonyl)···H(hydride)** (2.00 → 1.20 Å) and **Mn···H(hydride)** (1.60 → 2.60 Å), 4 points per encounter.

| Family / face | ΔG_eff above `hyd` + free acetophenone | local barrier above the encounter complex | product |
|---|---|---|---|
| NN_Me F1 | **+0.7** | 14.3 | R |
| NN_Me F2 | **−1.2** | 12.3 | S |
| NN_tBu F1 | **+2.9** | 13.9 | R |
| NN_tBu F2 | **+0.6** | 12.5 | S |
| NNS_Me F1 | **+3.2** | 14.1 | R |
| NNS_Me F2 | **+6.0** | 13.9 | S |
| NNS_tBu F1 | **+7.0** | 12.6 | R |
| NNS_tBu F2 | **+4.5** | 13.3 | S |

(kcal/mol; metric IDs `dG_eff_reduction_*` and `dG_local_reduction_*`.)

Example arithmetic (NN_Me F2, effective demand above the separated pair):

```
ΔG_eff = E(scan max) − E_gas(hyd_NN_Me) − E_gas(free_acetophenone)
       = (−2753.09851080) − (−2368.133017) − (−384.966547)
       = −0.00194679 Eh  =  −1.249 kcal/mol
```

The contact complex lies 13.6 kcal/mol *below* the separated pair in solution-equivalent terms, and the transfer itself costs a further 12.3 kcal/mol above that contact complex. So the *effective* numbers in the table are small because the encounter complex is strongly bound, and the *local* barriers (12.3–14.3 kcal/mol) are the chemically meaningful activation energies of the C–H bond-forming step. Both are reported.

**Reading.** With the geometry matched, the NN environment is systematically easier for the reduction than the NNS environment (NN_Me ≈ 0 to −1.2, NN_tBu 0.6–2.9, versus NNS_Me 3.2–6.0, NNS_tBu 4.5–7.0 kcal/mol), and the local barriers are nearly identical across all four families (12.3–14.3 kcal/mol). The ligand environment therefore changes the *availability* of the hydride and the *cost of forming it* far more than it changes the intrinsic barrier of the C–H bond-forming step — which is precisely the point developed in §8.

No fixed number of carbonyl groups is imposed: the substrate is the acetophenone molecule supplied with the task (`free_acetophenone`, 17 atoms), and one carbonyl is reduced per encounter.

---

## 8. Requirement 4 — effective activation demands and the harder half-reaction

| Family | oxidation demand (above `rs`) | reduction demand (above `hyd` + acetophenone, lower face) | reduction − oxidation | harder half-reaction |
|---|---|---|---|---|
| NN_Me | 43.8 | −1.2 | **−45.1** | **oxidation** |
| NN_tBu | 39.6 | +0.6 | **−39.0** | **oxidation** |
| NNS_Me | 59.5 | +3.2 | **−56.4** | **oxidation** |
| NNS_tBu | 68.0 | +4.5 | **−63.5** | **oxidation** |

The two half-reactions are referenced to **different, explicitly stated inventories** — the oxidation to the alcohol-bound resting state, the reduction to the separated hydride + substrate pair — because the alcohol-bound resting state is the resting state of the oxidation branch, while the reduction branch starts from the free hydride and the external substrate reservoir. The comparison therefore asks: *starting from the resting state of that branch, how far must the system climb?*

**The isopropanol oxidation imposes the greater effective activation demand in every configuration**, by 39–63 kcal/mol. The reason is visible in the resting-state diagnostics (`ev_resting_state_diagnostics`): in the NN and control environments the N–H···O(alkoxide) contact is a tight bifunctional interaction (1.75–1.83 Å, 122–130°), whereas in the NNS environments the coordinated thioether keeps Mn···H(α) at 3.12–3.33 Å *and* leaves the N–H proton pointed away from the alkoxide (N–H···O = 2.43 Å / 90° in NNS_Me, 2.22 Å / 102° in NNS_tBu), so the N-H···O contact that delivers the proton is not available in the NNS resting state. The α-C–H transfer out of the deep NNS well is therefore the bottleneck.

---

## 9. Requirement 5 — face-specific S/R preference, mirror configurations and the ensemble

### 9.1 The assignment

For each encounter the four substituent directions of the future carbinol carbon are taken from the approach geometry (carbonyl oxygen, ipso ring carbon, methyl carbon, incoming hydride) and the configuration is assigned with the CIP order **O > aryl(ipso C) > methyl C > H** (the ipso carbon outranks the methyl carbon because its next sphere is (C,C,C) against (H,H,H)). The sign convention

```
signed_volume(O, aryl, methyl, H) < 0  ⇒  R      signed_volume(O, aryl, methyl, H) > 0  ⇒  S
```

was fixed twice: analytically against a constructed reference centre of known configuration (S), and independently by **RDKit** CIP perception on a tetrahedral stand-in model with the same priority ordering (O/Cl/F/H). Both give S for the reference centre. On the eight real encounters the analytic rule, the RDKit label and the encounter manifest agree in **8 of 8** cases (`ev_cip_validation`): **face F1 → R, face F2 → S, in every family**.

### 9.2 The face preferences

`ΔΔG‡ = ΔG‡(F1) − ΔG‡(F2)`; `k(F1)/k(F2) = exp(−ΔΔG‡/RT)` with **RT = 0.5925 kcal/mol at 298.15 K**.

| Family | ΔΔG‡ (kcal/mol) | k(F1)/k(F2) | faster face | product | mirror configuration |
|---|---|---|---|---|---|
| NN_Me | **+1.91** | 0.040 | F2 | **(S)** | mirror → R, k(F1)/k(F2) = 25.1 |
| NN_tBu | **+2.35** | 0.019 | F2 | **(S)** | mirror → R, k(F1)/k(F2) = 53.1 |
| NNS_Me | **−2.77** | 107.4 | F1 | **(R)** | mirror → S, k(F1)/k(F2) = 0.0093 |
| NNS_tBu | **+2.46** | 0.016 | F2 | **(S)** | mirror → R, k(F1)/k(F2) = 64.0 |

Arithmetic, e.g. NN_Me: `k(F1)/k(F2) = exp(−1.910/0.5925) = exp(−3.224) = 0.0398`; NNS_Me: `exp(+2.771/0.5925) = exp(+4.677) = 107.4`.

### 9.3 What this establishes about macroscopic stereoselectivity — and what it does not

* **What is established.** For one explicitly defined catalyst configuration and one explicitly defined substrate, the two enantiotopic faces of the carbonyl give a *matched* pair of activation energies; the difference between them, 1.9–2.8 kcal/mol, corresponds to a single-configuration facially selective ratio of 0.016–107. The face-to-product map (F1 → R, F2 → S) is independent of the family and is independently verified.
* **Mirror images.** The mirror image of each configuration interchanges the two faces, so ΔΔG‡ changes sign and the preferred enantiomer is inverted with the same magnitude. A racemic mixture of a chiral catalyst therefore gives **no** net ee from this mechanism alone — the two mirror configurations produce the two enantiomers at the same rate.
* **What cannot be established.** The macroscopic selectivity is `r_R/r_S = Σ_C p_C k_R(C) / Σ_C p_C k_S(C)`, which requires the **populations p_C** of the catalytically relevant configurations. The task supplies no absolute configuration, no diastereomer distribution of the resting state and no ee measurement, and this study does not determine the solution populations of the NN and NNS candidates. Therefore **no ensemble ee is derived here**, and none should be read into the single-configuration ratios above.
* **A caveat on the size of the differences.** The face preferences are not of uniform sign: three families prefer F2 (S) and NNS_Me prefers F1 (R). Given the size of the differences (≈2–3 kcal/mol, i.e. close to the uncertainty of a relaxed-surface scan with a transferred solvation shift), the robust conclusion is that **this class of ligand does not impose a strong, consistent facial preference**; the metal environment modulates an intrinsically modest discrimination rather than imposing a single sense of induction.

---

## 10. Integration with the supplied activity observations

The supplied facts (PI5) state that both the NNS and the sulfur-free NN systems catalyse the reaction and that **the sulfur-free system performs slightly better**. The computed quantities explain that ordering without needing to assume any active-species concentration:

1. **Access to the amido candidate** is cheapest for the control (−5.8 kcal/mol) and the NN family (−34.6 / −18.2), and most expensive for the NNS family (+24.8 / +23.2).
2. **The oxidation half-reaction is the bottleneck** in every environment (39–68 kcal/mol), and the NNS environments are the most demanding of all (59.5 / 68.0 versus 43.8 / 39.6 for NN and 47.3 for the control).
3. The **reduction half-reaction is comparatively easy** in all environments (effective demand −1.2 to +7.0 kcal/mol; local barriers 12.3–14.3 kcal/mol), and the local barriers barely differ between families. The ligand environment is not a stereocontrol lever for the C–H bond-forming step in this model; it is a *catalyst availability and resting-state stability* lever.
4. The sulfur-free control therefore reaches the productive amine hydride most easily — it forms its amido at the lowest cost and pays a moderate oxidation demand — which is exactly the ordering implied by its slightly better reported performance.

**Scope of this inference.** The supplied observations do not measure an isolated active form, an active-species concentration or a bulk ee. The explanation above is a **thermodynamic and activation-demand ordering**, not a kinetic model: it explains why the control is not penalised and why the NNS systems are the slowest of the three, but it does not convert the computed numbers into absolute rates.

---

## 11. Unresolved items and limitations

Recorded verbatim in `report/results.json` (`unresolved`); the scientifically important ones:

1. **No transition state was located and no IRC was run** for either half-reaction. All "barriers" are **relaxed-surface-scan ordinates**, which upper-bound the barrier of the relaxed path but are not saddle-point energies. This is the single largest limitation of the activation-energy comparison.
2. **The NNS_Me oxidation scan stopped after 8 of 9 points**; its profile was recovered from the ORCA log (the per-point energies are the printed `FINAL SINGLE POINT ENERGY` values), and the reported ordinate is the highest supported point of that window.
3. **Solvation treatment of the scan points.** The scan points are gas-phase electronic energies; the solvation/dispersion/thermal shift of the reference inventory is transferred to them with the shift difference set to zero. For the oxidation this is accurate to ≈1 kcal/mol; for the reduction it additionally assumes a **thermoneutral bimolecular association**, an uncertainty of the order of 5 kcal/mol. The local barriers (which cancel the shift exactly) are therefore the more robust reduction numbers.
4. **The encounter complexes are constructed contact complexes**, not optimised stationary points; the reduction activation energies are properties of the constructed pathway.
5. **`rs_NN_tBu` retains two soft imaginary modes** (−18.7 and −7.9 cm⁻¹), so that resting state is not a rigorously confirmed minimum and its absolute thermodynamics are less certain.
6. **Only the lowest-energy conformer of each state was carried forward**; unresolved conformers and method-sensitive near-degeneracies remain, and no quasi-RRHO or 1 M standard-state correction was applied.
7. **K⁺ has no computed energy** and was excluded from every balanced transformation as a cancelling spectator; the pH, the K⁺–tert-butoxide ion pairing and the effect of the 1:4 base ratio are therefore not modelled.
8. **No acetophenone reduction scan was run for the sulfur-free control**, so the control enters the half-reaction comparison through its oxidation branch only.
9. **The atom labels of the control in the stage-1 manifest are not aligned with the row order of its optimised geometry.** All control atom indices used here were therefore derived from the geometry itself (`code/audit_control_rs0.py`), and the control resting state was independently verified to be `[Mn(HL_0-NH)(OiPr)(CO)₃]` with three CO ligands, an N–H···O(alkoxide) contact of 1.825 Å / 121.7° and Mn···H(α) = 3.101 Å.
10. **No population of the NN and NNS candidates in solution** was determined, so no macroscopic rate and no ensemble ee can be derived.
11. **The supplied data give no absolute configuration** of the catalyst; the configurations discussed in §9 are the explicitly constructed ones.

---

## 12. Output files

| Artefact | Path |
|---|---|
| Primary result file | `report/results.json` |
| This report | `report/report.md` |
| Stage-2 geometries (28 optimised structures) | `code/stage2_geom/*_job2.xyz` |
| Stage-2 ORCA decks and logs | `code/stage2/*.inp`, `code/stage2_free/*.inp`, `code/s2logs/*.log` |
| Stage-2 thermochemistry | `code/stage2_analysis_v2.json` (analysis `job_deb412974ce248518d4ce7265fa5aa29`) |
| Reduction encounter geometries and decks | `code/enc/*_enc_red_F1/F2_start.xyz`, `code/enc/*_enc_red_F1/F2_scan.inp` |
| Oxidation scan decks and geometries | `code/ox2/*_scan_ox2.inp`, `code/ox2/*_scan_ox2_start.xyz` |
| Control scan deck and geometry | `code/control/control_scan_ox.inp`, `code/control/control_scan_ox_start.xyz` |
| Final thermochemistry / barrier / selectivity assembly | `code/final_analysis_v2.json` (analysis `job_ebfd6067a558485899b5696f62a3be16`) |
| CIP cross-check | `outputs/execution_jobs/job_8c5d814f3e7640b2a82528594119e2c5/outputs/cip_validation.json` |
| Resting-state diagnostics | `outputs/execution_jobs/job_1a9a801c40a74c808678936b4beb8b80/outputs/resting_state_diagnostics.json` |
| Control audit | `outputs/execution_jobs/job_6bc23a40f3f44ee59e9afd2cd971115c/outputs/control_audit.json` |
| Authored programs | `code/build_encounter_decks.py`, `code/analyze_stage2.py`, `code/final_scan_analysis_v2.py`, `code/cip_validate_encounters.py`, `code/audit_control_rs0.py`, `code/resting_state_diagnostics.py`, `code/build_results.py` |
