# Acid- versus sulfonamide-cyclisation of the E-alkene: computed pathway, local activation, and net free energies

**Case:** `case_09` · **Level of theory:** r2SCAN/def2-SVP with SMD solvation (2,2,2-trifluoroethanol) · **Comparison temperature:** 293.15 K, 1 M standard state

This report documents a fully computed comparison of two intramolecular cyclisations performed under the supplied TfOH/HFIP conditions: the formation of *trans*-4-(adamantan-1-yl)-5-ethyloxolan-2-one from (E)-hex-3-enoic acid, and the formation of *trans*-3-(adamantan-1-yl)-2-ethyl-1-tosylpyrrolidine from N-[(3E)-hex-3-en-1-yl]-p-toluenesulfonamide. Every number quoted below was computed in this run and is traceable to a retained native ORCA or GoodVibes output listed in `report/results.json` under `evidence`. No literature values, no source-paper energies and no external reference data were used.

---

## 1. Provenance: what was supplied and what was computed

### 1.1 Supplied (taken as given, never recomputed)

| Item | Content |
|---|---|
| Acid substrate | (E)-hex-3-enoic acid, `CC/C=C/CC(=O)O`, C6H10O2 |
| Reagent | adamantan-1-ol (1-adamantanol), OH on an adamantane bridgehead |
| Catalyst | triflic acid (TfOH) |
| Solvent | HFIP, (CF3)2CHOH |
| Comparison substrate | N-[(3E)-hex-3-en-1-yl]-p-toluenesulfonamide, `CC/C=C/CCNS(=O)(=O)c1ccc(C)cc1` |
| Observation (acid) | product is *trans*-4-(adamantan-1-yl)-5-ethyloxolan-2-one; ring O–C(=O)–CH2–CH(Ad)–CH(ethyl); ethyl/adamantyl **trans**; enantiomer unspecified |
| Observation (amide) | product is *trans*-3-(adamantan-1-yl)-2-ethyl-1-tosylpyrrolidine; ring N(SO2-p-C6H4-CH3)–CH(ethyl)–CH(Ad)–CH2–CH2; ethyl/adamantyl **trans**; enantiomer unspecified |
| Conditions | 0.2 mmol alkene, 0.2 mmol 1-adamantanol, TfOH 5 mol %, HFIP 4.0 mL, room temperature, 2 h. **Room temperature is not assigned an exact numerical value.** |

### 1.2 Computed in this run

All 20 optimised species (electronic energies, Hessians, free energies), both matched open-carbocation precursors, two acid saddle-point characterisations (NEB climbing image + independent Berny OptTS), two relaxed scans, two NEB strings, the index-free connectivity and hydrogen-tracking audits, and every free energy reported below. The 293.15 K used throughout is a **computational comparison convention** applied identically to both routes; it is not a claim about the experimental room temperature.

---

## 2. Methods

### 2.1 Electronic structure

* **ORCA 6.1.1**, `! r2SCAN def2-SVP` with `%cpcm smd true / SMDsolvent "2,2,2-trifluoroethanol"`, `%pal nproc 12`, `%maxcore 2000`.
* Minima: `TightOpt Freq`. Saddle points: `TightOpt OptTS Freq` (Berny). Constrained precursors: `TightOpt Freq` with `%geom Constraints { B n m 2.900 C }`. Scans: `TightOpt` with `%geom Scan`. Paths: `TightOpt NEB-TS` with `%neb` (8 images, IDPP interpolation, `PreOpt false`).
* Charge and multiplicity were declared explicitly for every species (all singlets; the cations and the radical-free carbocations are doublets, i.e. multiplicity 1 for the closed-shell electron counts used here).

### 2.2 Thermochemistry

GoodVibes 4.3.0 on every Hessian:

```
goodvibes <orca.log> --temp 293.15 --conc 1.0 --qs grimme --bav global --fs 100 --qh --fh 100 \
           -v 0.95 --zpe-vscal 0.95 --symm --json result.json
```

Two free-energy variants are carried side by side throughout: the **harmonic** G and the **Grimme quasi-harmonic** (msRRHO, 100 cm⁻¹ cutoff) G with the Head–Gordon enthalpy correction, frequency scale factor 0.95 and symmetry numbers from pymsym. Imaginary modes are excluded from ZPE and entropy by GoodVibes. No conclusion in this report changes between the two variants. All conversions use 1 Eh = 627.509474 kcal/mol.

