# Case 13: Local N–C vs O–C bond formation between quinoxalin-2(1H)-one and methyl phenyldiazoacetate–derived carbene (DCM, 467 nm, no photocatalyst)

## 1. Direct answer

**Common local precursor (R0).** The two reactants start separated at 1 M each:
- quinoxalin-2(1H)-one **A** as the lactam (H on N1), closed-shell S0;
- the **singlet carbene** :C(Ph)CO2Me, which forms from B by photochemical N2 loss. That step is upstream and was not modelled.

The total composition is C17H14N2O3, charge 0, multiplicity 1. Every state in both channels has this composition and electronic state. Three checks support the choice:
- The carbene ground state is the singlet: triplet − singlet ΔG = +1.35 kcal/mol at DLPNO-CCSD(T).
- The lactam is more stable than the lactim by 5.03 kcal/mol.
- The A···carbene encounter complex PRC_O lies at +5.04 kcal/mol in G (ΔE −8.91). Separated R0 is therefore the lowest common Gibbs reference.

**Barriers on R0.** Gibbs energies at 298.15 K, 1 M, SMD(DCM), in kcal/mol. Columns are B97-3c / wB97X-D4 / DLPNO-CCSD(T); DLPNO is the best estimate.

| Channel (model) | Rate-limiting TS | ΔG‡ | ΔE‡ (DLPNO) |
|---|---|---|---|
| N, model L: N1–H → C proton transfer, ion-pair collapse to P_N | TS_PTN (−1467 cm⁻¹) | 6.26 / 9.30 / **9.67** | +0.83 |
| O, model L: C···O2 association → O-ylide YL → 1,4-H shift to P_O | TS_O1S (−72 cm⁻¹) | 9.19 / 9.04 / **10.03** | −2.51 |
| O, model T: lactim O–H → C proton transfer, collapse to P_O | TS_PTO_rot (−824 cm⁻¹) | 6.96 / 8.07 / **7.96** (TS_PTO 6.58 / 8.09 / 8.05) | −1.49 |
| N, alternative: direct C–N1 attack → N-ylide YN (dead end) | TS_N1S (−294 cm⁻¹) | 14.03 / 14.63 / 12.57 | −1.00 |

**Barrier difference.** The subtraction order is **ΔΔG‡(O−N) = ΔG‡(O channel) − ΔG‡(N channel)**, both on R0. A positive value favours N.

- **Model L** (lactam-only precursor), DLPNO: ΔΔG‡ = 10.03 − 9.67 = **+0.36 kcal/mol**.
  - wB97X-D4: −0.26. B97-3c: +2.93.
  - DLPNO with the Wigner tunnelling estimate: +1.03.
  - The result is a **marginal local preference for N–C bond formation (P_N)**, within method uncertainty.
- **Model T** (lactam ⇌ lactim in fast equilibrium), DLPNO: ΔΔG‡ = 7.96 − 9.67 = **−1.71 kcal/mol**, favouring O.
  - With Wigner: −1.34. Boltzmann-effective: −2.09.

The local site competition is therefore **near-degenerate** (|ΔΔG‡| ≤ 2 kcal/mol at the correlated levels). Its sign depends on the precursor/tautomer assumption and on the method. The prediction I make is: **N on the defined lactam reference R0, but not robustly.**

**Product identity and stability.** P_N is more stable than P_O by **ΔG = 5.30 kcal/mol** (DLPNO; wB97X-D4 6.09, B97-3c 7.24), defined as G(P_O) − G(P_N). Both products are minima with zero imaginary frequencies. Both form strongly exergonically from R0: −57.92 (P_N) and −52.62 (P_O) kcal/mol at DLPNO.

## 2. Methods

**Software.** ORCA 6.1.1 native jobs. All parsing and derived arithmetic ran as managed Python jobs (runtime `core`).

**Geometries, frequencies, TSs, IRCs and scans.** B97-3c with SMD(dichloromethane), DefGrid3 and TightSCF. Singlets use RKS. Doublets and the triplet use UKS:
- CARB_t ⟨S²⟩ = 2.02.
- R• ⟨S²⟩ = 0.76; Q• ⟨S²⟩ = 0.76.

**Single points on the B97-3c geometries.**
- wB97X-D4/def2-TZVP with RIJCOSX and SMD(DCM).
- DLPNO-CCSD(T)/def2-TZVP, NormalPNO, SMD(DCM), maxcore 3000 MB × 4 cores, 24 GB. The largest T1 diagnostic is 0.0189 (CARB_t); all others are ≤ 0.0152.

**Thermochemistry.**
- G = E(level) + Gcorr(B97-3c) at 298.15 K, using ORCA's quasi-RRHO (Grimme entropy interpolation, 100 cm⁻¹).
- Standard-state correction from 1 atm to 1 M: +1.894 kcal/mol per species (RT ln 24.46).
- Unit conversion: 1 Eh = 627.5094740631 kcal/mol; RT = 0.5925 kcal/mol.
- E is the electronic energy including SMD. H = E + Hcorr.
- Every reference is a sum over the listed components, each at 1 M.

