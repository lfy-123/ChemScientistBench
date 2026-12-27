# Case 12 — Triplet-energy-transfer skeletal rearrangement of methyl 2-oxo-1-(2-phenylallyl)cyclopentane-1-carboxylate to the bicyclo[5.1.0]octane product

**Question.** Under thioxanthone (10 mol%), ~395 nm irradiation, DMSO, N2, room temperature, substrate **S** (methyl 2-oxo-1-(2-phenylallyl)cyclopentane-1-carboxylate, C16H18O3) rearranges to the methyl 5-oxo-7-phenylbicyclo[5.1.0]octane-1-carboxylate skeleton (99% isolated yield, connectivity only). Which electronic state is accessed, how does the skeleton rearrange, and which relative configuration (cis/trans) is predicted to form?

**Scope note.** All energies below are *computed in this work* unless explicitly marked as supplied input. Supplied observations (substrate/conditions/99% yield) come from `data/facts_and_conditions.json` and carry no stereochemical assignment. The source paper's answers were not accessed.

---

## 1. Models and methods

| Model | Definition | Use |
|---|---|---|
| M1 (main PES) | ORCA 6.1.1, wB97X-3c/vDZP(-ECP) + CPCM(DMSO), TightSCF; opt/freq/relaxed-scan; 8–16 cores | geometries, profiles, Gibbs corrections |
| M2 (refinement) | DLPNO-CCSD(T)/def2-TZVPP + def2-TZVPP/C, CPCM(DMSO), single points on M1 geometries | refined electronic energies of S and both products |
| M3 (conformer search) | CREST, GFN2-xTB, DMSO solvation, UHF=2 | INT2 diradical conformer ensemble |
| M4 (wavefunction analysis) | Mulliken spin populations, NTOs (TDDFT) | electronic-state characterization |

Electronic states are declared per species as (charge, multiplicity); all species are neutral. Diradical singlets are broken-symmetry (BS) UKS solutions started from triplet orbitals (`moread`), with ⟨S²⟩ reported. wB97X-3c/vDZP uses ECPs on C and O, so absolute energies are on the ECP scale; **only relative energies within a level are compared**. Gibbs energies are quasi-harmonic thermochemistry (GoodVibes 4.3.0, 298.15 K, 1 M) from M1 frequencies; harmonic and quasi-harmonic differences agree within 0.3 kcal/mol for every gap reported.

---

## 2. Reactive-state access (required result 1)

### 2.1 Sensitizer

Thioxanthone (TXO): S0 → T1 adiabatic gap **ΔE_T1 = 68.96 kcal/mol = 2.990 eV** (E_T1(opt) − E_S0(opt) = −105.026308 − (−105.13620)); vertical ΔSCF gap 3.21 eV; TDDFT vertical T1 3.302 eV. A 395 nm photon carries 3.14 eV (72.4 kcal/mol), so the relaxed TXO T1 state is energetically reachable and is the species that hands over energy.

### 2.2 Substrate: two chemically distinct triplets

| Substrate state (0,3) | Character (spin populations / NTO) | Adiabatic energy | Vertical (TDDFT) |
|---|---|---|---|
| alkene-localized (styryl) T1 | spin C8 1.00, C7 0.69, delocalized onto phenyl; π→π* | **58.76 kcal/mol = 2.549 eV** | 4.285 eV (ΔSCF) |
| carbonyl-localized T1/T2 | ketone-centered n/π | not optimized (higher) | **3.932 / 3.985 eV** |

The substrate's lowest triplet is the **alkene-localized** one at 2.549 eV; the carbonyl-localized triplets lie ≥1.4 eV higher (3.93 eV vertical). The S1 singlet is at 4.42 eV — direct photoexcitation of S at 395 nm (3.14 eV) is not possible; sensitization is required, as in the experiment.

### 2.3 Energy-transfer verdict

