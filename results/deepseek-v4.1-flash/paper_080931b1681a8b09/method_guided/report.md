# Ni(OTf)2/(S,S)-tBu-PyBOX-catalysed cycloaddition of benzothiazole with an acylimidazole bicyclobutane

**Case:** case_08 · **Answer:** the major configuration at product atom_id 27 is **R**; computed ΔΔG‡ = **+1.55 kcal/mol** (S − R) at 298.15 K in CHCl3, i.e. **93.2:6.8 R:S**, against the supplied 92.5:7.5.

All numbers below are computed in this run. Supplied experimental data are labelled as such. Machine-readable values, evidence and limitations are in `report/results.json`.

---

## 1. Direct answer

| Quantity | Value | Definition |
|---|---|---|
| ΔG‡(R) | **19.32 kcal/mol** | G(TS_R) − G(INT_F1) |
| ΔG‡(S), own precursor | 17.28 kcal/mol | G(TS_S) − G(INT_F2) |
| ΔG‡(S), common reference | **20.87 kcal/mol** | G(TS_S) − G(INT_F1) |
| **ΔΔG‡ = ΔG‡(S) − ΔG‡(R)** | **+1.55 kcal/mol** | G(TS_S) − G(TS_R) |
| ΔΔE‡ (electronic) | +1.54 kcal/mol | E(TS_S) − E(TS_R) |
| ΔΔH‡ (298 K) | +1.21 kcal/mol | H(TS_S) − H(TS_R) |
| k(R)/k(S) | 13.7 | exp(ΔΔG‡/RT), T = 298.15 K |
| Predicted er (R:S) | **93.2:6.8** | from k(R)/k(S) |
| Experimental er (supplied) | 92.5:7.5 | `data/facts_and_conditions.json` PI4 |
| ΔΔG‡ implied by experiment | 1.49 kcal/mol | RT ln(92.5/7.5) |
| Difference (calc − exp) | +0.06 kcal/mol | |

