# Case 06 — Pd/L-pyroglutamic-acid olefination: N-configuration selectivity and configurational stability

## 0. Scope, systems, and conventions

**Chemical system.** Racemic substrate **S** (N-(pyridin-2-yl) tribenzo[b,d,f]azepine with one meta-CF3; C24H15F3N2) undergoes homogeneous Pd-catalyzed C–H olefination with tert-butyl acrylate **A** under Pd(OAc)2 (10 mol %) / L-pyroglutamic acid (20 mol %) / AgNO3 (2 equiv) in CH3CN at 90 °C (363.15 K) for 36 h, giving product **P** (E-alkenylated at the N-adjacent carbon of the outer ring opposite the CF3 ring) in 82 % yield and 95 % ee (PI2–PI3). The stereogenic element is the pyramidalized, three-coordinate azepine nitrogen; S is supplied as an equal mixture of its two mirror-image N-configurations.

**Three distinct conditions are retained throughout and never silently equated (PI4):**
- Catalytic reaction: CH3CN, 363.15 K, 36 h.
- Isolated-S interconversion comparison: CH3CN, 353.15 K.
- Isolated-P interconversion comparison: n-octane, 398.15 K.

**Stereochemical labels.** The two N-configurations are labeled **A** and **B** by the signed determinant of the three N-substituent bond vectors (N_det = (C2−N1)·[(C8−N1)×(Cj−N1)], Cj = C29 in S, C38 in P): config A has N_det > 0, config B N_det < 0. This label is applied consistently to reactant complexes, transition states, palladacycles, and isolated-molecule minima (route-identity audit, job_060e8ccc551043b1a396ff7530260d4d). Mirror-image relationships were verified numerically (mirror RMSD 0.00109 Å for S, 0.0193 Å for P; job_15d816f5107244d6a91d0695f5b49762).

**Energy definitions.**
- *Electronic energy* E_elec: SCF total energy (no thermal terms).
- *Gibbs energy* G: E_elec + ZPE + thermal enthalpy − T·S, with quasi-rigid-rotor/harmonic-oscillator (qRRHO) treatment of low frequencies. Two qRRHO variants were used and are labeled per result: **Grimme qh-S** (cutoff 100 cm⁻¹, free-rotor inertia model applied globally) for all reported Gibbs energies, and **Head-Gordon qh-H** (cutoff 100 cm⁻¹) computed in parallel for comparison. GoodVibes settings: frequency/ZPE scale 1.0, solution standard state 1 mol L⁻¹, no symmetry correction, imaginary modes below 50 cm⁻¹ inverted and treated as real (declared approximation for floppy torsional saddles).
- *Activation Gibbs energy* ΔG‡ = G(TS) − G(reactant reference) at the stated T; *reaction Gibbs energy* ΔG_rxn = G(products) − G(reactants) for the balanced component inventory.
- Solvation: ALPB for GFN2-xTB; CPCM for r2SCAN-3c (acetonitrile for S/CMD, n-octane for P; octane modeled with the CPCM octane parameter set; the GFN2 P saddle used ALPB hexadecane as the nearest available nonpolar alkane — declared approximation).

**Component inventory and common reference (CMD routes).** Each route uses the identical 67-atom assembly: Pd(II) center + L-pyroglutamate (deprotonated ligand) + acetate + substrate S (43 atoms, N1 = azepine N, N3 = pyridine N, C28 = reacting aryl carbon). Reactant complex (RC) = N3(pyridine)-bound Pd(pgl)(OAc)·S; product = six-membered palladacycle (Pd–C28 bond) + HOAc, with the cleaved proton transferred to the acetate carbonyl oxygen O61. Both routes are balanced (same atoms, same charge 0, same multiplicity 1); all energies are referenced to the respective RC. Full catalyst turnover (olefin insertion, β-H elimination, reoxidation) is explicitly out of scope.

## 1. Result 1 — Two N-configurations mapped to connected productive routes A and B

**Mechanism identified.** Concerted metalation–deprotonation (CMD): the pyridine N3 of S binds Pd; the acetate ligand abstracts the C28–H proton through a six-membered cyclic TS while the Pd–C28 bond forms, releasing HOAc and closing a six-membered palladacycle.

**States (all charge 0, singlet; geometries retained under the cited job directories):**

| State | Route A | Route B |
|---|---|---|
| Reactant complex | ST_rcA (N_det +1.464) — job_f3a2dbe8cce74fd890d2863e5c324484 | ST_rcB (N_det −1.272) — job_f10f630318c446109ad563e7e64d5cfa |
| CMD transition state | ST_tsA — job_9c53e6bc43e0479a85a3f009fb3de693 | ST_tsB — job_2d20d91797e342be8bdd7f93860bf274 |
| Palladacycle + HOAc | ST_prodA3 (N_det −0.771) — job_ed5e266c62cc4bb6817313d59817d177 | ST_prodB (N_det +1.282) — job_16853b5c57694db7813d562b0796ec86 |