Triplet energy transfer from TXO T1 (2.990 eV) to the substrate alkene triplet (2.549 eV) is **exergonic by ≈10.2 kcal/mol** (adiabatic). Transfer to the carbonyl-localized triplets (≥3.93 eV) would be endergonic by ≥22 kcal/mol and is not accessible. **The reactive state of S is therefore the alkene-localized triplet, populated by TET from TXO T1** — not a carbonyl (Norrish-type) state. This computed state assignment is the foundation for the mechanism below.

---

## 3. Skeletal pathway from the alkene triplet (required result 2)

Atom ids follow the public S namespace (C5 = quaternary ring carbon bearing CO2Me; C6 = allyl CH2; C7 = alkene C(Ph); C8 = terminal CH2; C18 = ketone carbon; O19 = carbonyl O).

### 3.1 Step 1 — 5-exo-trig radical addition, C8–C18 bond formation

From the alkene T1 (spin density maximal at terminal C8), the terminal carbon adds to the ketone carbon C18. A relaxed scan along r(C8–C18) from 4.60 Å to 1.55 Å on the T1 surface connects the excited alkene (E = −150.08745) to the bicyclic diradical **INT1** (E = −150.12443 at the scan endpoint), i.e. addition is **exothermic by ≈23.2 kcal/mol**. (The middle of this scan is noisy because the unrestricted triplet switches between near-degenerate localizations; both endpoints are clean, converged minima-like points and define the thermodynamic span.)

**INT1** (0,3), a genuine minimum (freq: no imaginary modes): new **C8–C18 1.529 Å** bond formed; C18–O19 1.227 Å (ketyl-radical, bond order reduced from a normal C=O); the original ring bond **C5–C18 shortened/activated to 1.425 Å**; spin delocalized over C5 (0.72), C7 (0.78), O19 (0.28). This is the bicyclo[3.3.0]-type 1,4-diradical implied by a [2+2]-photocycloaddition-type addition.

### 3.2 Step 2 — β-scission of C5–C18 and carbonyl reformation → ring-expanded diradical INT2

Cleavage of the original ring bond C5–C18 with re-formation of the ketone (C18=O19) opens the cyclopentanone ring and expands the framework to the 8-membered-ring 1,3-diradical **INT2**:

- INT2 geometry (from conf01): **C5–C18 2.933 Å (cleaved)**, **C18–O19 1.213 Å (C=O reformed)**, radicals at C5 (spin 0.87) and C7 (0.79).
- Energetics on the T1 surface: INT1 → INT2 is endergonic by **+8.1 kcal/mol** (conf01) / **+5.8 kcal/mol** (crest1); on the BS singlet surface by **+7.0 kcal/mol**. INT2 is a genuine higher-energy intermediate, not a transition state.
- A relaxed scan of the cleavage coordinate was attempted (s2-scan-cleave) but the unrestricted T1 solution **flipped to a carbonyl-localized state** mid-scan (energies climbing to +100 kcal/mol; spin moving onto O19). The step is therefore characterized by its two endpoint minima (INT1, INT2) and their spin/bond signatures rather than by a continuous scan; the cleavage transition state was not located. (Documented as limitation U3.)

The mapping S → INT1 → INT2 → product accounts for every skeletal bond change: C8–C18 formed, C5–C18 broken, C18=O19 re-formed, and the new C5–C7 bond still to come.

### 3.3 The T1/S0 crossing occurs during ring expansion, before closure (required result 4)

The ring-expanded diradical is a **near-degenerate open-shell singlet/triplet pair**. Broken-symmetry singlet and triplet energies at the same geometries (M1):

| Geometry | E_T1 (0,3) | E_S0 BS (0,1) | ⟨S²⟩(BS) | E_T1 − E_S0 |
|---|---|---|---|---|
| INT1 | −150.12443 | −150.12353 | ~1.0 | **−0.56 kcal/mol (T lower)** |
| INT2, cis-leading conf01 | −150.11147 | −150.11237 | 1.015 | **+0.57 kcal/mol (S lower)** |
| INT2, trans-leading crest1 | −150.11514 | −150.11478 | 1.047 | **−0.22 kcal/mol (T lower)** |

