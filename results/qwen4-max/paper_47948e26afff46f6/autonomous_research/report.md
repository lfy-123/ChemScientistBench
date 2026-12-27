# Local N/O bond-formation competition in the quinoxalin-2(1H)-one + methyl 2-diazo-2-phenylacetate photochemical system (case_13)

## 1. Question and answer

**Question.** For quinoxalin-2(1H)-one (A) + methyl 2-diazo-2-phenylacetate (B) in DCM at room temperature under air with 40 W blue LED (467 nm) and no photocatalyst, which candidate connectivity is favored by the *local* bond-formation competition: the N-connected product **P_N** (aryl-ester carbon C5 bonded to quinoxalinone N11) or the O-connected product **P_O** (C5 bonded to the carbonyl-derived oxygen O1)?

**Answer.** **N-connection (P_N) is strongly favored.** On a common separated-fragment reference (A_lactam + methyl phenylacetate carbene), every computed N-channel barrier lies far below every O-channel barrier. With the subtraction order **ΔΔG‡ = ΔG‡(N) − ΔG‡(O)** (negative favors N):

| comparison (common reference) | ΔΔG‡ / kcal mol⁻¹ (B3LYP-D3BJ/def2-SVP) | TZVP sensitivity |
|---|---|---|
| singlet N (H-shift TS) − singlet O (constrained max) | **−37.72** | −33.24 |
| triplet N (H-abstraction TS) − triplet O (constrained max) | **−50.98** | −49.17 |
| lowest N (triplet H-abstraction, +13.40) − lowest O (singlet constrained, +65.23) | **−51.83** | — |

P_N is also the more stable product: G(P_N) − G(P_O) = **−8.23 kcal/mol** (SVP), E_el difference −7.90 kcal/mol (TZVP). Both are validated minima (0 imaginary frequencies).

This is a **local** inference: it does not by itself establish whole-reaction selectivity, populations, or yield, and it does not compute the upstream photochemistry or the full spin-conversion network (see §8).

## 2. Active species, local precursor, proton placement, electronic states

**Active species (model assumption, tested).** Direct 467 nm irradiation of the diazo ester B (no photocatalyst) is modeled as photoextrusion of N₂ to give the **methyl phenylacetate carbene** at C5. Thermodynamic context computed at SVP: B → carbene_S + N₂ costs ΔE = +34.87, ΔG = +20.79 kcal/mol — endergonic thermally but well within one 467 nm photon (61.22 kcal/mol). The upstream excited-state mechanism is out of scope; the carbene is the declared local reactive species.

**Spin states.** Both singlet and triplet carbenes were optimized and validated (0 imaginary modes each; C3–C5–C8 angles 120.1° and 141.6°). The S–T gap is small: ΔG(S−T) = −0.11 kcal/mol at SVP (near-degenerate), ΔE(S−T) = −4.45 kcal/mol at TZVP (singlet lower). Because the gap is method-sensitive and near-degenerate at the working level, **both spin surfaces were carried through the full comparison**; the conclusion does not depend on which is populated.

**Local precursor composition and proton placement.**
- N channels: **A in its lactam form** (H on N11, d(N–H) = 1.020 Å) + carbene. This is the supplied ground-state tautomer of quinoxalin-2(1H)-one.
- O channels: the O1 lone pairs are engaged in the carbonyl; O-attack requires the **lactim tautomer** (H on O1, d(O–H) = 0.976 Å). Computed tautomer penalty: ΔG(lactim−lactam) = **+7.24 kcal/mol** (ΔE +7.53; TZVP ΔE +7.46). This penalty is added explicitly whenever O-channel states are expressed on the common lactam reference.
- All complexes are neutral (charge 0); multiplicities 1 or 3 as declared per state. Triplet SCF solutions show ⟨S²⟩ ≈ 2.03 (spin contamination minor).