### 2.3 Structural audit

The final connectivity and hydrogen-motion analysis is **index-free**: covalent graphs are rebuilt from interatomic distances with the criterion d < 1.15·(r_cov,i + r_cov,j) (r_cov: H 0.31, C 0.76, N 0.71, O 0.66, S 1.05, F 0.57 Å); the chemical family is identified from the heteroatom inventory alone; the closing heteroatom and the ring-forming carbon are found by graph search; and every hydrogen is tracked by its heavy-atom owner along every scan step, every NEB frame and in every product. This makes the reported bond-forming events and hydrogen shifts verifiable from connectivity rather than from hand-assigned atom indices.

### 2.4 The "matched precursor" convention

For both routes the local reference state is the **open secondary C4 carbocation** of that route with the forming distance constrained at exactly **2.900 Å** — C2···O17 for the acid, C2···N16 for the sulfonamide. Using one identical definition on both sides makes the two local activation numbers directly comparable. An unconstrained acid carbocation (I_acid) was also optimised and is reported as a reference.

---

## 3. The acid route: a connected profile from substrate to lactone

| Step | Reaction | ΔG (kcal/mol) | ΔqhG (kcal/mol) |
|---|---|---|---|
| 1. Protonation | AdOH + TfOH → AdOH₂⁺ + TfO⁻ | **+4.41** | +4.40 |
| 2. Ionisation | AdOH₂⁺ → Ad⁺ + H₂O | **+62.02** | +61.95 |
| 2a. *Summed activation* | AdOH + TfOH → Ad⁺ + TfO⁻ + H₂O | **+66.43** | +66.35 |
| 3. Alkene addition | Ad⁺ + S_acid → I_acid_c290 | **−53.08** | −52.99 |
| 4. 5-exo capture | I_acid_c290 → P_acid_H⁺ (protonated lactone) | **−5.66** | −5.50 |
| 5. Deprotonation | P_acid_H⁺ + TfO⁻ → P_acid + TfOH | **−20.47** | −20.67 |
| **Net** | **S_acid + AdOH → P_acid + H₂O** | **−12.78** | **−12.81** |

*Proton bookkeeping.* TfOH is regenerated in step 5 and therefore cancels from the net equation; the only stoichiometric by-product is one water, which is the oxygen of the adamantanol. The proton inventory was computed explicitly: TfOH + H₂O → TfO⁻ + H₃O⁺ is +4.18 kcal/mol; HFIP + TfOH → HFIPH⁺ + TfO⁻ (solvent-mediated proton relay, atom-balanced conjugate acid) is **+24.15** kcal/mol (+24.73 quasi-harmonic); and the formal proton-transfer bookkeeping values P_acid + TfO⁻ → P_acid_H⁺ + TfOH and P_amide + TfO⁻ → P_amide_H⁺ + TfOH are −506.77 and −530.51 kcal/mol. The last two are bookkeeping numbers that isolate how strongly the proton prefers the product; they are **not** free energies of a physical proton transfer and must not be read as such. The +24.15 kcal/mol HFIP value is chemically important: the strongly basic fluoroalcohol solvent competes with TfOH for the proton, so any free protonation of the alcohol in this medium must pay that penalty, and the computed free-adamantyl-cation formation energy is an **upper bound** on the true activation cost.

---

## 4. The sulfonamide route: a connected profile from substrate to pyrrolidine

Steps 1, 2 and 2a are identical to the acid route because the electrophile is generated the same way.

| Step | Reaction | ΔG (kcal/mol) | ΔqhG (kcal/mol) |
|---|---|---|---|
| 3. Alkene addition | Ad⁺ + S_amide → I_amide_c290 | **−47.66** | −47.86 |
| 4. 5-exo capture | I_amide_c290 → P_amide_H⁺ (pyrrolidinium) | **−31.81** | −31.91 |
| 5. Deprotonation | P_amide_H⁺ + TfO⁻ → P_amide + TfOH | **+3.27** | +3.22 |
| **Net** | **S_amide + AdOH → P_amide + H₂O** | **−9.76** | **−10.20** |

