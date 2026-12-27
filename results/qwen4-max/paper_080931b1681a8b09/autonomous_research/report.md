# Ni(OTf)₂/(S,S)-tBu-PyBOX-catalyzed benzothiazole + acylimidazole-bicyclobutane cycloaddition: mechanism, stereochemistry and selectivity

**Case:** case_08. **Conditions modeled:** CHCl₃, 25 °C (298.15 K), N₂; supplied observation 75% NMR yield, er 92.5:7.5 (PI4).

## 1. Summary of conclusions

- **Mechanism.** Ni(II) acts as a chiral Lewis acid. The catalyst fragment `[Ni((S,S)-tBu-PyBOX)(OTf)]⁺` binds the acylimidazole nitrogen N5 of the bicyclobutane (BCB) reactant. Benzothiazole N19 attacks the phenyl-bearing BCB bridgehead C11 (N19–C11 forms), the central BCB C9–C11 bond breaks, and a **ring-opened zwitterionic intermediate** is produced: a C9 enolate nucleophile and a C27 benzothiazolium electrophile. **Ring closure forms the C27–C9 bond**, giving the saturated CH (product atom_id 27) bonded to S, N and the acyl-quaternary carbon, exactly the PI4 connectivity.
- **Stereo prediction (tentative).** The computed catalyst-bound **(27R)** product complex (cage 9S,11S) is far more stable than the (27S) complex and R closure is exergonic, pointing to **27R** as the major enantiomer on thermodynamic grounds. However the computed *kinetic* closure barrier is **higher for R** than for S, so the assignment is **not kinetically confirmed** and is method-sensitive.
- **Selectivity origin.** The pathways differ in **Ni coordination mode and enolate development**, not in a single tert-butyl clash. The R pathway adopts a tighter Ni–N5 chelate that suppresses the C9 enolate, stabilizes the intermediate, but raises the closure barrier and brings more ligand contacts to the reacting fragment.
- **Agreement with experiment.** er 92.5:7.5 implies ΔΔG‡ ≈ **1.49 kcal/mol**. The calculations do **not** quantitatively reproduce this (computed barrier difference +5.8 kcal/mol; product-complex gap −88.8 kcal/mol). The result is qualitatively informative only.

## 2. Models, conditions and definitions

| Model | Use | Method | Solvent | T | State |
|---|---|---|---|---|---|
| M_gfn2 | all catalyst-bound complexes, scans, Hessians, charges | GFN2-xTB (xtb 6.7.1), ALPB | CHCl₃ | 298.15 K (etemp 300) | charge +1, singlet (uhf 0) |
| M_r2scan3c | free product enantiomers | r2SCAN-3c composite DFT (ORCA), CPCM, DEFGRID3, TightSCF | CHCl₃ | 298.15 K | charge 0, singlet |
| M_stereo | R/S assignment | RDKit rdCIPLabeler on mapped SMILES + 3D conformer (native atom order) | — | — | — |

**Energy definitions.** *E* = electronic (SCF) energy; *H* = E + ZPE + thermal enthalpy correction; *G* = H − T·S (RRHO at 298.15 K), as printed by xtb/ORCA. Conversion 1 Eh = 627.509474 kcal/mol; RT = 0.5925 kcal/mol. Standard state: implicit-solvent ideal-gas RRHO (xtb default low-frequency treatment; **no quasi-RRHO cutoff applied**). Component inventory for complexes: Ni + (S,S)-tBu-PyBOX (L) + one OTf + the organic fragment (106 atoms, charge +1). Free products: 46 atoms, charge 0.

**Atom mapping (complexes).** Index 0 = Ni; L heavy atoms 1–24 (H 25–51); OTf 52–59; product heavy atom_id *i* → index 59+*i* (C27=86, C9=68, C11=70, N19=78, S26=85, N5=64, O8=67); product H 87–105. Free product: atom_id *i* → index *i*−1 (C27=26).

**Common reference.** Barriers are referenced to each pathway's own ring-opened intermediate (int_S / int_R). Product/intermediate differences use the same GFN2/ALPB level. Free-product enantiomer comparison uses r2SCAN-3c/CPCM.

## 3. Key computed states (GFN2/ALPB CHCl₃, +1 singlet)