**Validation.**
- *Minima*: all RC/product geometries converged (xtb GFN2/ALPB, tight optimization) and have no imaginary frequencies.
- *TSs*: exactly one imaginary mode each — tsA −743.61 cm⁻¹ (projection 0.949 onto C28–H66 stretch), tsB −654.71 cm⁻¹ (projection 0.939 onto H66–O61 transfer); chemical assignment confirms the CMD proton-transfer coordinate (job_a7cb97956cb342e087f6d31b086779da).
- *Connectivity*: IRC/endpoint audit (job_fe51169865db4be2a2fc34d97dc760a7) — tsB forward displacement relaxes to rcB (RMSD 0.131 Å), reverse to prodB (RMSD 0.016 Å); route-identity matching confirms the same N-configuration label through each route (N-det sign retained in the palladacycle framework; the sign convention flips between free-S and palladacycle descriptors because Cj rehybridizes, but the heavy-atom RMSD matching to the mirror-related cyclo structures is unambiguous).
- *Configurational retention through CMD*: prodA/prodB are mirror-related palladacycles, i.e., CMD does not itself invert the N-configuration.

**Key Gibbs energies (GFN2-xTB/ALPB(MeCN), qh-S, 363.15 K, 1 mol L⁻¹; job_8104556150ca4655bed229c54bbd7a45, evidence_collection job_4d08caa8a5404f14ac5b38242a7d813f):**

| Quantity | Route A | Route B |
|---|---|---|
| ΔG‡ (CMD, vs RC) | **+30.90 kcal/mol** | **+29.45 kcal/mol** |
| ΔG_rxn (palladacycle+HOAc vs RC) | +23.94 kcal/mol | +18.91 kcal/mol |

The CMD step is endergonic in both routes; this is expected for the isolated metalation step (HOAc release, ring strain) and does not represent the overall catalytic reaction, which is driven by the subsequent olefin insertion/elimination and Ag(I)-assisted turnover (out of scope). The *relative* energetics between routes are the meaningful selectivity observable.

## 2. Result 2 — Configuration-distinguishing step and its relation to enrichment

The productive step that distinguishes the two N-configurations is the **acetate-assisted CMD C28–H cleavage** (the only configuration-sensitive elementary step modeled; RC formation is a pre-equilibrium).

**Matched activation Gibbs energies (same inventory, same T = 363.15 K, same solvent):**

| Method | ΔG‡_A | ΔG‡_B | ΔΔG‡ (A−B) | k_A/k_B | ee implied by CMD branching alone |
|---|---|---|---|---|---|
| GFN2-xTB/ALPB qh-S | 30.90 | 29.45 | **+1.45 kcal/mol** | 0.134 | 76.4 % |
| Composite r2SCAN-3c//GFN2 (CPCM MeCN electronic + GFN2 qh-S thermal) | 24.02 | 23.27 | **+0.75 kcal/mol** | 0.353 | 47.8 % |

Both levels agree that **route B (N-config B) is favored**. The implied ee is computed from the branching ratio, ee = (k_B−k_A)/(k_B+k_A), *without* assuming the observed ee. To reproduce 95 % ee from CMD branching alone would require ΔΔG‡ = **2.64 kcal/mol** (ratio 39:1) at 363.15 K.

**Conclusion (supported inference):** CMD selectivity alone *partially* supports the observed enrichment — it predicts the correct major configuration (B) but only 48–76 % ee, below the observed 95 %. The gap is consistent with a dynamic kinetic resolution (DKR) in which rapid S racemization (Result 3) continuously replenishes the favored configuration, amplifying the effective selectivity beyond the single-step branching ratio. A full coupled DKR/catalytic-cycle model is not constructed here and is declared unresolved.

## 3. Result 3 — Configurational interconversion of isolated S (MeCN, 353.15 K)

**Coordinate identification (alternatives compared).**
1. *Pure N-inversion* (planarization of the azepine N with the biaryl framework fixed): GFN2 N-dihedral scans show a shallow ridge (+6–10 kcal), and the r2SCAN-3c planar-N structure of P has exactly one imaginary mode (−214.51 cm⁻¹) whose displacement is **tert-butyl methyl rotation** (N1 displacement 0.0006), not N-inversion (job_c800dc5be8bd401f86986b57854b7826, mode audit EV_p_planarn_mode). Pure N-inversion is therefore **falsified** as the enantiomerization TS.
2. *Concerted biaryl ring-flip*: reversal of the two outer-ring dihedrals C8–C17–C18–C23 and C18–C23–C24–Cj through ~0° with concomitant N planarization. A GFN2/ALPB concerted relaxed scan connects the two enantiomer basins (confA ↔ confB) through a planar-central-ring maximum (frame 23). This is the accepted enantiomerization coordinate.