**Common reference.** Separated **A_lactam + carbene** (S or T per channel):
- SVP: E_ref(S) = −990.134906820 Eh, G_ref(S) = −989.92731706 Eh; E_ref(T) = −990.133201700 Eh, G_ref(T) = −989.92713457 Eh.
- TZVP: E_ref(S) = −991.241445343 Eh, E_ref(T) = −991.234353298 Eh.
The two spin references differ by only 0.11 kcal/mol in G, so cross-spin barrier comparisons on this reference are meaningful.

**Why O channels need a constraint.** Free (unconstrained) relaxed scans of the carbene approaching O1 collapse to N: with d(O1–C5) scanned from 3.2 Å inward, d(N11–C5) contracts from 4.83 Å to ≈2.9 Å (singlet, job_dfd9cf2d) and ≈2.7 Å (triplet, job_f4c7aeef) while d(O–C) is still ≥2.6–3.0 Å. The N site is geometrically adjacent (d(O1–N11) ≈ 2.3 Å in the lactim) and the N-bound surface is ~70 kcal/mol deeper. Therefore the O channel was characterized with **d(N11–C5) fixed at 4.83 Å** (and d(O1–C5) fixed per point), i.e., as an isolated O-approach profile. The resulting maxima are **constrained-saddle estimates**, explicitly labeled as such; they are, if anything, *lower bounds* on the difficulty of the real O channel, which cannot even be reached without suppressing N-collapse.

## 3. Methods and definitions

- **Electronic structure:** ORCA 6.1.1, B3LYP-D3BJ/def2-SVP (geometries, frequencies, scans, IRCs), RIJCOSX with def2/J, defgrid2, TightSCF, %scf MaxIter 300, PAL nprocs 8, %maxcore 3500. Sensitivity: def2-TZVP single points at the SVP geometries.
- **Solvent:** SMD(ch2cl2) (implicit DCM) in every calculation, including single points; the SMD CDS term is included in the reported electronic energies.
- **Energy definitions:**
  - **E_el** = ORCA `FINAL SINGLE POINT ENERGY` (electronic + SMD solvation).
  - **H** = E_el + thermal enthalpy correction at 298.15 K.
  - **G** = E_el + Gibbs correction at 298.15 K from ORCA `Freq` thermochemistry.
- **Temperature / standard state:** 298.15 K, 1 atm ideal-gas standard state (no 1 M correction applied; stated as a limitation).
- **Low-frequency treatment:** ORCA quasi-RRHO (qRRHO) entropy; imaginary modes excluded from thermochemistry.
- **Component inventory per state:** every complex is the full 36-atom A+carbene pair (no fragment truncation); references are the sum of the separately optimized 17-atom A and 19-atom carbene; product states are the full 36-atom C17H14N2O3 molecules. Atom-row conventions and the mapping to `data/molecules.json` atom_id numbering are given in `report/results.json` (`states[].atom_mapping`): in A-first complexes O1=row 0, N11=row 10, lactam H(N11)=row 16, lactim H(O1)=row 11, carbene C5=row 21; in the carbene-first product files C5=row 4.
- **Conversion:** 1 Eh = 627.5094740631 kcal/mol. All arithmetic was performed by managed analysis job `job_a33ba1ed2cb241c2adb7389a98b14c33` (output `outputs/execution_jobs/job_a33ba1ed2cb241c2adb7389a98b14c33/outputs/stage20_barriers.json`); inputs to that arithmetic are the retained native outputs cited below.

## 4. Singlet N channel: barrierless ylide formation + rate-limiting 1,2-H shift