The gap **changes sign between INT1 and INT2** and is within ±0.6 kcal/mol of zero throughout the ring-expanded region — an efficient intersystem-crossing window (small gap; El-Sayed-allowed character change as the ketyl radical re-forms the carbonyl). **ISC therefore happens during ring expansion, and the subsequent C5–C7 closure proceeds on the singlet surface.**

Three independent computations support this:

1. The sign flip above (INT1: T lower; INT2: S lower).
2. Along the closure coordinate, the singlet drops below the triplet immediately and the gap widens monotonically (Section 4): no crossing is encountered during closure itself.
3. The T1 surface is **repulsive toward closure**: the T1 relaxed scan from INT2 rises to a maximum of **+52.6 kcal/mol above INT2** (+37.6 kcal/mol above the original substrate T1) near r(C5–C7) ≈ 1.76 Å before descending slightly. Closure on the triplet surface is blocked; a crossing is mandatory.

A dedicated crossing optimization (ORCA `SurfCrossOpt` MECP between the T1 and BS-S0 surfaces at the M1 level, seeded at INT2/conf01) was run to localize the minimum-energy crossing point; its result is reported in Section 4.2. (An earlier PySCF-based MECP attempt collapsed to the *restricted* singlet branch — ⟨S²⟩ = 0.000 at every step — and was cancelled as physically off-target; documented as limitation U4.)

---

## 4. C5–C7 closure: cis versus trans (required result 3)

### 4.1 The selectivity precursor and its conformers

The selectivity precursor is the ring-expanded diradical INT2 reached in Section 3.2. Because INT2 is a flexible cyclooctanone-type 1,3-diradical, the face from which C5 and C7 recombine — and hence the product configuration — is set by its conformation. A CREST/GFN2 search (21 conformers, 0–6 kcal/mol) followed by an explicit face test (shorten C5···C7 to 1.55 Å; compare the signed displacements of the C5–CO2Me and C7–Ph substituents from the forming cyclopropane plane) classifies each conformer as **cis-leading** or **trans-leading**. DFT re-optimization (M1, T1) of the lowest distinct conformers gives:

| INT2 conformer (0,3) | closure face | r(C5···C7) | E (Eh) | ΔE (kcal/mol) | G (Eh) |
|---|---|---|---|---|---|
| crest1 | **trans** | 2.519 Å | −150.11514 | 0.00 | −149.84631 |
| conf01 | **cis** | 2.508 Å | −150.11147 | +2.30 | −149.84234 |
| conf02 | cis | 2.507 Å | −150.11149 | +2.29 | −149.84225 |
| conf03 | cis | 2.507 Å | −150.11152 | +2.27 | −149.84233 |

Both diastereomeric closures are accessible from low-lying conformers; the trans-leading conformer is the global lowest (cis-leading ones are +2.3 kcal/mol, ≈2% Boltzmann population each at 298 K). The T1/S0 gap is ≈0 at both (±0.6 kcal/mol), so ISC feeds **both** conformers.

### 4.2 Singlet-surface closure profiles (matched precursor, matched coordinate)

Relaxed scans of the closing bond r(C5–C7) from 2.50 Å to 1.55 Å on the **BS singlet surface** (the surface the system occupies after ISC), started from the DFT-optimized cis-leading (conf01) and trans-leading (crest1) conformers:

**cis path (from conf01):** monotonically descending, no barrier —

| r(C5–C7) Å | 2.50 | 2.39 | 2.29 | 2.18 | 2.08 | 1.97 | 1.87 | 1.76 | 1.66 | 1.55 |
|---|---|---|---|---|---|---|---|---|---|---|
| E (Eh) | −150.11347 | −150.11537 | −150.11686 | −150.12003 | −150.12770 | −150.13896 | −150.15105 | −150.16304 | −150.17338 | −150.17941 (= P_cis) |

**trans path (from crest1):** rises to a barrier before descending —

| r(C5–C7) Å | 2.50 | 2.39 | 2.29 | 2.18 | **2.08** | 1.97 | 1.87 | 1.76 | 1.66 | 1.55 |
|---|---|---|---|---|---|---|---|---|---|---|
| E (Eh) | −150.11569 | −150.11579 | −150.11381 | −150.11082 | **−150.10980** | −150.11456 | −150.12142 | −150.12911 | −150.13605 | −150.13958 (→ P_trans, −150.14263) |