**Minima.** confA and confB of S are true mirror images (mirror RMSD 0.00109 Å), degenerate to −2.46×10⁻⁵ kcal/mol at r2SCAN-3c/CPCM(MeCN) with GoodVibes qh-S at 353.15 K: G(confA) = −1332.182675 Eh (MET_G_min_S). Both are validated minima (no imaginary frequencies).

**Saddle characterization.** The GFN2 scan maximum (frame 23) has exactly **one imaginary frequency, −26.67 cm⁻¹** (GFN2/ALPB MeCN Hessian, job_01bede48ce97422680475e6c64344b7f), a floppy biaryl-torsion mode consistent with the ring-flip coordinate. Caveat: this is a constrained-scan maximum, not a fully optimized saddle (xtb warns "Hessian on incompletely optimized geometry").

**Composite barrier (declared lower bound).**
G_TS = E_elec[r2SCAN-3c/CPCM(MeCN) @ GFN2 f23] + (G_qh-S[GFN2 f23] − E_elec[GFN2 f23]).
- E_elec barrier: **+23.90 kcal/mol** (r2SCAN-3c profile: f00 +3.28 → f18 +15.16 → f20 +18.07 → f21 +19.66 → f22 +21.54 → f23 +23.90 → f24 +13.69 kcal; smooth, no bond-stretch artifacts; 16 SP jobs, analysis job_209a6cb8d83d4c71b45893e1a7d119d2).
- **ΔG‡_inv(S) = +15.30 kcal/mol at 353.15 K in MeCN** (job_efae25c1eb59462e98be405c81fda32c; thermal correction −8.6 kcal from the floppy ring-flip entropy).

**Persistence assessment.** Eyring k = (k_BT/h)exp(−ΔG‡/RT) gives k ≈ 2.5×10³ s⁻¹, ee-decay half-life ≈ 1.4×10⁻⁴ s (job_c427709baf874b02ab74f414113b8b7e). S is therefore **configurationally labile** on any experimental timescale at 353.15 K — fully consistent with the observed recovered-S ee = 0 % at 6/12/24/36 h (PI5). Even if the true barrier is ~10 kcal/mol higher (see §5), S racemization remains fast relative to the 36 h reaction.

**Limitation.** A clean r2SCAN-3c ring-flip TS could not be converged: OptTS searches (v4/v5) wandered on the flat PES, climbing to ~+29 kcal/mol electronic before stalling (job_295eba3a59c04110a708e9bb6577d762, cancelled at cycle 104, MAXgrad 0.0037 vs tol 0.0003, 1–2 fluctuating negative eigenvalues). This *corroborates* that the composite GFN2-geometry barrier is an underestimate, but does not yield a validated DFT saddle. NEB attempts failed (IDPP bond-stretch; restart spring-force runaway, diagnosed in input.NEB.log and cancelled).

## 4. Result 4 — Configurational interconversion of isolated P (n-octane, 398.15 K)

The same ring-flip coordinate applies (the E-alkenyl/tBu ester substituent does not change the enantiomerization mechanism; the planar-N alternative is falsified as in §3).

**Minima.** confA/confB of P are true mirrors (RMSD 0.0193 Å), degenerate to +4.6×10⁻⁴ kcal/mol; G(confA) = −1755.199199 Eh at r2SCAN-3c/CPCM(octane), qh-S, 398.15 K (MET_G_min_P).

**Saddle.** GFN2/ALPB(hexadecane) f23 Hessian: one imaginary mode **−25.20 cm⁻¹** (job_7ec8799e039e4ffca96a4f8eb3e8e1c4). Composite r2SCAN-3c/CPCM(octane) profile: f00 +4.91 → f18 +17.05 → f20 +20.09 → f21 +21.43 → f22 +23.35 → f23 +25.96 → f24 +24.52 kcal.

- E_elec barrier: **+25.96 kcal/mol**.
- **ΔG‡_inv(P) = +14.63 kcal/mol at 398.15 K in n-octane** (thermal correction −11.3 kcal; job_efae25c1eb59462e98be405c81fda32c).

**S vs P comparison (distinct conditions retained).** S: +15.30 kcal/mol at 353.15 K/MeCN; P: +14.63 kcal/mol at 398.15 K/octane. These are *different* solvent/temperature definitions; no same-condition rate ordering is asserted. At their respective stated conditions the composite Eyring rates are k(S) ≈ 2.5×10³ s⁻¹ and k(P) ≈ 7.8×10⁴ s⁻¹ (ee half-lives ~10⁻⁴ s and ~4×10⁻⁶ s).