1. **Association is barrierless.** Relaxed scan of d(N11–C5) from 3.2 → 1.4 Å (jobs job_2f199240, job_3dba7163; 10 converged steps): a weak complex minimum at 3.0 Å (E = −990.154287), then a profile **maximum at 2.0 Å, E = −990.137764 Eh, which lies 1.79 kcal/mol BELOW the separated singlet reference** (−990.134907). With the separated-fragment reference defined above, there is no electronic-energy barrier to N-ylide formation. (Caveat: this is an E_el statement on the relaxed profile; finite-concentration association entropy is not part of the scan.)
2. **The ylide is a true minimum.** Free Opt+Freq (job_faa45318): E = −990.168690, G = −989.933384 Eh, **0 imaginary modes**; d(N–C) = 1.487, d(H–N) = 1.032, d(H–C) = 2.047 Å. ΔG vs separated = −3.81 kcal/mol. The N–C bond forms *before* any H moves — this is an ylide, not a concerted insertion.
3. **Rate-limiting step = 1,2-H shift N11→C5.** Relaxed scan of d(H16–C5) 2.0 → 1.10 Å (job_462c6a8a, 10 converged steps) rises to a maximum at d(H–C) = 1.4 Å (E = −990.112789; H still on N, d(H–N) = 1.033) and drops sharply once H transfers (1.3 Å: −990.237933), ending at the insertion product (1.1 Å: −990.253573).
4. **TS validated.** OptTS from the scan maximum oscillated near the saddle without meeting the gradient tolerance; a Freq job on its final geometry (job_7b2ac9d4) gives **exactly one imaginary mode, −1725.45 cm⁻¹**, with H16-dominated displacement (chemical assignment: N→C H shift). Geometry: d(H–C) = 1.435, d(H–N) = 1.181, d(N–C) = 1.505 Å. E = −990.113723, G = −989.883484 Eh.
5. **IRC validated (job_904ba1ad, both branches converged).** Forward endpoint: d(H–C) = 1.987, d(H–N) = 1.040, d(N–C) = 1.474 Å → **ylide side**. Backward endpoint: d(H–C) = 1.101, d(H–N) = 2.034, d(N–C) = 1.472 Å → **P_N side** (C5–H formed, N–C retained). The TS connects ylide ↔ P_N.

**Barriers (common separated singlet reference):** ΔE‡ = +13.29, **ΔG‡ = +27.51 kcal/mol** (overall singlet N channel); vs the ylide intermediate: ΔE‡ = +34.49, ΔG‡ = +31.31 kcal/mol.

## 5. Triplet N channels: lowest barrier of the whole system

1. **N–H abstraction TS (lowest channel).** OptTS + Freq validation (job_0fd539bd): **one significant imaginary mode, −1465.63 cm⁻¹** (a −6.90 cm⁻¹ mode is below the significance cutoff), H-transfer displacement; d(H–C) = 1.265, d(H–N) = 1.339, d(N–C) = 2.604 Å; ⟨S²⟩ = 2.033. E = −990.128033, G = −989.905779 Eh. **ΔG‡ = +13.40 kcal/mol** vs separated triplet reference (ΔE‡ = +3.24).
2. **IRC validated (job_5f0ca41a, both branches converged).** Forward endpoint: d(H–C) = 1.724, d(H–N) = 1.040, d(N–C) = 2.763 Å → **N–H complex side** (H still on N). Backward endpoint: d(H–C) = 1.087, d(H–N) = 1.897, d(N–C) = 2.980 Å → **radical-pair side** (H on C5, N–H broken, fragments separating); the branch converges on the flat dissociation plateau heading to the independently optimized radical-pair minimum (d(H–C) = 1.091, d(H–N) = 2.477, d(N–C) = 3.441 Å; job_0d00ed72, 0 significant imaginary modes, G = −989.931706 Eh, ΔG vs separated = −2.87 kcal/mol).
3. **N–C addition TS (higher triplet channel).** Freq (job_8530aec3): one imaginary mode −644.16 cm⁻¹ (N–C formation); G = −989.889117 Eh → **ΔG‡ = +23.86 kcal/mol**. IRC (job_8abde92e, both branches converged) connects the N–H complex (d(N–C) = 2.722) to the triplet N-adduct (d(N–C) = 1.475), which is a validated minimum (job_92c2480c, 0 imaginary modes, G = −989.915614 Eh).

The radical pair's onward recombination/ISC to closed-shell P_N is not computed (scope); its formation is exergonic and its barrier is the lowest found anywhere in the system.

## 6. O channels: constrained profiles, high barriers, and collapse of the free approach