**Worked example (TS_PTN, DLPNO).**
- G_CC(TS_PTN) = −989.404771458 Eh.
- G_CC(A) + G_CC(CARB_s) = −492.271124900 − 497.152082771 = −989.423207671 Eh.
- Difference: 0.018436212 Eh × 627.5095 = 11.569 kcal/mol.
- Standard-state correction, 1 species − 2 species: −1.894 kcal/mol.
- Result: **ΔG‡ = 9.67 kcal/mol**.

**Stoichiometry.** A (C8H6N2O) + B (C9H8N2O2) → N2 + carbene (C9H8O2). Then A + carbene → P_N or P_O (C17H14N2O3). N2 loss is upstream of R0 and is not included in any barrier.

**Atom mapping (0-based).**
- P_N order: carbene C 4, N1 11, C2 12, O2 13, transferring H 25.
- P_O order: carbene C 4, O2 11, C2 12, N1 21, H 25.

**Simplifications.**
- Implicit solvent only.
- A single TS conformer per channel, except the two lactim proton-transfer conformers.
- DLPNO energies on DFT geometries.
- The stereocentre is treated as a single enantiomer.

## 3. Action sequence and key results

1. **Build and optimise the separated species**, Opt+Freq at B97-3c/SMD: A, A_lactim, CARB_s, CARB_t, P_N, P_O, the R⁺/Q⁻ ions and the R•/Q• radicals.
   - All minima have 0 imaginary frequencies.
   - Gas-phase TS searches and concerted-insertion guesses failed earlier (decks in `code/decks_s1`, `code/decks_s2`). Those failures led to the solvated stepwise models.

2. **N channel.**
   - **TS_PTN** has one imaginary mode at −1466.9 cm⁻¹. Its normal mode is H25 transfer, with dr(N1–H) +1.01 and dr(C–H) −1.02. Geometry: N1–H 1.307 Å, C–H 1.410 Å.
   - **IRC from TS_PTN:**
     - one end is an N1–H···C complex (ΔE −5.74 kcal/mol vs R0);
     - the other end is a contact ion pair, PhCH⁺CO2Me/quinoxalinone anion, with C–H 1.125, N1···H 1.698 and C···N1 2.819 Å (ΔE −8.10).
   - The **ion pair collapses to P_N**:
     - An unconstrained optimisation ends at C–N1 1.456 Å (ΔE −40.0).
     - A relaxed C–N1 scan from 2.80 Å gave −20.27, −21.50 and −24.03 kcal/mol vs R0 at 2.80, 2.61 and 2.43 Å. That is monotonic descent, but only 3 of 8 points completed (see §5).
   - **BS-UKS check:** at TS_PTN and the ion pair, BS-UKS gives the RKS energy within 0.006 kcal/mol, with ⟨S²⟩ ≈ 0. The closed-shell description is stable.
   - **Direct C–N1 attack** goes through TS_N1S at 12.57 kcal/mol (IRC verified) to the N-ylide **YN** (ΔG −1.33).
     - A relaxed 1,2-H shift scan from YN to P_N has its maximum 23.3 kcal/mol above YN (+11.07 vs R0 in E).
     - Re-dissociation from YN costs only about 12 kcal/mol (C–N scan).
     - YN is therefore a non-productive dead end.
   - A rotated TS_PTN guess relaxed to an H-bonded complex (−55.6 cm⁻¹), not to a second proton-transfer TS.

3. **O channel, lactam (model L).**
   - **TS_O1S:** −72.4 cm⁻¹; C···O2 2.566 Å. The IRC connects a C···O 3.07 Å complex to the ylide side (C–O 1.42 Å).
   - The relaxed C–O2 scan has its maximum at 2.50 Å, −3.36 kcal/mol vs R0 in E, and descends monotonically to **YL** (ΔG −13.92).
   - **TS_O2S** is the 1,4-H shift from N1–H to C (−1239 cm⁻¹). The IRC runs from YL to P_O. It lies only 0.82 kcal/mol above YL, whereas returning over TS_O1S costs 23.95.
   - The O association step is therefore irreversible and selectivity-determining. Its barrier is entropic: ΔE‡ = −2.51 kcal/mol, but ΔG‡ = +10.03.

4. **O channel, lactim (model T).**
   - TS_PTO (−986 cm⁻¹) and TS_PTO_rot (−824 cm⁻¹) both transfer the O–H proton to the carbene.
   - The IRC from TS_PTO ends in an O-side ion pair (C···O 2.74 Å).
   - That ion pair collapses toward P_O:
     - an unconstrained optimisation reaches C–O 1.443 Å;
     - the partial relaxed scan gives −25.81, −27.15, −28.60 and −30.30 kcal/mol at 2.70, 2.52, 2.34 and 2.16 Å (4 of 8 points).