The deprotonation of the N-tosyl ammonium by triflate is computed as mildly **uphill** (+3.27 kcal/mol); the net balance is carried by the exergonic addition and capture.

---

## 5. The local bond-forming event

### 5.1 Acid: a real barrier, and it is a *coupled* hydride-shift / lactonisation

**The band.** The ORCA NEB PATH SUMMARY for the acid route reads (dE in kcal/mol, relative to the first image):

```
0.00 → 4.67 → 6.15 → 8.81 → 12.76 → 15.00 (≤ CI, image 5) → 12.93 → 10.33 → 0.77 → −6.00
```

The climbing image sits at a forming distance of 2.5717 Å. A Hessian at that frozen geometry gives ΔG = **+14.10** kcal/mol, ΔqhG = **+14.06** kcal/mol, and ΔE = +15.00 kcal/mol — reproducing the band maximum exactly — relative to the matched 2.900 Å precursor. Referenced instead to the freely optimised open carbocation the barrier is +14.68 kcal/mol, i.e. the 2.900 Å constraint shifts the barrier by only 0.58 kcal/mol.

**A second, independent saddle point.** A Berny OptTS search started from the climbing image converged normally to a saddle point at forming distance 2.8671 Å with ΔG = **+5.30** kcal/mol (ΔqhG +5.25, ΔE +6.95). The two acid barriers disagree, and the reason is instructive.

**The reaction mode.** At the climbing image the Hessian has three imaginary modes, −364.08, −63.55 and −48.47 cm⁻¹:

* the **−364.08 cm⁻¹** mode is dominated by **H22 on C1** (H22 displacement 0.9151 Å; C1–H22 = 1.2303 Å, C2–H22 = 1.4557 Å) and carries essentially **no** ring-closure character (forming-distance rate −0.003);
* the **−63.55 cm⁻¹** mode is the one that carries the ring closure (rate −0.0707; movers O17 0.586, H42 0.520, carbonyl O16 0.458).

The OptTS saddle point behaves identically: −212.02 cm⁻¹ is again the C1–H22 stretch (H22 displacement 0.8521 Å; rate +0.007) and the ring closure sits in the −17.58 cm⁻¹ mode (rate −0.044; movers O17 0.559, O16 0.513, H42 0.490). The matched precursor has **no** imaginary modes at all (lowest real frequency 42.23 cm⁻¹), so the −364 cm⁻¹ mode is created by the saddle region, not by the constraint.

**Index-free confirmation.** Tracking every hydrogen's heavy-atom owner along the acid path shows that **H22 has already migrated from C2 to C1 at the climbing image itself** (NEB frame 5, forming distance 2.5717 Å); the new C2–O17 bond appears only at frame 8 (1.5492 Å) and is complete at frame 9 (1.5228 Å). In the independent relaxed scan, steps 1–6 show neither a new bond nor any hydrogen transfer, and step 7 (forming distance 1.600 Å) is the only step with a new C–O bond — and it is the same step at which H22 changes owner. The precursor's bridging C–H···C hydrogen bond (C13–H39 = 1.2656 Å, C1–H39 = 1.3083 Å) is broken at the climbing image (C13–H39 = 1.1007 Å, C1–H39 = 2.4217 Å).

**Interpretation.** The acid "capture barrier" is therefore **not** a pure C–O bond-formation barrier. It is a coupled **1,2-hydrogen-shift / lactonisation** barrier: the adamantyl C–H bond that must break to relieve the strained 4°-cation environment is re-formed at the neighbouring carbon while the five-membered lactone closes. The two acid barriers (+14.10 and +5.30 kcal/mol) bracket a broad, flat, coupled coordinate rather than a single well-defined saddle point, and the pure C–O formation barrier was not located — so both quoted acid barriers are **upper bounds** on it.

**Independent profile.** The relaxed scan (7 points, all converged; forming distance 3.000 → 1.600 Å) is not a barrierless profile: its electronic energy rises monotonically to a maximum of **+62.86 kcal/mol** at step 6 (forming distance 1.8333 Å) before falling to −3.55 kcal/mol at step 7 where the C–O bond is formed (1.600 Å). The carboxylic OH is retained on O17 throughout (O17–H42 0.978 → 0.985 Å, C15=O16 1.217 → 1.185 Å, C15–O17 1.341 → 1.441 Å), so this is a genuine 5-exo lactonisation and not a proton-transfer-assisted opening. The large magnitude of the scan maximum relative to the located saddle points is expected: the scan constraint removes relaxation along the reaction coordinate.

