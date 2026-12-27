# case_08 — Ni(OTf)2/(S,S)-tBu-PyBOX-catalysed (3+2)-type annulation of benzothiazole with an acyl-imidazole bicyclobutane

All numbers below come from `report/results.json`, which is built by `code/build_results.py` from
`outputs/analysis/energy_summary_final.json` (`code/energy_analysis.py`, job `energy-analysis-final-v2`).
The only supplied observation is the experimental 92.5:7.5 er (input PI4). Everything else is computed here.

## 1. Models, methods and conventions

**Chemical model.** The model is the full catalyst [Ni((S,S)-tBu-PyBOX)(OTf)(substrate)]+: 106 atoms, charge +1, triplet (high-spin d8 Ni(II), pseudo-octahedral).

- B chelates Ni through the imidazole N (P atom 5) and the carbonyl O (P atom 8).
- One triflate is κ1-O bound in the sixth site. The second triflate is treated as outer-sphere and omitted.
- Benzothiazole (A) is the external nucleophile.
- Two chelate orientations were modelled:
  - **mode N**: imidazole N5 trans to the pyridine N, carbonyl O8 axial.
  - **mode O**: O8 trans to the pyridine N, N5 axial.
- Atom labels follow P's mapped SMILES (`outputs/P_mapped_smiles.txt`). The new stereocentre is C27 (P atom_id 27), the former benzothiazole C2.

**Levels of theory** (ORCA 6.1.1):

| Purpose | Method |
|---|---|
| Geometries, frequencies, IRC, scans | GFN2-xTB / ALPB(CHCl3) |
| Single points (primary) | wB97X-D4/def2-TZVP, RIJCOSX (def2/J), CPCM(CHCl3), TightSCF, DefGrid2 |
| Single points (secondary) | r2SCAN-3c / CPCM(CHCl3) |
| Geometry check for TS2 | B97-3c / CPCM(CHCl3) OptTS from the XTB2 TS and Hessian. Stopped before formal convergence; no frequencies. |

**Free energy.** G = E(SP) + [G − E] from XTB2 + RT ln 24.4654.

- [G − E] is the XTB2 thermal correction at 298.15 K and 1 atm, using ORCA's qRRHO (Grimme quasi-rigid-rotor) treatment of low-frequency modes.
- RT ln 24.4654 = +1.894 kcal/mol per species converts to a 1 M standard state.
- Implicit chloroform throughout. All energies are in kcal/mol.
- Profile reference: the Ni–B complex in mode N (CPLX_B_modeN_c1) plus free benzothiazole.

**Selectivity convention.** ΔΔG‡ = G(TS2 → C27-S) − G(TS2 → C27-R). A positive value means R is favoured.

- G_ens(X) = −RT ln Σ exp(−G_i/RT) over every unique TS2 conformer of configuration X, across both binding modes.
- Each conformer has exactly one imaginary frequency.
- Four duplicates (heavy-atom RMSD 0.39–0.40 Å to a retained conformer) were removed: TS2_NR, TS2_NS, TS2_OR, TS2_OS.
- Predicted er follows Curtin–Hammett: %R = 100/(1 + e^(−ΔΔG/RT)).

**CIP assignment.** RDKit `rdCIPLabeler.AssignCIPLabels`, the algorithm declared in the input data, was applied to the free product. The label was transferred to every complex through the sign of the (S26, N19, C9) signed volume about C27. Priorities are S > N > C9 > H.

## 2. Mechanism and key energies

Validation:

- Every TS has exactly one imaginary mode at XTB2:
  - TS1_NS: −272 cm⁻¹
  - TS2 conformers: −197 to −255 cm⁻¹
- XTB2 IRCs (`outputs/irc_xtb/`) were run in both directions, and their end points re-optimised.
  - **TS1_NS** connects an encounter complex (C9–C11 1.58 Å, N19–C11 2.94 Å, BCB intact) with the zwitterion (N19–C11 1.46 Å).
  - **TS2_NR_c1** connects INT(R-rotamer) with PC_R, and **TS2_NS_c0** connects INT(S-rotamer) with PC_S. PC_R and PC_S are product complexes with 0 imaginary frequencies.

The sequence is:

1. **Binding.** B binds κ2-N,O. Mode N is 18.5 kcal/mol below mode O (r2SCAN-3c//XTB2).
2. **TS1: C–N bond formation with strain-release ring opening.**
   - The benzothiazole N attacks the phenyl-bearing BCB bridgehead C11 while the central C9–C11 bond breaks.
   - The product is a Ni-bound enolate / N-alkylbenzothiazolium zwitterion: C7–O8 1.29–1.31 Å, C7–C9 1.36 Å.
   - XTB2 concerted ring-opening scans showed that N-attack precedes C–C closure; no concerted path was found.
3. **Zwitterion.** The intermediate rotates about N19–C11 to present either face of benzothiazolium C27 to the enolate carbon C9.
   - Relaxed XTB2 scans give rotation barriers of 1.7–2.4 kcal/mol.
   - The lowest rotamer found, INT_rot, is used as the Curtin–Hammett reference.
4. **TS2: C9–C27 bond formation.** This is a Mannich-type addition of the Ni enolate to the iminium C2 of the benzothiazolium. It closes the bicyclo[2.1.1] skeleton and sets C27 (C9···C27 2.21–2.27 Å at the TS).

Free energies relative to Ni–B (mode N) + A (1 M), from results.json `Gprof_*` and `dGact_*`:

| State | wB97X-D4//XTB2 | r2SCAN-3c//XTB2 | XTB2 |
|---|---|---|---|
| RC_NS (encounter complex) | 9.9 | 11.2 | 7.0 |
| **TS1_NS** | **28.3** | **25.4** | 11.7 |
| TS1_NR (other rotamer) | – | 37.5 | 15.2 |
| INT_NS | 7.4 | 14.7 | −13.5 |
| INT_rot (lowest INT) | 6.3 | 13.8 | −14.6 |
| TS2_OR_c0 (R, mode O) | 15.8 | 17.0 | −2.4 |
| TS2_NR_c1 (R, mode N) | 16.5 | 17.8 | −5.1 |
| TS2_NS_c0 (S, mode N) | 16.9 | 18.1 | −5.0 |
| TS2_OS_c1 (S, mode O) | 18.7 | 20.1 | −2.1 |
| PC_S / PC_R (product complexes) | – | 2.8 / 5.4 | −24.4 / −23.7 |

Conclusions from the profile:

- At both DFT levels, TS1 (C–N bond formation and BCB opening) is the highest point. It lies 18.4 kcal/mol (wB97X-D4) and 14.2 kcal/mol (r2SCAN-3c) above RC_NS, so it is turnover-limiting.
- All TS2 structures lie below TS1: 12.5 (wB97X-D4) and 8.5 (r2SCAN-3c) kcal/mol below. Once formed, the zwitterion closes rather than reverting.
- TS2 barriers from INT_rot are 9.3–10.6 kcal/mol (wB97X-D4) and 3.1–4.3 kcal/mol (r2SCAN-3c). Rotamer exchange (≈2 kcal/mol) is faster. The C27 configuration is therefore set at TS2 under Curtin–Hammett control.
- XTB2 alone overstabilises the zwitterion by about 20 kcal/mol, so it is not used for energetics.

## 3. Configuration at C27: ΔG‡(R), ΔG‡(S), ΔΔG‡

Primary level is wB97X-D4/def2-TZVP//XTB2 with XTB2 qRRHO corrections, Boltzmann ensembles. Barriers are given against two references: INT_rot (intrinsic) and Ni–B + A (apparent).

| Level | ΔG‡(R) vs INT_rot | ΔG‡(S) vs INT_rot | ΔG‡(R) vs Ni–B + A | ΔG‡(S) vs Ni–B + A | ΔΔG‡ = G(S) − G(R), ensemble | ΔΔG‡, lowest TS | %R predicted |
|---|---|---|---|---|---|---|---|
| **wB97X-D4//XTB2** | **9.35** | **10.56** | 15.67 | 16.88 | **+1.21** | +1.07 | **88.6** |
| r2SCAN-3c//XTB2 | 3.10 | 4.30 | 16.85 | 18.05 | +1.19 | +1.11 | 88.3 |
| XTB2 | 9.46 | 9.61 | – | – | +0.14 | +0.09 | 56.0 |

Two decompositions of the primary result:

- **Mode N only:** ΔΔG‡ is +0.41 (wB97X-D4) and +0.24 (r2SCAN-3c). Most of the DFT//XTB2 selectivity comes from the mode-O R transition state TS2_OR_c0, which is the lowest TS2 at both DFT levels.
- **Electronic only (ΔE):** ΔΔE is +0.65 (wB97X-D4) and +0.50 (r2SCAN-3c).

**Geometry cross-check (B97-3c TS2 geometries).** Electronic energies relative to TS2_NR_c1 (kcal/mol):

| TS2 | wB97X-D4//B97-3c | r2SCAN-3c//B97-3c |
|---|---|---|
| NS_c0 | +0.05 | +0.28 |
| OR_c0 | +1.61 | +1.61 |
| OS_c1 | +2.14 | +2.23 |

- At these geometries the mode-O R advantage disappears, and the mode-N R/S pair becomes nearly degenerate.
- With XTB2 thermal corrections, ΔΔG‡_ens is −0.07 (wB97X-D4) and +0.15 (r2SCAN-3c), i.e. 47–56% R.

**Prediction: C27-(R) is the major enantiomer (low confidence).**

- R is favoured by 5 of 6 estimates. Every estimate that includes the full TS2 ensemble at the primary level gives R.
- The magnitude ranges from −0.07 to +1.21 kcal/mol depending on geometry level.

**Comparison with experiment.**

- 92.5:7.5 er corresponds to |ΔΔG| = RT ln(92.5/7.5) = 1.49 kcal/mol at 298 K.
- The primary value (1.21 kcal/mol, 88.6:11.4) is 0.28 kcal/mol below it.
- Applying an explicit ±1 kcal/mol method/geometry uncertainty gives a predicted range of 58.9–97.7% R, which contains the experimental 92.5% (if R is the experimental major enantiomer).
- The B97-3c-geometry estimates (≈0 kcal/mol) fall outside the experimental value by about 1.4–1.6 kcal/mol.
- The input data do not state which enantiomer is the major one experimentally, so the sign cannot be checked.

## 4. Physical origin of the facial selectivity (R vs S TS2)

Comparative data from `outputs/analysis/ts_structure_table.tsv`, `quadrants.json` and r2SCAN-3c fragment single points on the XTB2 TS2 geometries. Fragments were frozen: the zwitterion (q = 0, singlet) and [Ni(L)(OTf)]+ (q = +1, triplet).

| Descriptor | TS2_NR_c1 (R) | TS2_NS_c0 (S) | TS2_OR_c0 (R) | TS2_OS_c1 (S) |
|---|---|---|---|---|
| Enolate face, dihedral O8–C7–C9–C27 | +76° | −81° | +81° | −82° |
| Chelate twist, N5–C6–C7–O8 | 23° | 11° | 14° | −14° |
| Ni–N(ox, N16 side) | 2.23 Å | 2.28 Å | 2.27 Å | 2.26 Å |
| Closest contact, benzothiazolium···tBu (N9 side) | 6.62 Å | **3.50 Å** | **2.52 Å** | 4.63 Å |
| Closest contact, benzothiazolium···tBu (N16 side) | 3.06 Å | 5.19 Å | 5.00 Å | 2.65 Å |
| Benzothiazolium centroid (y, z) in catalyst frame | (0.4, 6.9) | (−3.9, 5.3) | (−2.1, 2.0) | (0.8, 4.2) |
| ΔE_total vs NR_c1 (r2SCAN-3c) | 0 | +0.48 | −0.02 | +2.76 |
| Δ distortion, catalyst fragment | 0 | **+2.15** | +1.75 | **+2.54** |
| Δ distortion, substrate fragment | 0 | +0.35 | +0.50 | +0.04 |
| Δ E_int | 0 (E_int −74.1) | −2.02 | −2.27 | +0.18 |

In the catalyst frame, x points from Ni to the pyridine N and z is axial. The tBu groups sit at y ≈ −3.8 (N9 side) and y ≈ +4.0 (N16 side).

Interpretation:

- **Mode N, R vs S.** The two enantiomers arise from attack on opposite faces of the planar enolate (C9).
  - In the R-forming TS2 the benzothiazolium stands upright over the axial site, centred between the two tBu groups. It touches only the N16-side tBu (3.06 Å).
  - In the S-forming TS2 the opposite enolate face is used. This swings the benzothiazolium into the N9-side tBu quadrant (y = −3.9 Å; contact 3.50 Å).
  - To accommodate it, the chelate flattens (23° → 11°) and the Ni–N16 bond lengthens by 0.05 Å.
  - The S TS gains about 2 kcal/mol of extra interaction (dispersion/contact with the tBu group) but pays about 2.2 kcal/mol in catalyst deformation. The net difference is small: +0.48 kcal/mol electronic at r2SCAN-3c, +0.24–0.41 kcal/mol in G.
- **Mode O.** The R transition state (OR_c0) packs the benzothiazolium against the N9-side tBu while keeping a strong interaction.
  - The S partner (OS_c1) has both larger catalyst distortion and weaker interaction, so it lies 2.8 kcal/mol higher.
  - The mode-O pair produces most of the DFT//XTB2 ΔΔG‡. It is also the part most sensitive to geometry level: OR_c0 rises by about 1–1.6 kcal/mol on B97-3c geometries.
- **Overall.** The C2-symmetric tBu-PyBOX pocket differentiates the two enolate faces mainly by how much the [Ni(PyBOX)(OTf)] framework must deform to accommodate the benzothiazolium in a tBu quadrant. Attractive tBu···arene contacts partly compensate.
  - The resulting preference for R is modest, 0–1.2 kcal/mol.
  - This is consistent in sign with a moderately selective reaction (1.49 kcal/mol), but the magnitude is not robust at the levels affordable here.

## 5. Simplifications, alternatives and failures

- **Geometries.** Geometries are XTB2. DFT enters only as single points, apart from the B97-3c TS2 check.
  - The four B97-3c TS2 re-optimisations (`outputs/dft_b973c/`) oscillated for more than 6 h. They were cancelled once energy changes were below about 0.01 kcal/mol, so they are not formally converged and have no frequencies.
  - The two B97-3c intermediates (INT_NS, INT_NR) did converge. They are not used in the energetics.
- **Thermal corrections.** XTB2 qRRHO corrections were transferred to the DFT energies, including onto the B97-3c geometries.
- **Electronic structure.** Spin state fixed to triplet. Single-reference UKS. Triflate κ1-O in all species. Implicit solvent only.
- **Conformer sampling.**
  - TS2: 13 located conformers, 9 of them unique. They came from constrained C9–C27 scans per mode, configuration and rotamer.
  - TS1: located for mode N, both rotamers. Mode O was located at XTB2 only.
- **Reference state.** TS1 barriers (25–28 kcal/mol vs Ni–B + A at 1 M) are somewhat high for a 12 h reaction at 25 °C. Contributing factors are the XTB2 TS geometry, the absence of a DFT-optimised TS, and the 1 M reference (benzothiazole is 0.075 M experimentally, worth about +1.5 kcal/mol).
- **Failed or unused attempts.**
  - An XTB2 NEB for INT_NS→INT_NR gave a meaningless 34 kcal/mol path and was superseded by the relaxed dihedral scans.
  - A first PC_R built from the wrong IRC direction was discarded.
- **Not computed.** Product release, OTf-dissociated (dicationic) pathways, Ni-free background reaction.

## 6. Files

- Native inputs and outputs: `outputs/execution_jobs/<job>/input.inp` and `stdout.log`. XTB2 outputs are mirrored in `outputs/orca_xtb/<state>.out` and `.xyz`.
- IRCs: `outputs/irc_xtb/`. Rotation scans: `outputs/rot_scans/`. Fragments: `outputs/fragments/x_<TS>_{sub,cat}.xyz`.
- Analysis scripts:
  - `code/energy_analysis.py`
  - `code/ts_structure_analysis.py`
  - `code/ts_fragments_quadrants.py`
  - `code/ts2_rmsd.py`
  - `code/summarize_orca.py` (CIP calibration)
  - `code/build_results.py`
- Text extraction: `code/collect_energies.sh` and `code/collect_aux.sh`.