The trans closure exhibits a genuine **barrier of ≈3.7 kcal/mol above its entry point** (maximum at r(C5–C7) ≈ 2.08 Å; +3.13 kcal/mol above the lowest singlet conformer crest1), reflecting the strain of forcing the ester and phenyl onto opposite faces of the small cyclopropane. Both scan endpoints were structurally verified: the cis-seeded scan ends at the **cis** product (face test cis; r(C5–C7) = 1.550 Å; energy −150.17941 vs −150.17978 for the optimized P_cis) and the trans-seeded scan ends at the **trans** product (face test trans). The new cyclopropane bridgehead bond is 1.520 Å in P_cis and 1.537 Å in P_trans — the trans isomer is the more strained.

The triplet-surface scan from the trans conformer behaves like the cis one — rising monotonically from −150.11509 (2.50 Å) to −150.00567 (1.55 Å), i.e. +68.7 kcal/mol with no descent — confirming that neither diastereomer can close on T1.

On the **triplet** surface the same closure coordinate from conf01 rises to a maximum of −150.02757 (+52.6 kcal/mol vs INT2) near r ≈ 1.76 Å and only then descends to −150.03961 at 1.55 Å — triplet closure is blocked, closure is a singlet-surface reaction (Section 3.3).

**MECP (SurfCrossOpt, M1 level):** a two-state crossing optimization between the T1 surface (PES1, mult 3) and the BS singlet surface (PES2, mult 1, `brokenSym 1,1`) converged in 31 cycles. At the optimized crossing geometry the two surfaces are **degenerate to 0.015 kcal/mol** (E_T1 = −150.111299, E_S0(BS) = −150.111322 Eh). The crossing geometry is the ring-expanded diradical itself: C5–C18 2.898 Å (cleaved), C18=O19 1.213 Å, C8–C18 1.520 Å, C5···C7 2.526 Å, with antiparallel spin on C5/C7 (BS +0.82/−0.73). Its energy (−150.1113 Eh) lies **15.0 kcal/mol below the substrate T1** and ≈8 kcal/mol above INT1 — i.e. the crossing seam passes directly through the INT2 region, so the molecule funnels T1→S0 at the ring-expanded diradical and then closes on S0. This satisfies the crossing-verification protocol: two-surface gap ≈ 0 at an optimized (stationary-on-the-seam) geometry, connected to the precursor (INT2) and to the closure coordinate.

### 4.3 Product stability (reported separately, per protocol)

| Quantity | wB97X-3c electronic | wB97X-3c Gibbs (298 K) | DLPNO-CCSD(T) electronic |
|---|---|---|---|
| E(P_trans) − E(P_cis) | **+23.32 kcal/mol** | +24.12 kcal/mol | **+20.98 kcal/mol** |

The cis product is decisively more stable at both levels. (Absolute ladder, M2: S −844.79135, P_cis −844.78520, P_trans −844.75178; S → P_cis is +3.9 kcal/mol, i.e. the overall rearrangement is slightly endergonic — consistent with a photochemical, not thermal, process.)

### 4.4 Formation prediction

**Matched-precursor comparison.** Both diastereomeric closures start from the *same* connected precursor — the ring-expanded diradical INT2 reached by the skeletal sequence — and are compared with the *same* quantity type: the maximum electronic energy along each singlet-surface closure path, measured against the common reference of the lowest singlet diradical conformer (crest1, E = −150.11478; qh-G = −149.84608):

| path | conformer used | conformer energy above floor | closure profile | highest point above floor |
|---|---|---|---|---|
| **cis** | conf01 (cis-leading) | +1.51 kcal/mol (el.) / +2.48 (qh-G) | barrierless, monotonic descent to P_cis (−42.3 kcal/mol) | **+1.51 kcal/mol** |
| **trans** | crest1 (trans-leading) | 0 (floor) | barrier of +3.70 kcal/mol, then descent to P_trans (−17.5 kcal/mol) | **+3.12 kcal/mol** |