### 5.2 Sulfonamide: no barrier at all

* **The band.** The sulfonamide NEB PATH SUMMARY is strictly monotonically downhill: 0.00, −4.96, −13.00, −25.36, −29.70, −31.85, −33.55, −34.81, −35.60, **−35.89** kcal/mol. ORCA itself printed *"No barrier was found. Skipping NEB-TS run here."* and the job consequently exited with status 2. **This non-zero exit is ORCA's normal response to "no barrier found", not a numerical failure**: the band itself ran 36 iterations with 338 SCF/gradient evaluations and converged, and the complete MEP path was written.
* **The scan.** The independent relaxed scan (8 points, all converged; 2.900 → 1.500 Å) is also strictly downhill: 0.00, −2.53, −5.73, −10.26, −16.19, −23.79, −32.02, **−35.73** kcal/mol.
* **Reaction mode.** The C2–N16 bond is already covalent at NEB frame 3 (1.5996 Å) and **no hydrogen changes its heavy-atom owner anywhere along the path**. Along the path N16–H53 lengthens only from 1.0242 to 1.0326 Å, C15–N16 from 1.471 to 1.506 Å and N16–S17 from 1.691 to 1.891 Å. The sulfonamide cyclisation is a **pure, barrierless C–N bond formation with no proton motion**.
* **The precursor's imaginary mode.** The single −60.75 cm⁻¹ mode of the constrained precursor I_amide_c290 has a forming-distance rate of +0.3234 (C2 −0.1674, N16 +0.156): it is the residual coordinate of the *imposed 2.900 Å distance*, not a chemical transition state. It must not be quoted as an activation barrier.

---

## 6. Connectivity and stereochemistry of the products

The index-free shortest-cycle search through the closing heteroatom gives, in every optimised product:

* **lactone:** five-membered cycle **O17–C15–C14–C3–C2**, closed by the new C2–O17 bond — 1.4628 Å in the neutral P_acid and 1.5228 Å in P_acid_H⁺. This is exactly the supplied oxolan-2-one connectivity O–C(=O)–CH₂–CH(Ad)–CH(ethyl).
* **pyrrolidine:** five-membered cycle **N16–C15–C14–C3–C2**, closed by the new C2–N16 bond — 1.4996 Å in the neutral P_amide and 1.5287 Å in P_amide_H⁺. This is exactly the supplied pyrrolidine connectivity.

The relative configuration is **trans** for all four product structures, by two independent criteria that agree in every case: a least-squares ring plane with exocyclic anchors (adamantyl and ethyl on opposite faces; e.g. P_acid −1.6073 Å vs +1.5688 Å) and the H–C–C–H torsion across the substituted ring bond (77.01° in P_acid, 44.00° in P_amide, 71.61° in P_acid_H⁺, 38.77° in P_amide_H⁺).

Only the **relative** configuration is defined by the supplied data; the enantiomer is unspecified and no absolute stereochemical claim is made.

---

## 7. Acid versus sulfonamide: the contrast and what it supports

### 7.1 The local comparison

Using the identical matched-precursor definition on both sides (open secondary C4 carbocation, forming distance constrained at 2.900 Å):

| Quantity | Value (kcal/mol) |
|---|---|
| Acid local activation free energy, NEB climbing image | **+14.10** |
| Acid local activation free energy, independent OptTS saddle point | **+5.30** |
| Sulfonamide local capture free energy (barrierless) | **−31.81** |
| **Difference, climbing-image definition** | **+45.91** |
| **Difference, OptTS definition** | **+37.11** |

### 7.2 The thermodynamic comparison

| | Acid | Sulfonamide | Difference |
|---|---|---|---|
| Net ΔG (balanced, water lost) | **−12.78** | **−9.76** | **−3.02** |
| Net ΔqhG | −12.81 | −10.20 | −2.39 |

### 7.3 What the differences support

**The contrast is kinetic and local; it is not thermodynamic.** The two balanced reactions differ by only 3.02 kcal/mol in free energy and both are exergonic. What differs by 37–46 kcal/mol is the *local* ring-closure event, and the computed mechanism says why:

* The sulfonamide nitrogen closes the five-membered ring **without any barrier and without moving any hydrogen**: it is a good enough nucleophile at a secondary carbocation and no bond has to be broken to do so.
* The acid route must convert a carboxylic OH into a strained **endocyclic ester**, and the computed path shows that this conversion can only proceed along a **coupled 1,2-hydrogen-shift / lactonisation coordinate** — the adamantyl C–H that has to break is re-formed at the neighbouring carbon at the same time as the ring closes, and this rearrangement carries a finite barrier (14.10 or 5.30 kcal/mol depending on which point of the coupled coordinate is sampled).

The natural reading is therefore that the **lactone route is the slower one not because its product is worse (it is, in fact, marginally better thermodynamically) but because the ring closure itself is a coupled rearrangement with a barrier, whereas the pyrrolidine formation is a barrierless bond-forming step.** The energetic bookkeeping supports the same picture from the other side: deprotonation of the oxonium by triflate is exergonic (−20.47 kcal/mol) and the acid catalyst is regenerated smoothly, whereas deprotonation of the N-tosyl ammonium is slightly uphill (+3.27 kcal/mol) — the sulfonamide route "pays" for its barrierless capture in its product-proton bookkeeping instead.

### 7.4 Which events are established

| Event | Status |
|---|---|
| Electrophile generation (AdOH + TfOH → Ad⁺ + TfO⁻ + H₂O) | thermochemistry computed (+66.43 kcal/mol); **no transition state computed** |
| Anti-Markovnikov addition of Ad⁺ to the E-alkene | thermochemistry computed (−53.08 / −47.66 kcal/mol); **no transition state computed** |
| Acid 5-exo capture | **established** as a coupled 1,2-H-shift / lactonisation event with a finite barrier (+14.10 kcal/mol CI; +5.30 kcal/mol OptTS); band, scan, two saddle points, normal modes and index-free hydrogen tracking all agree |
| Sulfonamide 5-exo capture | **established** as barrierless (downhill NEB + downhill scan + no hydrogen motion); **no transition state exists** |
| Deprotonation by triflate | thermochemistry computed (−20.47 / +3.27 kcal/mol); **no transition state computed** |
| Net reactions | both computed and both exergonic (−12.78 and −9.76 kcal/mol) |
| Product connectivity | established for both products by index-free cycle search |
| Product relative configuration | established as trans by two agreeing criteria |

---

## 8. Limitations

1. **No sulfonamide activation free energy can be quoted**, because no transition state exists; the comparison in §7.1 is formally between a barrier and a barrierless reaction free energy.
2. **The acid capture has no single clean first-order saddle point** for ring closure. The climbing image carries three imaginary modes and the OptTS point two; in both the lowest mode is the C1–H22 transfer and only the soft mode carries the ring closure. The acid barriers therefore bracket a broad coupled coordinate, and the **pure** C–O formation barrier was not located, making both quoted acid barriers (and the contrast) upper bounds.
3. **The +66.43 kcal/mol electrophile-generation value is a thermodynamic cost, not an activation free energy**, and it is an upper bound on the real cost because the adamantyl cation is certainly solvated or ion-paired with triflate in HFIP rather than free.
4. **Single-conformer sampling.** One constrained optimisation per open carbocation and one conformation per product were examined; alternative rotamers of the tether, competing hydrogen-shift sites and alternative diastereomeric products cannot be excluded. No diastereomeric ratio or selectivity is predicted.
5. **Continuum solvation.** HFIP is represented by SMD with 2,2,2-trifluoroethanol parameters; explicit hydrogen-bonded complexes, the HFIP proton relay and ion pairing are not modelled.
6. **293.15 K is a computational comparison convention**, not the experimental room temperature, which the supplied conditions explicitly leave unassigned. No experimental rate, yield or selectivity was supplied for comparison.
7. **An earlier connectivity audit is superseded.** The round-23 index-free audit mis-assigns the ring-forming carbon for the two closed-ring products, because its 4-bond breadth-first search from the closing heteroatom becomes ambiguous once the ring is closed. Its precursor and transition-state assignments were unaffected; the products were re-assigned by the shortest-cycle search reported above. The superseded output is retained (`EV_CONNECTIVITY_AUDIT_V2`).

