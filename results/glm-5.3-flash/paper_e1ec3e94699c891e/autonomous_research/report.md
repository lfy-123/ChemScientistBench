# Molecular account of the luminescence and light-induced ROS-related behavior of YBL-OH, YBL and YOL

## 1. Direct answer

YBL-OH, YBL and YOL share one identical conjugated chromophore — a D–π–A⁺ chain in which a
neutral diphenylamino donor (D) is connected through a 4-(diphenylamino)phenyl–thiophene–vinylene
segment to a cationic heteroaromatic acceptor end (quinolinium for YBL-OH/YBL, pyridinium for YOL).
The calculations performed here show:

1. **Similarities are inherited from the shared chromophore.** YBL-OH and YBL have essentially
   *identical* computed excited-state ladders (S1 = 1.997 vs 1.996 eV; brightest state ≈ 3.22 eV;
   Koopmans HOMO–LUMO gap 2.284 vs 2.285 eV; HOMO ≈ −5.21 eV, LUMO ≈ −2.93 eV; dipole ≈ 21.9 vs
   24.3 D). The terminal-group difference (–(CH₂)₈OH vs –(CH₂)₈CH₃) is electronically silent:
   a test calculation on the N-methyl core model (QMe, alkyl chain replaced by CH₃) reproduces
   the quinolinium dye ladder within 0.006 eV (QMe S1 = 1.995 eV). The measured similarity of the
   two quinolinium dyes in emission and in the light-dependent ROS-indicator response is therefore
   the expected electronic consequence of the shared D–π–A⁺ chromophore, not a coincidence.

2. **The YOL difference is the pyridinium acceptor, not the dye class.** Replacing quinolinium by
   pyridinium raises the acceptor-localized LUMO by ≈ 0.36 eV (−2.929 → −2.568 eV) while the HOMO
   stays at the donor level (−5.21 eV), widening the Koopmans gap by 0.36 eV (2.28 → 2.65 eV) and
   blue-shifting the lowest bright transition from 621 nm (1.996 eV, YBL) to 522 nm (2.374 eV,
   YOL), with a 3–4× larger computed oscillator strength for the S1/S2 band of YOL
   (f(S1) = 0.42, f(S2) = 0.90 vs f ≈ 0.10–0.16 for the quinolinium pair).

3. **Aggregation-sensitive emission has a plausible excitonic account.** A minimal cofacial
   H-aggregate model of the shared chromophore core (two N-methyl quinolinium core cations,
   5.0 Å plane separation, 4.0 Å slip, contact-checked) gives a lowest exciton pair at
   1.947/2.039 eV straddling the monomer S1 (1.995 eV) — an exciton splitting of ≈ 0.09 eV with
   redistributed oscillator strength across the split manifold. This demonstrates quantitatively
   that π-stacking couples the bright transitions of these dyes and redistributes their
   oscillator strengths — the electronic precondition for aggregation-sensitive emission —
   without asserting a particular aggregate geometry in the experiment.

4. **ROS response: energetic propensity only.** The 470 nm illumination (2.64 eV) lies above the
   computed lowest bright transition of all three dyes (1.99–2.37 eV), so all three can absorb the
   irradiation and reach a long-lived intramolecular-charge-transfer-like S1 of donor→acceptor
   character (dominant orbital-transition weight ≥ 0.97 in every case). The observed
   light-dependent DCFH indicator response of all three is consistent with this common
   photo-excitable propensity. **What was computed is an energetic propensity to absorb 470 nm
   light into a long-wavelength CT-like state; no intersystem-crossing rate, singlet-oxygen or
   ROS quantum yield, spin–orbit coupling, or rate constant was (or can be) established by these
   calculations.** A larger or smaller DCFH signal between the dyes does not by itself establish
   a distinct molecular rate constant: the indicator response convolves absorption at 470 nm,
   excited-state branching, oxygen access and aggregation state, and the calculations here cannot
   decompose it.

5. **Which molecular differences matter, and which do not.**
   - *Matters (YBL-OH vs YBL):* nothing electronic. Computed spectra-relevant quantities agree
     within ≤ 0.002 eV; only the physicochemical profile differs (MolLogP 10.83 vs 12.25, TPSA
     27.35 vs 7.12 Ų, one H-bond donor for YBL-OH), which plausibly modulates aggregation and
     local environment, i.e. the *physical state* in which the chromophore emits, but not the
     molecular excitation energies.
   - *Matters (YBL vs YOL):* the cationic ring heteroarene (quinolinium vs pyridinium). It shifts
     the acceptor LUMO up 0.36 eV, blue-shifts the low-energy band by ≈ 100 nm, and increases the
     computed transition strength.
   - *Not supported:* attributing the common ROS behavior to a dye-class label ("hemicyanine") or
     to any computed single orbital gap is not supported. Also not supported: the inference that
     different ROS-indicator magnitudes imply different molecular rate constants. And any claim
     that the –OH group changes the electronic excitation structure is explicitly refuted by the
     QMe control calculation.

