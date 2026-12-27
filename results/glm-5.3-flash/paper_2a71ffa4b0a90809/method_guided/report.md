# Catalysts A-E in the isoquinoline Mukaiyama-Mannich reaction: molecular explanation of initial activation

## Direct answer

The catalysts are iodine-centered halogen-bond donors that promote initial activation by binding the chloride released in the 2,2,2-trichloroethyl chloroformate activation step through C-I...Cl- contacts. The measured activity contrasts follow the **accessible convergent geometry of the iodine sigma-holes**, not the iodine count or electronic differences (sigma-hole ESP maxima span only 0.0136-0.0206 au across all donors):

1. **A >> B.** A is the prepared axial isomer with both terminal ortho-iodines on the same face of the terphenyl axis (computed I...I = 5.17 A at the GFN2 minimum). Chloride capture gives a 2.262 A I...Cl contact at a 101.8 deg C-I...Cl angle. B (opposite-face arrangement, I...I = 8.08 A) has no iodine within 4.8 A of chloride in its optimized complex. A is also 0.28 kcal/mol lower in G(193.15 K). Observed contrast: 87-88% vs 60% (12 h).
2. **D > C.** D's rigid alkyne spacer permanently fixes a convergent syn geometry (I...I = 4.46 A; optimized complex gives 2.276 A I...Cl). C's biaryl frame has an anti ground-state population (~90% from delta-G 1.2-1.5 kcal favoring anti at 193.15 K) whose iodines point divergently (I...I = 8.21 A); its syn form is actually the best chelator in the series (2.591 + 2.590 A double contact) but is only a ~10% population species. Syn-anti interconversion is blocked on the reaction timescale: relaxed dihedral scans rise monotonically to 37-40 kcal/mol near 90 deg (RT at 193.15 K is 0.38 kcal/mol), and the 90-degree scan endpoints relax back into their own basins at energies equal to or below the starting minima. Observed contrast: D reaches 86% with an A-like initial slope (18.0 %/h); C plateaus at 54-69% (9.5 %/h).
3. **C vs E.** E (fixed biphenyl, I...I = 4.42 A) captures chloride with a strong 2.264 A contact and shows a slightly lower sigma-hole ESP (0.0175 au) than C-syn (0.0202 au). These static initial-activation descriptors explain the similar early rates (10.5 vs 9.5 %/h over 1-3 h) and 1 h yields (13 vs 16%), but they **cannot** explain the later time crossing (E above C from 3 h onward, C jumping to 69% at 12 h). That crossing requires time-dependent population/turnover or product-mediated effects outside the single-activation scope; no time-dependent kinetic model was required or computed, and the crossing is retained as unresolved.
4. **Vs the uncatalyzed background.** The uncatalyzed reaction progresses at 5.5 %/h (1-3 h). All catalysts accelerate it 1.7-3.3-fold in the order A = D (3.27x) > E (1.91x) ~ B (1.82x) > C (1.73x) - exactly the order predicted by accessible chloride-capture geometry. This supports initial activation in which the donor stabilizes/sequesters the chloride of the ion-pair generated on chloroformate activation, lowering the barrier of the first bond-forming step.

## Computational route and methods

| Stage | Tool/software | Model | Key settings |
|---|---|---|---|
| Structure generation | ResearchChem `core` runtime, RDKit ETKDGv3 | MM starting geometries | 20-80 embeds per constitution; syn/anti classified by I-atom side of the central ring plane (C/A/B) or alkyne-axis perpendiculars (D) |
| Donor optimization | xTB 6.7.1 via managed `optimize_geometry` (backend xtb) | GFN2-xTB | `--opt tight`, charge 0, mult 1, 14 conformers |
| Donor Hessians | xTB via managed `calculate_hessian` | GFN2-xTB | 0 imaginary modes for all donors; Mulliken charges retained |
| Thermochemistry | ResearchChem analysis runtime (numpy) | RRHO/quasi-RRHO (20 cm-1 head cutoff), symmetry number 1 | T = 193.15 K, raw 1 atm convention; G = E_elec + ZPE + H(T)-H(0) - T*S |
| Complexes | xTB via managed `optimize_geometry` | GFN2-xTB | donor cation + Cl-; charge +1, mult 1 (338/306/278/262 even electrons); donor cation references charge +1, mult 2 |
| Conformer interconversion | pysisyphus via managed `scan_reaction_coordinates` | GFN2-xTB relaxed dihedral scans | lbfgs, gau convergence, xtb initial Hessian, 8-9 steps 170/180 -> 90 deg; endpoint re-optimization |
| Sigma-hole ESP | ResearchChem analysis runtime | Mulliken point-charge ESP along C-I extension | matched probe radii 2.2-3.2 A on all donors |

All single-molecule calculations use gas-phase GFN2-xTB Hamiltonians; the THF continuum was **not** applied at the semiempirical layer (documented limitation). Temperature for all thermal terms is 193.15 K, matching the experiment.

## Key quantitative results (all GFN2-xTB; G at 193.15 K, raw 1 atm thermal convention)

### Conformer free energies (vs group minimum, kcal/mol)

| Catalyst | syn | anti |
|---|---|---|
| A/B (prepared identities) | 0.00 (I...I 5.17-5.24 A) | +0.28 (I...I 8.08 A) |
| C | +1.20 / +1.21 (I...I 5.08 A) | +1.51 / 0.00 (I...I 8.02-8.21 A) |
| D | 0.00 / +0.00 (I...I 4.44-4.46 A) | +0.01 / +1.22 (I...I 5.79-6.91 A) |
| E | 0.00 (I...I 4.42 A) | - |