**Subtraction order.** ΔΔG‡ is defined as *S minus R*: ΔΔG‡ = ΔG‡(S) − ΔG‡(R) = G(TS_S) − G(TS_R). A positive value therefore means the **R**-forming saddle is lower and R is the major configuration at atom_id 27. Both barriers are measured from the *same* ring-opened intermediate INT_F1, which is legitimate because the ring-opened species is achiral at the two carbons that become the C9/C27 bond (C9 is trigonal in the enolate; RDKit's stereogenic-centre analysis of the intermediate graph returns only one tetrahedral centre, C11 — `outputs/int_stereo.json`). The two face-oriented docked structures INT_F1 and INT_F2 are therefore conformers of one species, not diastereomeric precursors, and the two closures compete from a common pool (Curtin–Hammett limit).

The alternative bookkeeping, in which each barrier is measured from its own face-oriented conformer, gives 17.28 − 19.32 = **−2.04 kcal/mol** and would predict S as major. It is reported (`M_ddG_own`) because it shows how strongly the answer depends on treating INT_F1/INT_F2 as interconvertible; since they differ only by rotation about the Ni–O(enolate) bond and the substrate is achiral there, the common-reference treatment is the physically appropriate one.

## 2. Catalyst binding

The resting catalyst was built and relaxed as Ni(L)(OTf)2 (L = (S,S)-4-tert-butyl-PyBOX, 68 atoms, GFN2-xTB, `outputs/geom/precatalyst_singlet.xyz`). It is five-coordinate: the ligand binds meridionally through the pyridine N and the two oxazoline N atoms (Ni–N = 2.32, 2.23, 2.25 Å; N8–Ni–N15 = 142.1°, N8–Ni–N23 = 71.5°, N15–Ni–N23 = 71.2°), and two triflate oxygens complete the shell at Ni–O = 1.81 and 1.79 Å, with O–Ni–O = 175.7° — a *trans*-bis(triflate) arrangement. A triplet optimisation of the same connectivity is 15.1 kcal/mol higher in GFN2 electronic energy and gives a wider N8–Ni–N15 angle (152.5°) with *cis* triflates (155.3°); it is a higher-lying isomer, not the ground state.

Three substrate-binding models were compared with identical composition (Ni(L)(OTf)2 + BCB, 100 atoms, neutral, closed-shell singlet, GFN2):
* carbonyl-**O**-bound: Ni–O(carbonyl) = 2.05 Å, E = −189.122500 Ha
* imidazole-**N**-bound: Ni–N(imidazole) = 1.98 Å, E = −189.104747 Ha
* **O-binding is preferred by 11.1 kcal/mol** (`outputs/binding_modes.json`)

This is an electronic-energy ranking of neutral bis-triflate adducts (gas phase, no entropy), so it identifies the likely binding atom but is not a binding free energy. It is consistent with the pathway model below, where the ring-opened enolate is O-bound to Ni at 1.84 Å — 0.3 Å shorter than any Ni–N bond. A bidentate O,N chelate would require loss of one triflate and is therefore a different component inventory; it is not compared numerically to these neutral adducts. The pathway model itself takes the charge-balanced limit in which the substrate and one triflate are both inner-sphere in the resting state, and the active species is the dication [Ni(L)(substrate)]2+ with outer-sphere triflates.

Spin state: the closed-shell singlet is the ground state of the isolated precatalyst in GFN2; the triplet lies 15.1 kcal/mol higher. No spin-contamination analysis is available from GFN2; this is a limitation, not a validation.

## 3. Ring opening and ring closure

### 3.1 Coupled N-attack / bridgehead cleavage

Benzothiazole attack at the phenyl-bearing bicyclobutane bridgehead is coupled to cleavage of the C9–C11 bridgehead bond. The product of this step, INT_F1/INT_F2, is a Ni-bound enolate/iminium zwitterion inside the dication:

| Parameter | INT_F1 (R face) | INT_F2 (S face) |
|---|---|---|
| C9···C27 (Å) | 3.99 | 4.04 |
| C27–N19 (Å) / Wiberg order | 1.32 / 1.44 | 1.32 / 1.44 |
| C11–N19 (Å) / Wiberg order | 1.46 / 0.94 | 1.46 / 0.94 |
| C9–C11 (Å) | 2.12 (bond broken) | 2.12 (bond broken) |
| C7–O8 (Å) / Wiberg order | 1.29 / 1.27 | 1.29 / 1.29 |
| C9–C7 (Å) / Wiberg order | 1.38 / 1.41 | 1.38 / 1.37 |
| Ni–O8 (Å) | 1.84 | 1.85 |

So the benzothiazole N has bonded to C27 (a new C–N bond at 1.32 Å with substantial double-bond character), the C9–C11 bond has been cleaved (2.12 Å, absent from the Wiberg list), and the acyl carbon C7–O8 has become an enolate that coordinates Ni through O8 at 1.84 Å, 0.3 Å shorter than the Ni–N bonds. C9 is trigonal (C9=C7, 1.38 Å; C9 out-of-plane angle to C27 is 24° in INT_F1).

The reverse direction — separating C11 from N19 — was scanned as a relaxed bond scan (`outputs/entry_profile.json`). The profile **rises monotonically** from 2.78 to 6.61 Å (0 → +46.3 kcal/mol) with **no maximum**, so no barrier is claimed for the N-attack/ring-opening step: the intermediate is a genuine minimum on that coordinate, and complete dissociation costs ~46 kcal/mol (an endpoint energy, not an activation energy).

### 3.2 Rate-determining closure

Ring closure forms C9–C27 and rearomatises the thiazoline. Relaxed scans of r(C9–C27) from 4.10 to 1.55 Å on both faces show maxima at r = 2.19 Å (19.0 and 19.5 kcal/mol above the r = 4.10 image; `outputs/scan_profiles.json`). Those maxima were refined into two converged first-order saddles:

| Parameter | TS_R | TS_S |
|---|---|---|
| C9···C27 (Å) | 2.078 | 2.095 |
| C9–C27 Wiberg order | 0.329 | 0.314 |
| C27–N19 (Å) / order | 1.363 / 1.23 | 1.357 / 1.26 |
| C7–O8 (Å) / order | 1.280 / 1.35 | 1.278 / 1.35 |
| Ni–O8 (Å) | 1.868 | 1.865 |
| C9 out-of-plane (deg) | 80.7 | 79.2 |
| Imaginary mode (cm⁻¹) | −400.2 | −412.8 |
| Mulliken q(C27) / q(N19) | +0.029 / +0.015 | +0.014 / +0.037 |

The imaginary mode of each saddle is dominated by the C9···C27 coordinate: the eigenvector projection on C9–C27 is −1.285 (R) and −1.252 (S), with only +0.086/+0.071 on Ni–O8 and +0.015/−0.022 on C27–H, and the two largest-amplitude atoms are C9 (0.73) and C27 (0.57/0.54). This is the expected reaction coordinate, not a ligand or metal vibration.

The products are reached with C9–C27 = 1.54 Å, C27–N19 = 1.44 Å, C7–O8 = 1.24 Å, and Ni–O8 lengthened to 2.13 Å as the enolate is released to a ketone.

### 3.3 Energy profile (GFN2-xTB/ALPB(CHCl3), 298.15 K, 1 mol L⁻¹)

| State | G (Ha) | G − G(INT_F1) (kcal/mol) |
|---|---|---|
| INT_F1 | −147.838804 | 0.00 |
| INT_F2 | −147.833090 | +3.59 |
| TS_R | −147.808016 | +19.32 |
| TS_S | −147.805547 | +20.87 |
| P_R | −147.845046 | −3.92 |
| P_S (C27 epimer, A) | −147.844449 | −3.60 |
| P_S (C27 epimer, B; second independent relaxation) | −147.844295 | −3.45 |

Stoichiometric arithmetic: every row is the same closed-shell dication C41H46N6O3NiS²⁺ (98 atoms, charge +2, multiplicity 1), so no counterion, solvent molecule or proton is added or removed anywhere and the differences are isodesmic by construction. ΔΔG‡ = (−147.805547) − (−147.808016) = +0.002469 Ha = **+1.55 kcal/mol**.

Energy type: G is the xtb RRHO Gibbs energy (rigid-rotor/harmonic-oscillator, ideal gas, 1 mol L⁻¹, 298.15 K) of the GFN2-xTB/ALPB(CHCl3) Hamiltonian, with no low-frequency scaling and no quasi-harmonic correction. E is the GFN2 electronic energy; H is the RRHO enthalpy. Absolute G values (~−147.8 Ha) contain large, cancelling intramolecular contributions; only differences between these six states are interpreted.

### 3.4 Are the two saddles connected to the right products?

IRC runs from both saddles (LQA, 0.1 amu^½ bohr, 60 cycles each, both directions) stay on their own manifold:

| | forward endpoint | backward endpoint |
|---|---|---|
| from TS_R | C9–C27 2.19 Å, C27 determinant −10.14, C11 determinant −2.10 | C9–C27 1.62 Å, C27 determinant −9.28, C11 −2.16 |
| from TS_S | C9–C27 2.20 Å, C27 determinant +9.47, C11 −2.13 | C9–C27 1.60 Å, C27 determinant +9.08, C11 −2.06 |

The C27 chirality determinant (the scalar triple product of the S26, N19 and C9 vectors from the C27 hydrogen) is negative for the R manifold and positive for the S manifold at both ends of both IRCs, so neither path crosses to the other face. The determinant sign convention was calibrated against rdCIPLabeler on the reference product geometry (−9.53 ↔ R; `outputs/cyc2_diagnostics.json`) and confirmed independently on the products. The C9/C11 junction needs no separate test: both atoms are vertices of the same four-membered ring (C9–C10–C11–C18), so their relative configuration cannot invert without breaking that ring, and it is the same in every state on both pathways.

### 3.5 Stereochemical assignment

Product configurations were assigned from the 3D coordinates alone: the substrate fragment (rows 52–97) was extracted, bonds perceived with `rdDetermineBonds`, and labels read with `rdkit.Chem.rdCIPLabeler` (RDKit 2025.9.5, the algorithm declared in `data/molecules.json`). Result (`outputs/cip_all.json`, `outputs/cip_independent.json`):

* R product: atom 27 = **R**, SMILES `…S[C@@H]12`
* S product: atom 27 = **S**, SMILES `…S[C@H]12`

Caveat that must be stated: when both structures are fully tagged, RDKit also reports C9/C11 as S/S in one and R/R in the other. That is a labelling effect, not a geometry difference. In the constructed epimer pair (`outputs/geom/cyc_K_PR.xyz` and `outputs/geom2/K_PS_fix.xyz`) the two structures have **identical heavy-atom coordinates (maximum deviation 0.000 Å)** and differ only in the C27 hydrogen, which moves 2.19 Å. C9 and C11 are not independent stereocentres: they are the two quaternary/methine vertices of the same four-membered ring (C9–C10–C11–C18), each carrying a CH2 branch of that ring, so neither is a stereocentre on its own and their relative configuration cannot invert without breaking the ring. When C27 carries no tag and C9/C11 do, rdCIPLabeler reports lowercase 's' at both; once C27 is tagged their descriptors become S/S or R/R, i.e. they are hierarchically coupled to C27 and change sign when it is inverted (`outputs/cip_coupling.json`). Only atom 27 changes configuration. After independent relaxation the two products remain conformational variants of the same skeleton (heavy-atom RMSD 2.60 Å from phenyl/imidazole rotation; the two epimer relaxations differ by ΔG = 0.37 and 0.47 kcal/mol relative to P_R, i.e. within the precision of the method).

## 4. Physical origin of the preference

The preference is set at the closing bond and is steric, not electronic.

**Contacts that differ (substrate···ligand, ≤3.3 Å; `outputs/selectivity_origin_final.json`, `outputs/geometry_summary.json`).** In TS_R the C27 hydrogen sits 2.30 Å from a *tert*-butyl methyl hydrogen of the ligand (H97(C27)···H40), and the enolate oxygen is 2.30 Å from the same methyl (O59···H40); H79 (imidazole N-methyl) is 2.41/2.45 Å from H24/H26. In TS_S the C27–H/tBu contact is gone: the closest contacts are H79···H26 2.38 Å, H79···H24 2.42 Å and O59···H40 2.39 Å, plus two contacts in which a cyclobutane CH2 hydrogen (H91, on substrate atom_id 18) instead presses against pyridine carbons of the ligand (2.72 and 2.81 Å). The R face points the C27 hydrogen into the tBu group; the S face turns C27–H away and presses a CH2 of the four-membered ring against the pyridine instead, paying a different price.

**Distortion of the catalyst.** The S saddle distorts the Ni–PyBOX frame more: Ni–N8 = 2.24 Å vs 2.16 Å and N8–Ni–N15 = 136.4° vs 139.9°, and the Ni···H79 contact (2.54 Å in TS_R) is shortened to 2.38 Å. The R saddle keeps the ligand closer to its preferred meridional geometry.

**Electronic descriptors are nearly identical.** C9–C27 Wiberg order 0.329 vs 0.314; Mulliken charges q(C27) +0.029 vs +0.014 and q(N19) +0.015 vs +0.037; Ni–O8 1.868 vs 1.865 Å; C9–C27 2.078 vs 2.095 Å. There is no charge-transfer or bond-polarity difference that could explain a 1.5 kcal/mol preference; the difference is geometric.

Consistently, the enthalpy difference (1.21 kcal/mol) and the electronic difference (1.54 kcal/mol) are both close to the Gibbs difference (1.55 kcal/mol), i.e. entropy discriminates the two saddles by only ~0.3 kcal/mol. The preference is an energetic (contact + strain) effect.

This analysis is comparative and descriptive: a 2.3 Å H···H contact is a geometric observation, not a decomposed interaction energy, and no activation-strain or SAPT decomposition was performed.

## 5. What the calculation establishes about the experimental er

The computed ΔΔG‡ (+1.55 kcal/mol, 93.2:6.8) reproduces the experimental 92.5:7.5 (ΔΔG‡ = 1.49 kcal/mol) to 0.06 kcal/mol. What that does and does not establish:

* **Robust:** the *sign* and the *order of magnitude*. R is favoured in the ALPB set (1.55), in the gas-phase set (2.48 → 98.5:1.5) and in r2SCAN-3c/CPCM single points (8.64 kcal/mol, same direction). No method tested reverses the preference.
* **Not robust:** the numerical magnitude. It moves from 1.55 (ALPB) to 2.48 (gas phase) to 8.64 kcal/mol (DFT single points at the GFN2 geometries). The ALPB value agrees with experiment partly by cancellation of semi-empirical error against a crude continuum for a dication in a low-polarity solvent.
* **Sensitivity of the reported number:** a ±0.5 percentage-point change in the experimental er (92.0:8.0 ↔ 93.0:7.0) corresponds to 1.45–1.53 kcal/mol; the calculation lands inside that window, but thermodynamic resampling of the er uncertainty alone is not the dominant error — the method spread is ~7 kcal/mol.
* **Assumption in the mapping:** the experimental er is a bulk enantiomeric ratio, while the two computed species differ only at C27 on a common ring-fusion skeleton. Equating them assumes the observed minor enantiomer is the C27 epimer of the major one. The supplied data do not state which stereocentre defines the reported er, so this mapping is an interpretation, not a verified fact.
* **Kinetic model:** k(R)/k(S) = exp(ΔΔG‡/RT) assumes equal prefactors and irreversible competing closures from one shared intermediate. At 298 K the own-precursor barrier of 17.3 kcal/mol corresponds to t½ ≈ 0.5 s and the common-reference barrier of 20.9 kcal/mol to t½ ≈ 4 min at 1 M standard state, so the closure is kinetically competent on the 12 h timescale, but the absolute barrier is method-dependent and is not compared with a measured rate.

## 6. Methods, backends and action sequence

All quantum chemistry ran through the managed Chemistry MCP layer; no local Python executed a quantum-chemical program.

1. **Structure preparation** (`programmable_analysis`, RDKit 2025.9.5): atom-mapped SMILES → 3D fragments; atom_id ↔ row mapping verified for every molecule (`code/prep_fragments.py`, `outputs/prep_diagnostics.json`).
2. **Catalyst construction and docking** (`programmable_analysis`): distance-restrained placement of PyBOX around Ni, then triflate and substrate docking with soft repulsion (`code/build_ni6.py`, `code/build_cyc2.py`).
3. **Geometry optimisations** (`execute_action` / `submit_action_batch_async`, `optimize_geometry` on `xtb`, GFN2): precatalyst, two monodentate BCB adducts, free BCB, intermediates, products; ALPB(CHCl3) re-optimisations of all pathway states via `submit_native_job` (`xtb --opt --alpb chcl3`).
4. **Relaxed scans** (`execute_action`, `scan_reaction_coordinates` on `pysisyphus` + xtb GFN2/ALPB): r(C9–C27) on both faces (12 steps, 4.10→1.55 Å) and r(C11–N19) (10 steps).
5. **Transition-state searches** (`execute_action`, `locate_transition_state`, pysisyphus rsprfo, `hessian_init=xtb`): both closure saddles, converged.
6. **IRC** (`execute_action`, `trace_intrinsic_reaction_coordinate`, pysisyphus LQA): both saddles, both directions.
7. **Hessians / thermochemistry** (`calculate_hessian` on `xtb` and `submit_native_job` with `--hess --alpb chcl3`): six states, RRHO at 298.15 K; Wiberg bond orders and Mulliken charges from the same runs.
8. **DFT cross-check** (`submit_action_batch_async`, `calculate_energy` on `orca`, r2SCAN-3c/CPCM(CHCl3)): four single points.
9. **Analysis programs** (`submit_analysis_program`, runtime `core`): CIP assignment, stereogenic-centre inventory, contact analysis, mode assignment, metric table.

Key artefacts: geometries in `outputs/geom/`, thermochemistry logs in `outputs/thermo/`, normal modes in `outputs/thermo/vib/`, ORCA outputs in `outputs/dft/`, derived JSON in `outputs/*.json` (notably `final_metrics.json`, `energetics.json`, `geometry_summary.json`, `selectivity_origin_final.json`, `binding_modes.json`, `dft_check.json`, `stereo_identity.json`, `int_stereo.json`, `bond_orders.json`, `mode_assign.json`, `cip_all.json`, `entry_profile.json`).

Program versions: xtb 6.7.1, pysisyphus (managed), ORCA 6.1.1, RDKit 2025.9.5, numpy 2.4.6.

## 7. Validation summary

| Check | Result |
|---|---|
| Minima: imaginary modes > 20 cm⁻¹ | none. INT_F1 4.8, P_S 7.2, epimer 7.8 cm⁻¹; INT_F2 −2.9 and P_R −10.0 cm⁻¹ are below the 20 cm⁻¹ noise threshold |
| Saddles: exactly one significant imaginary mode | TS_R −400.2 cm⁻¹; TS_S −412.8 cm⁻¹ (second root −9.1 cm⁻¹, noise) |
| Mode character | C9–C27 projection −1.285 / −1.252; Ni–O and C–H contributions < 0.09 |
| IRC connectivity | both saddles connect the ring-opened intermediate to their own C27 epimer; no crossing |
| Optimiser convergence | all GFN2 optimisations gradient norm ≤ 5.4×10⁻⁴ Ha/bohr; TS max force 3.7×10⁻⁴ / 1.6×10⁻⁴ Ha/bohr |
| Solvent consistency | geometries, Hessians and free energies all GFN2/ALPB(CHCl3) in the primary set |
| CIP assignment | rdCIPLabeler on 3D-perceived bonds, independent of SMILES tags; determinant criterion agrees |
| Electronic-state preflight | all pathway states charge +2, multiplicity 1, 400 electrons (consistent) |

## 8. Failed or discarded attempts (retained for transparency)

* Two early pysisyphus TS searches exceeded their cycle limit (`job_adde3f6b90b2444e9069914833d8b3e7` for the S face; `job_88e52a87742541d98b4f37b7f588cf65`, `job_7b17b7afffe949fc9d168544b3d4545d` restarts). Their endpoints are unvalidated and were not used; only the converged run `job_5822e30c42184254a43334c5afad2d67` is reported.
* An early S-product geometry lost the C27–H bond during relaxation (C–H 2.19 Å), destroying the stereocentre. It was discarded and rebuilt by reflecting only the C27 hydrogen of the relaxed R product.
* An IRC restart of TS_R with `backward=true` returned forward-only data in one run; the S-face IRC was repeated with both directions enabled.
* The first CIP analysis returned a `Mol.__init__`/conformer error and a NaN failure in the bond-order writer; both were repaired and re-run (the JSON validator rejects non-finite numbers, so absent Wiberg pairs are now reported as `null`).

## 9. Principal limitations

1. Semi-empirical (GFN2-xTB) energies and Hessians; the absolute barriers are not DFT values.
2. One conformer per state; no conformer ensemble, no ligand tBu rotamer scan, no substrate phenyl/imidazole rotation scan.
3. Both triflates treated as outer-sphere in the pathway model; the resting-state binding analysis is a separate neutral model and is not on the same energy scale.
4. Substrate poses were seeded from the triplet Ni(L)(OTf)2 geometry used as a rigid docking scaffold; all pathway states were subsequently re-optimised in GFN2/ALPB, so the scaffold affects only the starting conformer.
5. No explicit solvent, no counterion, ALPB continuum only, for a dication in CHCl3.
6. The N-attack/ring-opening step has no located saddle; the rate-determining assignment rests on the closure barrier being the only saddle on the path.
7. The DFT cross-check uses unrelaxed GFN2 geometries and no DFT frequencies, so its 8.64 kcal/mol is directional only.
8. The mapping of the bulk experimental er onto a single C27 epimeric pair is an assumption.