## 2. Chemical species and conditions represented

- Species: the **singly charged organic cations** of YBL-OH (C₄₁H₄₁N₂OS⁺), YBL (C₄₂H₄₃N₂S⁺) and
  YOL (C₃₈H₄₁N₂S⁺); the Br⁻ counter-ion is omitted in every calculation (spectrally inert,
  non-coordinating, and not part of the chromophore). Structures were verified against the
  supplied identities: formulas, (E) vinyl geometry and the shared
  4-(diphenylamino)phenyl–thiophene–ethenyl substructure all check out
  (`outputs/structure_build_summary.json`; note the summary's `formula_matches_system_json` flag
  compares RDKit heavy-atom *element counts* to the supplied atom-count dictionaries, which the
  script keyed inconsistently for H — the RDKit formulas printed there, C41H41N2OS+, C42H43N2S+,
  C38H41N2S+, match `system.json` exactly).
- Conditions modeled: gas-phase isolated cation embedded in a CPCM continuum with the dielectric
  of water (ε = 78.4), standing in for the aqueous PBS/DMSO/ethanol measurement media; vertical
  excitations at force-field (MMFF94) geometries, i.e. a Franck–Condon-like absorption picture,
  not emission minima.
- Aggregate model: two N-methyl chromophore-core cations (QMe, C₃₄H₂₇N₂S⁺), total charge +2,
  5.0 Å plane separation with 4.0 Å slip, minimum intermolecular atom distance 2.12 Å
  (`outputs/dimer_build_summary_v2.json`). This is a minimal H-aggregate *model*, not a fitted
  crystal or solution aggregate.

## 3. Action sequence, software, methods and parameters

| Step | Tool / Action | Software & method | Key settings |
|---|---|---|---|
| Structure build + identity checks | managed analysis job `code/build_structures.py` (job_881787e28b5b4b72a8f5725a6a5b0ec1) | RDKit 2025.09.5, SMILES→ETKDGv3→MMFF94 | charge +1 cations; E-vinyl verified; chromophore SMARTS verified |
| Monomer excited states ×4 | `calculate_excited_states` (ORCA backend) — job_a086810791ff4e9eba19f586a5d1aaad (YBL-OH), job_55b81d3a71cf4cf6b91b5c28a6a169d6 (YBL), job_11cf533b77f4477298adef32723f2663 (YOL), job_61ec5fdffa844dbf850ec5e26e96c1b7 (QMe) | ORCA 6: B3LYP/def2-SVP TDA | 10 singlet roots, CPCM(water), charge +1, mult 1, etol=rtol=1e-6 |
| Dimer excited states | `calculate_excited_states` — job_94fe6d4e8b8f4693bae3f83db043b84d (invalid v1 geometry), job_38c618d6cdd74a1784d2117e1c3fb6cc (valid 5.0 Å stack) | ORCA: B3LYP/def2-SVP TDA | 6 singlet roots, CPCM(water), charge +2, mult 1 |
| Mulliken charges ×3 | `calculate_atomic_charges` (xTB backend) — job_3fc021a30f8e4deab671b3e09cd2d8ac, job_520fcbb4c6d043d5b3c0aa57b38a8d7a, job_4ba22ffd931c4411bd542318ae4b684e | xTB 6.7.1 GFN2 | charge +1, uhf 0 |
| Descriptors ×3 | `calculate_molecular_descriptors` (RDKit backend) — job_bea97c0c3e064b948908ab6997fba6dc, job_df162093b1c04330b3ad7eb187be7b56, job_aa2169fcf0e047dd878a223c2e2aa26d | RDKit | MolLogP, TPSA, MolWt, rotatable bonds, H-bond counts |
| Dimer construction | managed analysis `code/build_dimer_v2.py` (job_a37d32e0b94541b690500c574c3ee683) | NumPy inertia-axis stack + contact checks | slip 4.0 Å; d = 3.4/4.0/5.0 Å |
| Final consolidation | managed analysis `code/final_consolidation.py` (job_cd63c788d35647e29eef00ab0a391877) | reads all TDA artifacts + charge result | produces `outputs/final_quantitative_tables.json` |

Temperatures: not applicable (electronic vertical excitations; no thermochemistry computed).