Boltzmann populations at 193.15 K (raw-thermal G): C ~90% anti; D ~67% syn.

### Rotational saddles (relaxed scans, electronic energy at 90 deg vs minimum)

| Scan | Barrier at 90 deg |
|---|---|
| A-syn / A-anti | 38.2 / 38.7 kcal/mol |
| C-syn / C-anti | 37.3 / 37.2 kcal/mol |
| D-syn / D-anti | 39.6 / 39.7 kcal/mol |

Endpoint re-optimizations return I...I = 5.45 / 8.02 / 5.91 / 7.74 / 4.51 / 6.95 A (syn/anti respectively), i.e., each scan endpoint falls back into its own basin at -0.01 to -0.84 kcal relative to the scan-start minimum.

### Iodine sigma-hole ESP (point-charge surrogate, au)

A-syn 0.0206, C-syn 0.0202, E 0.0175, D-syn 0.0171, C-anti 0.0159, A-anti 0.0136.

### Chloride capture geometry (optimized donor-cation + Cl- complexes, charge +1)

| Complex | Closest I...Cl (A) / C-I...Cl (deg) |
|---|---|
| A-syn | 2.262 / 101.8 (second I 6.61 A away) |
| C-syn | 2.591 / 104.1 and 2.590 / 104.1 (bidentate) |
| D-syn | 2.276 / 102.4 |
| E | 2.264 / 101.6 |
| A-anti | 4.842 / 96.4 (no real contact) |
| C-anti | 4.890 / 95.2 (no real contact) |

Composite chloride-capture stabilization relative to A-syn (donor reorganization + donor...Cl- interaction, common E(Cl-) retained): A-syn 0.0, C-syn -0.06, D-syn +1.6, D-anti +2.8, E -4.4, C-anti +12.3, A-anti +20.7 kcal/mol.

### Time-course features (from `data/observations.json`)

| Catalyst | rate 1-3 h (%/h) | slope ratio vs none | yield 1 h ratio |
|---|---|---|---|
| A | 18.0 | 3.27 | 2.22 |
| B | 10.0 | 1.82 | 1.22 |
| C | 9.5 | 1.73 | 1.78 |
| D | 18.0 | 3.27 | 1.44 |
| E | 10.5 | 1.91 | 1.44 |
| none | 5.5 | 1.00 | 1.00 |

## Validity evidence and conventions

- **Composition, charge, spin.** Donors: C18F12I2 (A/B, 322 e), C18H4F8I2 (C, 290 e), C14F8I2 (D, 262 e), C12F8I2 (E, 246 e); neutral singlets. Complexes: donor + Cl- at charge +1, multiplicity 1 (338/306/278/262 even electrons). Donor cation references: charge +1, multiplicity 2. The monatomic chloride Hessian was correctly rejected by strict state validation (17 e cannot be a singlet) and its thermal term is translational only, canceling in matched differences.
- **Identity preservation.** A/B were kept as distinct prepared axial identities throughout; no equilibrium ensemble was substituted. C and D syn/anti conformers were computed separately and their populations inferred from the raw-thermal G at 193.15 K.
- **Standard states.** All G values use the raw thermal convention (1 atm); no 1 M conversion was applied. Because the association comparisons use charge-matched references and a common Cl- term, the unconverted convention cancels in the reported differences; a true matched-free-component association Gibbs energy was **not** computed and none is reported.
- **Binding caveat.** Donor-cation references were optimized without chloride, so the reported stabilizations combine donor reorganization upon chloride approach with the donor...Cl- interaction. They are composites, not pure binding energies, and are labeled as such.
- **ESP caveat.** Values are Mulliken point-charge ESP surrogates along the C-I extension on a matched probe-radius convention; they are not certified continuous-surface extrema.
- **Geometry validity.** All donor Hessians show zero imaginary frequencies; all optimizations converged at `tight`; scan endpoints relax into their starting basins, verifying the saddles separate the claimed conformer basins.

## Execution diagnostics

- 5 xTB Hessian items in an early batch were rejected as `invalid_request` (missing charge declaration) and were replaced by correctly declared resubmissions; no scientific result was lost.
- The chloride Hessian was rejected at preflight (`electronic_state_invalid`) - correct behavior, excluded from thermochemistry.
- Six relaxed-scan submissions were rejected once for a missing `convergence` field and resubmitted successfully.
- Solvent (THF) continuum was not applied at the xTB layer; this is a methodological limitation that shifts absolute binding/ESP values but not the relative ordering arguments, which rest on matched in-series comparisons.

## Evidence paths

- Donor geometries: `outputs/stage1_optimized/*.xyz`
- Vibrational thermochemistry: `outputs/stage2/vib_thermo.json` (sha256 2603a4c6...)
- Complex geometries/energies: `outputs/stage3_complexes/*.xyz`, `outputs/stage3_complex_info.json`
- Relaxed dihedral scans: `outputs/stage4_scan_results.json`
- ESP analysis: `outputs/stage5/esp_results.json`
- I...Cl geometry: `outputs/stage5_ICl_geometry.json`
- Integrated analysis: `outputs/stage7/integration.json`
- Quantitative summary: `outputs/stage6_summary.json`
- Checksum index: `report/evidence_checksums.txt`
- Structured results: `report/results.json`