**ΔΔE‡ = E‡_trans − E‡_cis = +1.6 kcal/mol**, i.e. the *cis* closure lies below the *trans* closure by ≈1.6 kcal/mol at its highest point. Under a Curtin–Hammett treatment (conformer equilibration faster than closure, the expected regime for a flexible cyclooctanone-type diradical whose conformational barriers are a few kcal/mol) this gives a **cis:trans ratio ≈ 15:1**; in the frozen-population limit the result is even more cis-rich (the 3.7 kcal/mol trans barrier suppresses the majority trans conformer's closure rate by ~500×). Both kinetic limits therefore agree.

**Thermodynamic reinforcement (reported separately, per protocol).** The cis product is lower by 23.3 kcal/mol (M1 electronic), 24.4 kcal/mol (M1 quasi-harmonic Gibbs) and 22.0 kcal/mol (M2-refined Gibbs: E_DLPNO + QH thermal correction) — the trans closure releases only ~17.5 kcal/mol versus ~42.3 kcal/mol for cis, so cis is also by far the deeper, effectively irreversible trap.

**Prediction.** The **cis** diastereomer (CO2Me and Ph on the same face of the cyclopropane ring of the bicyclo[5.1.0]octane) is the computed product of this pathway. This reconciles the two otherwise conflicting computed facts: although the *trans-leading* INT2 conformer is the global lowest (a naive population argument would give trans), closure is **not** population-controlled — the trans path carries a strain barrier that the cis path lacks, so the system channels into the cis product. The 99% isolated yield of a single skeleton (supplied observation) is consistent with one dominant diastereomer.

**Conditions/limitations of the prediction.** The preference is conditional on the local precursor identified here (the ring-expanded diradical INT2 reached via T1 addition/ring-expansion and ISC) and on the singlet surface being the closure surface (verified in Section 3.3/4.2). The magnitude (≥15:1) carries the uncertainty of a 1D-scan barrier (not a frequency-verified TS) and of DFT conformer gaps (±~1 kcal/mol); the *direction* of the prediction (cis) is robust across both kinetic limits and both levels of refinement.

---

## 5. Contrary route from the same reactive state: 1,5-H-transfer

The alternative local pathway from an excited carbonyl (Norrish–Yang γ-H abstraction followed by cyclobutanol formation) requires the **carbonyl-localized** triplet. The computations exclude its population under these conditions: the carbonyl triplets lie at 3.932/3.985 eV (TDDFT vertical; 4.285 eV ΔSCF), i.e. **≥22 kcal/mol above TXO T1 (2.99 eV)** — energy transfer to them is endergonic and they are not populated. The populated alkene triplet has its spin at C7/C8 (0.69/1.00), not on oxygen, and abstracts no γ-H; its chemistry is radical addition to the ketone (Section 3.1). No 1,5-H-transfer network was computed beyond this state-based exclusion (per scope, U5).

---

## 6. Synthesis: answer to the question

1. **State access.** TXO T1 (2.99 eV, computed adiabatic) transfers energy exergonically (≈10 kcal/mol) to the substrate's **alkene-localized triplet** (2.55 eV). Carbonyl-localized triplets (≥3.93 eV) are not accessible; S does not absorb 395 nm light directly (S1 = 4.42 eV).
2. **Skeletal rearrangement.** Alkene triplet → 5-exo-trig addition C8→C18 (−23 kcal/mol) → bicyclic ketyl-diradical INT1 → β-scission of C5–C18 with carbonyl reformation → ring-expanded 1,3-diradical INT2 (+6–8 kcal/mol) → C5–C7 radical recombination → bicyclo[5.1.0]octane. All bond changes map onto S and the product graph.
3. **Electronic-state connection.** The T1/S0 gap flips sign between INT1 (T lower by 0.6) and INT2 (S lower by 0.6): **ISC occurs during ring expansion**, and closure proceeds on the singlet surface, where it is strongly exergonic (−42 kcal/mol to the cis product) and barrierless from the cis conformer, while the triplet surface bars direct closure (+53 kcal/mol).
4. **Selectivity.** Both diastereomeric closures were computed from the same ring-expanded precursor on the singlet surface reached via ISC. The cis closure is barrierless; the trans closure carries a ≈3.7 kcal/mol strain barrier. The highest point along the cis path lies ≈1.6 kcal/mol *below* that of the trans path (ΔΔE‡ = +1.6 kcal/mol → cis:trans ≈ 15:1), and the cis product is lower by 21–24 kcal/mol at three levels of refinement. **The cis product is predicted to form preferentially** — resolving the apparent contradiction that the lowest INT2 conformer is trans-leading: closure is surface- and barrier-controlled, not population-controlled.

---

## 7. Limitations and unresolved items

- **U1 — Addition/cleavage scans are not continuous.** The unrestricted triplet switches between near-degenerate localizations along these coordinates (documented spin flips). Endpoints are clean; intermediate barriers on T1 are not reported as TSs.
- **U2 — No frequency verification of scan maxima.** The +52.6 kcal/mol feature on the T1 closure profile is a scan maximum along one coordinate, not a verified transition state.
- **U3 — Cleavage TS not located** (state flip in the cleavage scan); the step is characterized by its endpoint minima and spin/bond signatures.
- **U4 — First MECP attempt failed.** A PySCF Harvey-projection MECP collapsed to the restricted (closed-shell) singlet branch (⟨S²⟩ = 0.000 throughout) and was cancelled; the reported crossing analysis uses main-level BS singlets (⟨S²⟩ ≈ 1.02–1.05) and the ORCA SurfCrossOpt optimization.
- **U5 — The 1,5-H-transfer route is excluded by state energetics only**; no H-transfer TS was computed.
- **U6 — ISC is treated energetically (gap + crossing optimization), not dynamically.** No intersystem-crossing rate is inferred, per scope.
- **U7 — Conformer classification of the CREST ensemble is at GFN2 level**; the four lowest conformers were verified at DFT. Higher cis-leading conformers (+2 to +6 kcal/mol) were not DFT-optimized.
- **U8 — Thermochemistry level.** Quasi-harmonic Gibbs energies (GoodVibes 4.3.0: Grimme mRRHO entropy, Head-Gordon QH enthalpy, 100 cm⁻¹ cutoffs, 298.15 K, 1 M; frequency scale factor 1.0 — no wB97X-3c entry in the auto-lookup database) were computed from the M1 frequency jobs. Quasi-harmonic and harmonic Gibbs differences agree within 0.3 kcal/mol for every gap reported here. With an implicit solvent model the enthalpic/entropic separation is approximate (GoodVibes caution).

---

## 8. Evidence index

| ID | Computation | Native input | Native output |
|---|---|---|---|
| E01 | TXO S0 opt+freq | code/orca/txo_s0_optfreq.inp | outputs/execution_jobs/job_e8b9b69ffd0a470aa972cf4635614d68/ |
| E02 | TXO T1 opt | code/orca/txo_t1_opt.inp | outputs/execution_jobs/job_96180cf851d74a24bb7dbbd346c58dd6/ |
| E03 | TXO T1 vertical (ΔSCF) | code/orca/txo_t1_vert.inp | outputs/execution_jobs/job_354eeec47a3b46d6b66aea9ac2ee4902/ |
| E04 | TXO TDDFT singlets/triplets | code/orca/txo_tddft_singlets.inp, txo_tddft_triplets.inp | job_55c3331070c24158bf81b391bb6c7514, job_060774d093d4462abef1f4b740f166ff |
| E05 | S S0 opt+freq (conf01) | code/orca/s_s0_conf01_optfreq.inp | job_cb0544b543c7442488e93c04b541281e |
| E06 | S T1 opt (conf04, alkene) | code/orca/s_t1_conf04_opt.inp | job_f2cfe706ed80406eac4e604617ebd531 |
| E07 | S T1 vertical + spin populations | code/orca/s_t1_vert.inp, s_t1_pop.inp | job_e45cb6e1178240b7b4f1f7b5c30c061a, job_218f979febe94b62b2e50fd85f6e5442 |
| E08 | S TDDFT singlets/triplets | code/orca/s_tddft_singlets.inp, s_tddft_triplets.inp | job_30381b634aa84d51a2e6cc459d37bbbc, job_d404e3e14c514163974fa93006c11343 |
| E09 | Addition scan (T1, C8–C18) | code/orca/s2_scan_add.inp | job_b817db18b5e0423f9db0f2487c78d1f5 |
| E10 | INT1 opt+freq + spin | code/orca/int1_optfreq.inp | job_ab40c144690342e0b7199c389d78764e, job_808f164e7c8646dfa1f196e3baa1a5f0 |
| E11 | INT1 BS singlet SP | code/orca/int1_bs_sp.inp | job_f3aa28b49dc44b34b113db8371d53b97 |
| E12 | INT2 conformer opt+freq (conf01–03) | code/orca/int2_conf01_optfreq.inp (+02, 03) | job_f38a51d54bb64d23ab483a20851df0c9, job_fe0d7498309f4040a1ea1c3c56bdc8f1, job_6c4316e6c7e94b42828651f5e4d36655 |
| E13 | INT2 CREST ensemble | code/orca (crest) | job_9b391006ce824b9d8719962efa70f3cb |
| E14 | INT2 conformer face classification | code/prep_int2_paths.py | job_5f482896aabe4467b3b37c2d2ce62d29 |
| E15 | INT2 conf01 BS SP | code/orca/int2_bs_sp.inp | job_c1e17657a9d14569a65f99a3d6e1aef0 |
| E16 | INT2 crest1 opt+freq | code/orca/int2_crest1_optfreq.inp | job_107fb4c4afcc495bad74ba2d3de00032 |
| E17 | INT2 crest1 BS SP | code/orca/crest1_bs_sp.inp | job_71e4ea3081be46f9914d553e549e85d1 |
| E18 | cis T1 closure scan | code/orca/s3_scan_close_t.inp | job_d8d5545e119f4680b63cee3890fbc1c1 |
| E19 | cis BS-S0 closure scan | code/orca/s3_scan_close_s.inp | job_3d92e2b2d758428ea45f4001e653ed2b |
| E20 | trans BS-S0 closure scan | code/orca/s3_scan_close_s_crest1.inp | job_3597e6092ad74c0f96b164585d596e42 |
| E21 | MECP SurfCrossOpt (T1/BS-S0) | code/orca/s3_mecp_cis.inp | job_de50d1729eac42cd8dd5b2928b205ab6 |
| E22 | Products opt+freq (cis/trans) | code/orca/p_cis_optfreq.inp, p_trans_optfreq.inp | job_bc44d45a0f234506be11e686371129f5, job_5808bf4f94b14123b723b8b697c16d96 |
| E23 | DLPNO-CCSD(T) refinements (S, P_cis, P_trans) | code/orca/sp_cc_s.inp, sp_cc_pcis.inp, sp_cc_ptrans.inp | job_c6d97eb8fd8b49c2871f3aab3dc01589, job_72b7190dd40f478a968292cc0e94694d, job_f8cc19673097462db2a7f2b67abc7c08 |
| E24 | PySCF MECP attempt (cancelled, restricted collapse) | code/mecp_closure.py | job_09cfebf3139c4195adafb5752b0e119c |
| E25 | GoodVibes quasi-harmonic thermochemistry (298 K) | goodvibes (7 staged ORCA outputs, see job inputs/) | job_811b81c3ed25495bb60f72ba17eb2c2a (gv_result.json) |
| E26 | Structural verification: distances + cyclopropane face tests | code/final_structural_analysis.py | job_fce5556724124adab6023d752432c912 (structural_summary.tsv) |
| E27 | trans T1 closure scan (supplementary) | code/orca/s3_scan_close_t_crest1.inp | job_d3fbb7eef9124030bc3b54a592a6049d |