## 4. Important intermediate results

### T1. Monomer vertical excitations (B3LYP/def2-SVP TDA, CPCM water, vertical at MMFF94 geometry)

| molecule | S1 (eV / nm) | f(S1) | dominant transition (weight) | brightest state (eV, f) |
|---|---|---|---|---|
| YBL-OH | 1.997 / 620.8 | 0.123 | HOMO→LUMO (0.970) | 3.220 eV, f = 0.679 |
| YBL | 1.996 / 621.2 | 0.096 | HOMO→LUMO (0.972) | 3.218 eV, f = 0.687 |
| YOL | 2.374 / 522.3 | 0.417 | HOMO→LUMO (0.991) | 3.171 eV, f = 0.897 |
| QMe (control) | 1.995 / 621.4 | 0.157 | HOMO→LUMO (0.971) | 3.261 eV, f = 0.685 |

### T2. Frontier-orbital (Koopmans) energetics

| molecule | HOMO (eV) | LUMO (eV) | gap (eV) |
|---|---|---|---|
| YBL-OH | −5.215 | −2.931 | 2.284 |
| YBL | −5.214 | −2.929 | 2.285 |
| YOL | −5.217 | −2.568 | 2.649 |
| QMe | −5.201 | −2.927 | 2.274 |

### T3. xTB GFN2 Mulliken charge localization (units: elementary charge; totals = +1.00)

| molecule | ring N⁺ | donor N | thiophene S | α-chain C | terminal group |
|---|---|---|---|---|---|
| YBL-OH | +0.030 | −0.080 | −0.015 | −0.021 | OH oxygen −0.442 |
| YBL | +0.031 | −0.081 | −0.015 | −0.020 | terminal CH₃ −0.101 |
| YOL | +0.063 | −0.085 | −0.001 | −0.025 | terminal CH₃ −0.096 |

The positive charge is delocalized over the whole chromophore (ring-N formal charge appears as
only +0.03…+0.06), and the donor N stays electron-rich — the signature of a D–π–A⁺ push–pull
chromophore whose HOMO sits on the donor and LUMO on the cationic acceptor end.

### T4. Cofacial stack model of the shared core (5.0 Å, 4.0 Å slip)

Monomer QMe S1 = 1.995 eV. Dimer lowest states: 1.947, 1.961, 1.994, 2.039 eV (f = 0.003, 0.102,
0.179, 0.000) — exciton splitting 0.092 eV with oscillator strength redistributed across the split
manifold. Earlier separations (3.4, 4.0 Å) were rejected by contact checks (5 and 2 atom pairs
closer than 1.5 Å); a first v1 dimer job (job_94fe6d4e8b8f4693bae3f83db043b84d) used a
mis-built geometry with 3 atom pairs < 1.2 Å and its TDA result (lowest states 0.29–1.89 eV) is
**invalid** and excluded from all conclusions.

### T5. Physicochemical profile (RDKit descriptors, cations)

| molecule | MolLogP | TPSA (Ų) | H-donors | H-acceptors | rotatable bonds |
|---|---|---|---|---|---|
| YBL-OH | 10.83 | 27.35 | 1 | 3 | 15 |
| YBL | 12.25 | 7.12 | 0 | 2 | 15 |
| YOL | 11.09 | 7.12 | 0 | 2 | 15 |

YBL-OH is distinctly more polar/hydrogen-bonding, which is the only computed molecular property
that separates it from YBL — consistent with the interpretation that the –OH group modulates the
*physical state* (aggregation/solubility) rather than the molecular excitation energies.

## 5. Distinguishing energetic propensity from established photochemical rates

- **Established here (calculations):** vertical excitation energies and oscillator strengths at
  470 nm-relevant energies; frontier-orbital positions; charge delocalization; excitonic coupling
  magnitude in a model stack; descriptors.
- **Explicitly not established:** Φ_ROS or Φ_Δ (singlet-oxygen yield), k_ISC, spin–orbit coupling
  matrix elements, Type-I/Type-II reaction pathways with O₂, triplet lifetimes, and any molecular
  rate constant. The DCFH indicator observations supply a *comparative* light-dependent signal
  under one condition set (5 μM dye, 10 μM DCFH, PBS, 470 nm, 50 mW cm⁻²); they do not isolate a
  rate constant, and none is claimed.
- The correct use of the computed quantities is: all three dyes possess the *energetic
  propensity* (absorption of 2.64 eV photons into near-IR/visible CT-like S1 states with high
  computed oscillator strength), which explains the *common* light-dependent ROS-indicator
  response; differences in indicator magnitude between dyes cannot be attributed to molecular
  kinetics on the basis of any calculation performed here.