| State | E (Eh) | G (Eh) | #imag | Character |
|---|---|---|---|---|
| int_S | −180.657680 | −179.938732 | 0 | ring-opened zwitterion, C27–C9 4.43 Å, enolate C9–C7 1.34 Å |
| int_R | −180.757053 | −180.035504 | 0 | ring-opened, mirror cage, tighter Ni–N5 1.92 Å, C9–C7 1.48 Å |
| TS_S_scan (p19) | −180.627187 | — | — | closure TS region, d(C27–C9)=2.00 Å (scan max) |
| TS_R_scan (q18) | −180.717312 | — | — | closure TS region, d(C27–C9)=2.10 Å (scan max) |
| prod_S | −180.641525 | −179.920749 | 0 | closed 9R,11R,27S, C27–C9 1.58 Å |
| prod_R | −180.784106 | −180.062288 | 0 | closed 9S,11S,27R, C27–C9 1.53 Å |

Free products (r2SCAN-3c/CPCM, 0 singlet, converged, 0 imag): P_R (9S,11S,27R) G = −1486.86156242 Eh; P_S (9R,11R,27S) G = −1486.86350991 Eh. **These are exact enantiomers**; their 1.22 kcal/mol gap is conformational noise.

## 4. Mechanism and bond reorganization

The characterized ring-opened intermediates (int_S, int_R) show the diagnostic bond pattern of a strain-release, dual-nucleophile cycloaddition:

- **N19–C11 formed** (1.467 Å): benzothiazole nitrogen adds to the phenyl-bearing BCB bridgehead.
- **C9–C11 broken** (2.15 Å): the central BCB bond is cleaved (strain release); the two quaternary centers are now linked only through the two CH₂ bridges (C10, C18), matching PI4 ("no direct bond between those quaternary carbons").
- **C9 enolate** (C9–C7 1.34 Å in int_S, C7–O8 1.39 Å): the acyl-bearing bridgehead becomes a nucleophilic enolate carbon.
- **C27 benzothiazolium ylide** (C27–N19 1.32 Å, C27–S26 1.68 Å, C27–H 1.07 Å, planar 3-coordinate): the electrophilic carbon that will become the saturated CH.

**Ring closure** (chained constrained scans of d(C27–C9) from 3.90 → 1.50 Å, 25 points each) forms the C27–C9 bond. C27 becomes 4-coordinate near d ≈ 1.9 Å (S: p20; R: q20). The S profile rises smoothly to a maximum at p19 (d = 2.00 Å, +19.18 kcal vs p00) then falls to the closed product; the R profile peaks at q18 (d = 2.10 Å) with a conformational drop at q19. The aryl–S and aryl–N connections are retained throughout. This reproduces the supplied cycloadduct graph.

Ni remains bound to acylimidazole N5 (≈2.1 Å) and OTf oxygen (≈1.7–1.9 Å) during closure; benzothiazole N19 is **not** Ni-bound (5–7 Å). The initial BCB ring-opening TS was not separately located (see Unresolved).

## 5. Activation requirements

Barriers are **constrained-scan maxima** (upper bounds on the true saddle), referenced to each pathway's intermediate:

- **S closure:** E(TS_S_scan) − E(int_S) = **19.14 kcal/mol** (electronic).
- **R closure:** E(TS_R_scan) − E(int_R) = **24.94 kcal/mol** (electronic).
- **Difference (R − S): +5.80 kcal/mol** — R closure has the higher barrier from its own intermediate. Applying each intermediate's thermal G-correction to its scan TS gives the same approximate Gibbs difference (TS vibrational correction not computed).

Closure thermodynamics: G(prod_S) − G(int_S) = **+11.28 kcal/mol** (S slightly endergonic); G(prod_R) − G(int_R) = **−16.81 kcal/mol** (R exergonic).

**Validation caveat.** A Sella eigenvector-following TS search from p19 failed (process-group memory ~40 GB exceeded the 8 GB job limit after ~1680 force calls); the R TS search was cancelled. No frequency-validated saddle (one imaginary mode) or IRC was obtained. Earlier NEB attempts also failed (SCC nonconvergence on corrupted endpoints). The barriers above are therefore profile-based estimates, not validated TS Gibbs energies.

## 6. Stereochemistry prediction

The free products are enantiomers, so selectivity must arise in the **catalyst-bound diastereomeric** states. Two indicators were computed:

1. **Thermodynamic:** the (27R)-product complex is more stable than (27S) by **88.8 kcal/mol** (G, R − S), and R closure is exergonic while S closure is endergonic. This favors **27R**.
2. **Kinetic:** the R closure barrier is **5.8 kcal/mol higher** than S, which would favor **27S**.

These disagree in sense. The thermodynamic gap (88.8 kcal/mol) is implausibly large for diastereomeric complexes of enantiomeric products and is attributed to GFN2 systematic error plus unbalanced conformer sampling; it was not refined by DFT on the complexes. **The prediction of 27R rests on the (method-sensitive) thermodynamics and is tentative; it is not confirmed by a validated stereodetermining ΔΔG‡.** The correctly mapped activation difference is reported with subtraction order R − S = +5.80 kcal/mol (metric m_ddG_act_RminusS).

## 7. Physical origin of selectivity (comparative R/S data)

| Quantity | S pathway | R pathway |
|---|---|---|
| Ni–N5 (intermediate / TS) | 2.06 / 2.16 Å | 1.92 / 1.90 Å (tighter) |
| Ni–O8 (intermediate / TS) | 2.52 / 2.60 Å | 3.91 / 3.96 Å (O8 pulled away) |
| C9–C7 (enolate) at TS | 1.384 Å (enolate developed) | 1.559 Å (sp3-like, not developed) |
| Mulliken q(C9) at TS | +0.007 e (nucleophilic) | +0.105 e |
| Mulliken q(O8) at TS | −0.113 e | −0.388 e (ketone-like) |
| Ligand contacts <4 Å to reacting fragment at TS | 1 | 8 (closest H 2.69 Å) |
| Intermediate G (R − S) | reference | −60.7 kcal/mol (deeper well) |

**Interpretation.** The chiral PyBOX pocket differentiates the two enolate geometries. The S pathway keeps O8 near Ni and develops a reactive C9 enolate with minimal ligand crowding, giving a lower closure barrier. The R pathway adopts a tighter Ni–N5 chelate that withdraws O8, suppresses enolate formation (C9 more positive, O8 more negative), stabilizes the ring-opened intermediate by ~61 kcal/mol, but raises the closure barrier and increases ligand–substrate contacts. The discrimination is **coordination/electrostatic (enolate stabilization) plus distributed steric crowding**, not a single direct tert-butyl clash (no tBu contact <4 Å dominates). Mulliken charges are qualitative, method-dependent indicators.

## 8. Assessment of experimental er 92.5:7.5

er = 12.33 ⇒ ΔΔG‡_exp = RT ln(12.33) = **1.49 kcal/mol** at 298.15 K (assuming a single irreversible stereodetermining step / Curtin–Hammett). The computed closure-barrier difference (+5.8 kcal/mol, favoring S kinetically) and product-complex gap (−88.8 kcal/mol, favoring R thermodynamically) are both far larger in magnitude than 1.49 kcal/mol and opposite in kinetic sense. **The calculations establish that the catalyst differentiates the pathways through coordination/enolate geometry, but do not quantitatively reproduce the experimental er or its sign with confidence.** The 75% NMR yield and er are supplied observations; no experimental er uncertainty is provided, and the computation cannot validate it.

## 9. Limitations and unresolved issues

- No validated stereodetermining TS (Sella memory failure); barriers are scan maxima.
- Kinetic vs thermodynamic stereo indicators disagree; 27R assignment tentative.
- GFN2 product-complex gap (88.8 kcal/mol) implausibly large; not DFT-refined; limited conformer sampling.
- Initial BCB ring-opening / N19-addition TS not separately located.
- Single Ni(N5) singlet binding mode used; alternative modes and spin states not exhaustively screened.
- Default RRHO low-frequency treatment (no quasi-RRHO); entropy uncertainty in absolute G.
- R scan conformational discontinuity (q18→q19); TS region taken at q18.
- Experimental er (1.49 kcal/mol) not quantitatively reproduced.

## 10. Provenance

All energies from managed xtb/ORCA jobs; structures, scan profiles, Hessians, charges and comparative analyses are retained under `outputs/` and `outputs/execution_jobs/`. Supplied observations (PI4) are from `data/facts_and_conditions.json`. Failed NEB and Sella TS attempts are recorded as evidence (ev_neb_failed, ev_ts_search_failed). See `report/results.json` for the full machine-readable metric/evidence/claim graph.