**Critical discrepancy (declared, not hidden).** Using the P composite barrier at the PI5 heating temperatures (100–130 °C, barrier treated as T-independent) predicts ee after 2 h = **0 % at all four temperatures**, whereas the observed values are **95/94/92/87 %**. The composite barrier therefore **underestimates the true P enantiomerization barrier by roughly 15–20 kcal/mol**; the observed retention implies a Gibbs barrier of order **28–30 kcal/mol**. The S OptTS climb to ~+29 kcal electronic independently indicates the GFN2-geometry composite is too low. The composite values are reported as **method-limited lower bounds**, not as quantitative predictions of P stability.

## 5. Result 5 — Integration: enrichment and retention

**Supported inference.**
1. CMD is configuration-selective for route B (ΔΔG‡ +0.75 to +1.45 kcal/mol, both methods agree on direction).
2. Isolated S racemizes rapidly (composite ΔG‡ ~15 kcal/mol; observed ee = 0 % at all times). The two N-configurations interconvert far faster than they are consumed, so the substrate pool is continuously re-equilibrated — the qualitative prerequisite for **dynamic kinetic resolution** funneling racemic S into the favored route-B product. This explains why the product ee (95 %) can exceed the single-step CMD branching ee (48–76 %) and why recovered S is racemic.
3. The product retains its configuration because its enantiomerization barrier is much higher than the substrate's under reaction/workup conditions — the *direction* (P more persistent than S) is supported by the observed retention, but **not** by the composite numbers, which fail quantitatively (see §4).

**What is NOT established (unresolved).**
- No clean, fully optimized r2SCAN-3c ring-flip TS for S or P (OptTS wandering/collapse; NEB pathologies). Composite barriers are lower bounds.
- The composite P barrier does not reproduce the observed P ee retention; a ~15–20 kcal/mol correction is inferred from experiment, not computed.
- CMD branching alone gives 48–76 % ee, below 95 %; a complete quantitative DKR model (coupled racemization + selective turnover, full catalytic cycle including olefin insertion, β-H elimination, Ag-assisted reoxidation) is beyond the independent-step scope.
- The CMD-step thermodynamics are endergonic and represent only the metalation step, not the overall olefination.
- S and P interconversion comparisons retain different solvent/T definitions; no same-condition rate ordering is claimed.

## 6. Methods summary and validation record

| Layer | Method | Use |
|---|---|---|
| Semiempirical | GFN2-xTB / ALPB (MeCN or hexadecane) | CMD RC/TS/product optimization, IRC, Hessians; enantiomer minima scans; ring-flip concerted scans; f23 Hessians |
| DFT | r2SCAN-3c / CPCM (MeCN or octane), DEFGRID3, TightSCF | Enantiomer minima re-optimization; 16 composite SP energies; OptTS attempts (not converged) |
| Thermochemistry | GoodVibes qh-S (Grimme, 100 cm⁻¹, free-rotor inertia) and qh-H (Head-Gordon, 100 cm⁻¹); 1 mol L⁻¹; scale 1; invert <50 cm⁻¹ | All Gibbs energies; imaginary-mode inversion for floppy saddles declared |
| Kinetics | Eyring k=(k_BT/h)exp(−ΔG‡/RT); ee decay 2k; t½(ee)=ln2/(2k) | Persistence estimates; branching ee |

All calculations were executed as managed Chemistry-MCP jobs (native ORCA/xtb/GoodVibes/pysisyphus actions and programmable analysis jobs); every reported number is read from a retained job output (see `report/results.json` evidence entries EV_* with native_input/native_output paths and job IDs). Validation evidence: TS imaginary-mode projections (EV_cmd_imag), IRC endpoint RMSDs (EV_cmd_irc), route-identity N-det/RMSD matching (EV_route_identity), mirror checks (EV_mirror), f23 single-imaginary Hessians (EV_gfn2_f23_hess), planar-N mode falsification (EV_p_planarn_mode). Infrastructure note: two OptTS v4 jobs were killed by a shared-disk-full condition (exit −9) and resubmitted under new keys after the disk was freed; all such events are logged in `research/working_log.md`.

**Bottom line.** The independent calculations establish (i) two connected, validated CMD routes with route B favored by 0.75–1.45 kcal/mol, (ii) a ring-flip (not N-inversion) enantiomerization coordinate with composite lower-bound Gibbs barriers of +15.3 (S, 353.15 K/MeCN) and +14.6 (P, 398.15 K/octane) kcal/mol, and (iii) a qualitative DKR picture consistent with racemic-S consumption and 95 % ee product. They do **not** quantitatively reproduce the 95 % ee from CMD branching alone, nor the P configurational retention from the composite barrier; both gaps are declared with their inferred magnitudes rather than concealed.