**Free approach collapses to N** (§2): singlet job_dfd9cf2d (d(N–C) 4.83→2.909 Å while d(O–C) only 3.2→2.6 Å), triplet job_f4c7aeef (d(N–C) 4.83→2.72 Å during the very first relaxation at d(O–C) = 3.2 Å). No free O-approach transition state exists on these surfaces.

**Constrained profiles** (d(N11–C5) = 4.83 Å fixed; per-point constrained Opt with rigid carbene translation; all points converged; lactim H stays on O1 throughout the approach region):

| d(O1–C5) / Å | singlet E_el / Eh | triplet E_el / Eh |
|---|---|---|
| 3.2 | −990.131886 | −990.137122 |
| 3.0 | −990.130707 | −990.136429 |
| 2.8 | −990.128538 | −990.134893 |
| 2.6 | −990.131815 | −990.131597 |
| 2.4 | −990.120125 | −990.119982 |
| 2.2 | −990.094431 | −990.089758 |
| 2.0 | −990.060111 | **−990.050566 (max)** |
| 1.9 | **−990.049736 (max)** | — |
| 1.8 | −990.051118 | −990.069778 |
| 1.7 | −990.061024 | — |
| 1.6 | −990.075049 | −990.107099 |
| 1.4 | −990.195620 (side channel, see below) | — |

(Job IDs for every point are listed in `report/results.json` evidence `ev_OS_p01…p10`, `ev_OT_p01…p09`.)

**Constrained-saddle characterization.** Freq at the constrained maxima (constraints not released):
- Singlet (job_bd9ba4ee, d(O–C) = 1.9 Å): imaginary modes −584.90 cm⁻¹ (O1–C5 reaction coordinate) and −75.91 cm⁻¹ (constraint-direction artifact). E = −990.049734, **G = −989.823372 Eh**.
- Triplet (job_8ae8fd4d, d(O–C) = 2.0 Å): −643.97 cm⁻¹ (O1–C5) and −34.55 cm⁻¹ (artifact); ⟨S²⟩ = 2.038. E = −990.050560, **G = −989.824541 Eh**.
These G values are **constrained-saddle estimates**, not fully relaxed TS free energies; the second imaginary mode is the frozen d(N–C) direction and is excluded from thermochemistry by ORCA.

**Barriers.**
- vs separated **lactim** + carbene (own-spin): singlet ΔE‡ = +45.91, ΔG‡ = +57.99; triplet ΔE‡ = +44.33, ΔG‡ = +57.14 kcal/mol.
- on the **common lactam** reference (adding the +7.24 kcal/mol tautomer penalty): singlet ΔE‡ = +53.45, **ΔG‡ = +65.23**; triplet ΔE‡ = +51.86, **ΔG‡ = +64.38 kcal/mol**.

**Side channel caveat.** Inward of the singlet maximum (d(O–C) = 1.4 Å, job_2ab3ba14) the lactim H migrates to a *ring carbon* (d(H–C1) = 1.098 Å), not to C5 — the constrained inward profile enters an H-migration side channel rather than clean O–C bond formation. This does not affect the barrier comparison (the maximum precedes it) but is recorded as unresolved side chemistry.

## 7. Product identity and local stability

- **P_N** (job_be47db09): converged minimum, 0 imaginary modes; C5–N11 = 1.476 Å (connectivity verified from the final geometry). E = −990.255108, G = −990.017855 Eh; ΔG vs separated singlet reference = −56.81 kcal/mol.
- **P_O** (job_75c3d3db): converged minimum, 0 imaginary modes; C5–O1 = 1.427 Å. E = −990.240316, G = −990.004743 Eh; ΔG vs separated = −48.59 kcal/mol.
- **G(P_N) − G(P_O) = −8.23 kcal/mol** (SVP); TZVP single points give ΔE = −7.90 kcal/mol. The favored connectivity is also the thermodynamically more stable product locally.

## 8. Method sensitivity, near-degeneracies, and scope limits