## 6. Failed/incomplete calculations and how they were handled

- `build_structures.py` v1–v4 (SMILES typo, SMARTS syntax) — fixed in v5; final structures verified.
- YBL-OH descriptor request with an unknown descriptor name — removed and resubmitted.
- Dimer build v1 (job_ff862e784d5448d2beec9404ff123ece) produced an overlapping geometry
  (min contact 0.51 Å); v2 fixed the stack construction; d = 3.4 and 4.0 Å stacks still fail
  contact checks (kept as artifacts but flagged); only d = 5.0 Å (min contact 2.12 Å) was used
  for the TDA dimer calculation.
- Dimer TDA on the v1 geometry (job_94fe6d4e8b8f4693bae3f83db043b84d) is invalid (unphysical
  overlap) and excluded.
- Monomer geometries are MMFF94, not quantum-optimized; vertical excitations at force-field
  geometries carry typical TDA/geometry uncertainty of ±0.1–0.3 eV; all *differences* between the
  two quinolinium dyes are far smaller than this and were therefore interpreted as
  "electronically equivalent" rather than resolved.

## 7. Unresolved questions

1. Emission (not absorption) energies: fluorescence S1 minima (emission) were not optimized;
   the 620/522 nm computed values are vertical absorptions and should not be compared
   quantitatively to fluorescence maxima without excited-state optimization.
2. The actual aggregate geometry and degree of aggregation in DMSO/ethanol mixtures at each
   ethanol fraction — the H-aggregate model is illustrative of the coupling mechanism only.
3. Any kinetic photochemical quantity (ISC rate, ROS yield, reaction with O₂) — outside the
   computed scope and not claimed.
4. Whether the DCFH signal differences between dyes (magnitude) track aggregation, absorption
   cross-section at 470 nm, or oxygen access — indistinguishable from the supplied observations.

## 8. Evidence index (all paths workspace-relative)

- Structures: `outputs/ybl_oh_cation.xyz`, `outputs/ybl_cation.xyz`, `outputs/yol_cation.xyz`,
  `outputs/qme_core_cation.xyz`, `outputs/qme_dimer_v2_d5p0.xyz`,
  `outputs/qme_dimer_v2_d4p0.xyz` (rejected stack, contact-checked), identity checks:
  `outputs/structure_build_summary.json`
- Monomer TDA raw ORCA outputs: `outputs/execution_jobs/job_a086810791ff4e9eba19f586a5d1aaad/outputs/calculate_excited_states/orca/e5efd7a1a592/job.out` (YBL-OH), `outputs/execution_jobs/job_55b81d3a71cf4cf6b91b5c28a6a169d6/outputs/calculate_excited_states/orca/855d6f5179dd/job.out` (YBL), `outputs/execution_jobs/job_11cf533b77f4477298adef32723f2663/outputs/calculate_excited_states/orca/b53415ffaa3a/job.out` (YOL), `outputs/execution_jobs/job_61ec5fdffa844dbf850ec5e26e96c1b7/outputs/calculate_excited_states/orca/e698bbd13f4f/job.out` (QMe); parsed artifacts in each job's `_tool_artifacts/objects/*.json`
- Dimer TDA: `outputs/execution_jobs/job_38c618d6cdd74a1784d2117e1c3fb6cc/outputs/calculate_excited_states/orca/ae33ce4cc378/job.out`; invalid v1 dimer TDA: `outputs/execution_jobs/job_94fe6d4e8b8f4693bae3f83db043b84d/`
- Charges: `outputs/execution_jobs/job_3fc021a30f8e4deab671b3e09cd2d8ac/outputs/calculate_atomic_charges/xtb/ed9369d89c96/charges` (YBL-OH), `.../job_520fcbb4c6d043d5b3c0aa57b38a8d7a/outputs/calculate_atomic_charges/xtb/d9395bdb9961/charges` (YBL), `.../job_4ba22ffd931c4411bd542318ae4b684e/outputs/calculate_atomic_charges/xtb/904ebb8b304d/charges` (YOL); fragment analysis `outputs/charge_localization.csv` / `.json`
- Consolidated tables: `outputs/final_quantitative_tables.json`, `outputs/final_tables.csv`,
  `outputs/frontier_table.csv`, `outputs/stage2_raw_quantities.json`
- Dimer build: `outputs/dimer_build_summary_v2.json`
- Analysis programs: `code/build_structures.py`, `code/analyze_frontier.py`,
  `code/analyze_charges.py`, `code/build_dimer_v2.py`, `code/final_consolidation.py`