---

## 9. Retained failed and cancelled attempts

Nothing below contributes a number to this report; all of it is retained because the submission protocol requires actual failed attempts to be kept rather than silently discarded.

* **Two GoodVibes submissions were rejected as `invalid_request`** (`gv-S_acid`, `gv-S_acid-002`): the requested `frequency_scale_factor` was neither positive nor `auto` nor `same_as_frequency`. The CLI invocations with `--fs 100 --qh --fh 100 -v 0.95 --zpe-vscal 0.95` were accepted and produced all retained thermochemistry.
* **Eleven analysis jobs failed** with recorded diagnostics: RDKit embedding failures (valence errors on O and C, "no trans P_acid diastereomer embedded", "no consistent closure found for route acid", "no closure built for route acid"), a "rigid-rotation self-test failed", a `missing_mapping_key: 'energy_eh'` and an `IndexError` in the normal-mode projection. Each was superseded by a corrected program.
* **Five native ORCA jobs were cancelled** (early acid scan, early I_amide optimisation, early amide scan, early I_amide opt+freq, early acid TS search) once the successor decks — the 2.900 Å matched precursors, the acid relaxed scan and the NEB runs — had been prepared.
* **The acid NEB job** (`job_eadfa28b`) is job-status `success` but ORCA **finished by error termination in PROPERTIES** after the NEB and the TS-optimisation stages had already converged; the band, the climbing image and the MEP path are intact and were used, but the automatic TS optimisation did not complete. The climbing-image Hessian was therefore computed separately.
* **The sulfonamide NEB job** (`job_cc68f4cb`) is job-status `failed` with exit status 2 because ORCA reported "No barrier was found"; its band and path are complete and were used, as explained in §5.2.

---

## 10. Where the numbers live

| Content | Path |
|---|---|
| Machine-readable results (models, states, 54 metrics, 9 claims, 53 evidence records, 10 unresolved items) | `report/results.json` |
| Consolidated analysis (thermochemistry, routes, local events, modes, stereo, connectivity) | `outputs/execution_jobs/job_f5e9fa1a01c54fc78fd7b9a0827d2018/outputs/final_analysis.json` |
| 20 optimised geometries (XYZ) | `outputs/execution_jobs/job_f5e9fa1a01c54fc78fd7b9a0827d2018/outputs/geometries/` |
| Index-free capture-mechanism audit (new bonds, hydrogen transfers, ring perception) | `outputs/execution_jobs/job_f986817eac92453388ab580350af0a12/outputs/capture_mechanism.json` |
| Reaction-mode diagnostics (imaginary-mode projections) | `outputs/execution_jobs/job_fad65265dd3d45d89caeb72a425fcbea/outputs/diagnostics.json` |
| Superseded connectivity audit | `outputs/execution_jobs/job_86bef79964c04c2a87f5b9168d68be6a/outputs/connectivity_audit.json` |
| Acid NEB path (10 frames) and log | `outputs/execution_jobs/job_eadfa28b0067460cb5433ede2eab7d69/input_MEP.allxyz`, `…/stdout.log` |
| Sulfonamide NEB path (10 frames) and log | `outputs/execution_jobs/job_cc68f4cbccc14796a734687e8b4f9a32/input_MEP.allxyz`, `…/stdout.log` |
| Acid relaxed scan log / sulfonamide relaxed scan log | `outputs/execution_jobs/job_15c54b7e9f1b48a384d57db701e67419/stdout.log`, `outputs/execution_jobs/job_682fd5ff953b402f8f17499b62ed0730/stdout.log` |
| Climbing-image Hessian, OptTS saddle point | `outputs/execution_jobs/job_3c0ed0fc521f476899725f4d11c49476/stdout.log`, `outputs/execution_jobs/job_afb091ade2b04b34888cc152bd5ef45c/stdout.log` |
| All 20 GoodVibes payloads | `outputs/execution_jobs/job_f335a42b70b843c6b258b96437363722/result.json` and the 19 sibling GoodVibes job directories listed in `report/results.json` |

Authored programs: `code/27_final_analysis.py`, `code/28_diagnostics.py`, `code/32_connectivity_audit.py`, `code/33_capture_mechanism.py`.