**Basis-set sensitivity (TZVP SP at SVP geometries + SVP thermal corrections).**
- Singlet H-shift barrier: ΔG‡ 27.51 → 36.70 kcal/mol; triplet H-abstraction: 13.40 → 16.56; constrained O barriers: 65.23 → 69.94 (S), 64.38 → 65.73 (T).
- **N−O differences remain large and negative: −33.24 (S/S), −49.17 (T/T) kcal/mol.** The site preference is insensitive to the basis enlargement.
- The carbene S–T ordering is the one genuinely method-sensitive quantity: ΔG(S−T) = −0.11 kcal/mol (SVP, near-degenerate) vs ΔE(S−T) = −4.45 kcal/mol (TZVP, singlet lower). Because *both* spin surfaces were computed and N wins on each, the conclusion is robust to this ambiguity. Absolute barriers carry the usual hybrid-DFT uncertainty (several kcal/mol); the ~35–50 kcal/mol N/O gap dwarfs it.

**What the local comparison establishes.** Given the declared local precursor (carbene + A, lactam for N / lactim for O) and either spin state, N–C bond formation is kinetically overwhelmingly preferred and P_N is the more stable connectivity. The inference depends on: (i) the carbene being the reactive species (photochemically justified by the computed extrusion energetics vs photon energy, but the excited-state pathway itself is not computed); (ii) availability of the triplet surface for the lowest-barrier channel (S–T near-degeneracy supports accessibility; ISC rates not computed); (iii) the lactim penalty for O attack (computed thermodynamically; tautomerization kinetics/populations not computed).

**What it does not establish.** Whole-reaction selectivity, product populations or yield; the upstream photochemical generation mechanism; a complete spin-conversion network; radical-pair recombination/ISC outcomes; conformer ensembles; 1 M solution-phase standard-state corrections. O-channel barriers are constrained-saddle estimates by construction, since the free O approach collapses to N.

**Unresolved items** are listed in `report/results.json` (`unresolved`).

## 9. Validation summary and evidence trail

| state | validation |
|---|---|
| A_lactam, A_lactim, carbene_S, carbene_T, B_diazo, N₂, P_N, P_O, ylide_N_S, adduct_N_T, radpair_N_T | converged Opt (+Freq), 0 significant imaginary modes, chemical assignment from bond distances |
| ts_Hshift_N_S | Freq: 1 imaginary mode −1725.45 cm⁻¹ (H-shift); IRC both directions converged: ylide ↔ P_N |
| ts_Habs_N_T | Freq: 1 significant imaginary mode −1465.63 cm⁻¹ (H abstraction); IRC both directions converged: N–H complex ↔ radical pair |
| ts_NCadd_N_T | Freq: 1 imaginary mode −644.16 cm⁻¹ (N–C formation); IRC both directions converged: complex ↔ adduct |
| OS/OT constrained maxima | converged constrained Opt; Freq shows O–C reaction-coordinate imaginary mode + constraint artifact; labeled constrained-saddle estimates |
| barrierless N association | 10-step relaxed scan, maximum below separated reference (defined in §4) |

Every numeric claim in this report is linked in `report/results.json` (`claims[].metric_ids`, `evidence_ids`) to retained native ORCA inputs (`input.inp`), outputs (`stdout.log`), and geometries under `outputs/execution_jobs/<job_id>/`. The complete job registry is in `outputs/job_registry.json` and `outputs/job_registry_addendum.json`; the barrier arithmetic is reproduced by `code/prep_stage20.py` (managed job job_a33ba1ed) and the results packaging by `code/prep_stage21.py`.

**Infrastructure note.** Several validation jobs were killed by shared-filesystem I/O errors (disk full / supervisor database errors), not by scientific failures; they were resubmitted with new submission keys after freeing scratch space, and all final results come from normally terminated, converged runs. Contaminated early O-channel models (H shuttling to ester O or N-bound carbene starts) were discarded and replaced by the clean constrained profiles described above; the discarded attempts are documented in the registry addendum.