5. **Alternative electronic and charge-separated limits.**
   - Separated ions R⁺ + Q⁻: +8.57 kcal/mol (wB97X-D4).
   - Separated radicals R• + Q•: −9.78 kcal/mol (wB97X-D4). These are reachable only through an H-atom-transfer/triplet manifold that I did not resolve. The triplet radical-pair optimisation failed (RP3: SCF failure; RP3b: did not converge).

6. **High-level single points and derived metrics.**
   - The DLPNO and wB97X-D4 single points shift TS_PTN up by about 3 kcal/mol relative to B97-3c. That shift is why ΔΔG‡ in model L moves from +2.93 to +0.36.
   - Wigner factors: κ(TS_PTN) = 3.09 and κ(TS_O1S) = 1.005, which shifts ΔΔG‡ by +0.67.

**Interpreting the near-degeneracy.**
- In electronic energy the O association is favoured: ΔΔE‡ = −3.34 kcal/mol at DLPNO.
- In Gibbs energy the tight proton-transfer TS_PTN loses less entropy than the loose association TS_O1S, which reverses the sign.
- B97-3c over-stabilises the proton-transfer TS.
- So the N preference rests on an entropy term from a soft-mode TS, and that term is sensitive to the quasi-RRHO and solvation treatment.

## 4. What the local comparison establishes, and what it does not

**Established.** On the closed-shell singlet surface from R0:
- Both C–N and C–O formation have low, comparable barriers of 8–10 kcal/mol.
- The N product forms by N–H insertion, i.e. proton transfer then ion-pair collapse. It does not form by ylide formation at N, because the N-ylide is a dead end.
- The O product forms through an irreversible O-ylide, or through lactim proton transfer.
- P_N is thermodynamically preferred by more than 5 kcal/mol.
- The local site preference is near-degenerate. It is N under the lactam-only precursor at the DLPNO and B97-3c levels; it is O at wB97X-D4 and under the tautomer pre-equilibrium model.

**Assumption dependence.** The sign of ΔΔG‡ depends on three assumptions:
1. that the lactim tautomer is not populated before carbene capture;
2. that the carbene reacts as the singlet;
3. the electronic-structure level.

**Not established.**
- Upstream photochemical carbene generation and its rate.
- A complete spin network: triplet carbene, intersystem crossing, radical pairs.
- Whole-reaction selectivity, product ratios, populations or yield. Diffusion and encounter control, excess B (2.5 equiv), air, carbene side reactions and P_O → P_N interconversion were not modelled.

Local rate-constant ratios (model L, DLPNO: k_O/k_N = 0.54) are not product ratios. No experimental product identity or yield was supplied, and none is inferred here.

## 5. Failed or incomplete attempts (retained)

- **TS_PTN optimisation** ended with an SCF error at cycle 72, at the gradient threshold. Its Hessian has one correct imaginary mode and its IRC converged, so I used it. The OptTS restart TS_PTN2 (job_17b87d04…) oscillated and was cancelled.
- **Triplet radical pair:** RP3 failed at the SCF; RP3b terminated after 161 frames without converging.
- **DLPNO first attempts at 16 GB** were killed by the memory limit. They were rerun at 24 GB as the CC2_* decks, which are the values used.
- **SCAN_YN_CH** crashed at step 3. It was restarted from the step-3 geometry as SCAN_YN_CH2.
- **Ion-pair collapse scans** SCAN_IPN (job_ece7f531…) and SCAN_IPO (job_6ff1f134…) stopped when the host went down. They are partial at 3 of 8 and 4 of 8 points and were not resubmitted.
- **TS_PTN_rot distances** quoted in my working notes were measured with an ad-hoc shell tool and are informational only. The reported distances come from the managed analyses `research/final_energetics_v4.json` and `research/path_analysis.json`.

## 6. Output paths

- **Results:** `report/results.json`, which holds the models, states, metrics, claims, evidence with job paths, and unresolved items.
- **Geometries:** `outputs/geoms/*_smd.xyz`, plus IPN_ircB, IPO_ircB, IP_N_end, IP_O_end, YN_smd, TS_PTN_rot_end and RP3b_last.
- **Managed analyses:**
  - `research/final_energetics_v4.json` (job_208489f1…)
  - `research/derived_metrics.json` (job_721d7f6c…)
  - `research/path_analysis.json` (job_0d548a9d…)
  - `research/scan_profiles.json` and `research/scan_profiles_v2.json` (job_0abf784c…, job_fbb80965…)
  - `research/bs_check.json` (job_819074c7…)
- **Native inputs and outputs:** `outputs/execution_jobs/<job_id>/`, with decks also in `code/decks_*`. The job index is in `research/evidence_table.json`.
