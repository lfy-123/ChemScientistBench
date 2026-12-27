# WG-1: molecular states and relaxation relationships behind the separated absorption and emission bands

**Question addressed.** What structural and electronic account explains WG-1's separated absorption and emission bands and its environment-sensitive optical behaviour, and what molecular states and relaxation relationships connect the observations to the two required models (1,2-ethanediol solution and isolated molecule)?

**What was and was not computed.** All optical and structural statements below come from calculations performed in this study: ten production and cross-check TD-DFT single points (four on the two optimized ground states, two on the two relaxed S1 states, two cross-geometry emission single points, two native-B3LYP cross-checks and two at the final geometry of the cancelled isolated branch), two ground-state optimizations, three excited-state geometry optimizations (root-1 in each model, root-2 in the solution model) plus one that was cancelled after 42 cycles, three fixed-geometry SMD dielectric probes, twelve fixed-geometry CPCM dielectric-scan single points, nine single points repeated under the alternative LR-CPCM continuum condition, four benzene method-validation pilots, two transient-spectrum pilots, one solvent-availability probe and one continuum-syntax capability probe, plus thirty managed analysis programs that parse the ORCA logs — among them the singlet–triplet gaps of §6.3, which every production run printed alongside its singlet block. Every quantity is traceable to a file path in `report/results.json`. Nothing in the narrative is a supplied observation or a plan. The experimental numbers quoted from the task input (absorption at 582 nm, fluorescence at 710 nm in glycerol; stronger fluorescence in glycerol than in PBS; enhanced emission at 650 and 710 nm in ethanol/petroleum ether 1:9) are used only as context and are explicitly *not* predicted here.

**One convention that applies to every optical number below.** ORCA's LR-CPCM continuum has two forms: the **equilibrium** form (static dielectric constant ε) is used whenever analytic gradients are requested, and the **non-equilibrium** form (optical constant ε∞ = n²) is the default for a vertical excitation energy in a single point. Both excited-state optimizations therefore ran under the equilibrium condition, while the standalone optical single points defaulted to the non-equilibrium condition. The condition actually used in each run was read back from the log line `LR-CPCM (equilibrium)` / `LR-CPCM (non-equilibrium)`, and the alternative condition was then computed explicitly with `%tddft CPCMEQ true`. Where a number is quoted out of a relaxed geometry, the **equilibrium** value is the matched one, because that is the condition in which that geometry was optimized; the vertical absorption is quoted in the **non-equilibrium** condition, because that is the Franck–Condon absorption. §4 and §6.1 give both.

---

## 1. The account in one paragraph

WG-1 is a closed-shell monocation built on an N-ethyl, gem-dimethyl benzoindolium unit with an E-configured styryl bridge. In the 1,2-ethanediol solution model the absorption response is carried by **one dominant excitation**: a HOMO(202a) → LUMO(203a) transition of the indolium–styryl chromophore (2.0194 eV, 16287.7 cm⁻¹, 614.0 nm, f = 1.0113, transition dipole 11.49 D), with a second, higher excitation of the same leading orbital pair but a 201a → 203a configuration (2.3525 eV, 527.0 nm, f = 1.2794) that carries a long-range indolium → triphenylamine charge transfer. The emission comes from the **relaxed S1 of the same model**: the root-1 transition evaluated at the converged excited-state geometry gives 1.5766 eV (12716.1 cm⁻¹, 786.4 nm, f = 1.5870, 16.29 D) in the continuum condition in which that geometry was actually optimized, or 1.6631 eV (745.5 nm, f = 1.2476, 14.06 D) in the default non-equilibrium condition of a standalone single point. The separation between the two bands is therefore not a difference of electronic states and not a ground-state orbital gap; it is the geometry change between S0 and S1 — a quinoidal-type bond-length redistribution along the indolium–styryl axis plus torsional relaxation of the amine arms — which lowers the excitation energy of the relaxed state by 0.4428 eV (3571.6 cm⁻¹, +172.4 nm) in the matched pairing, or 0.3563 eV (+131.5 nm) if both transitions are taken in the non-equilibrium condition. The isolated-molecule model does not merely shift these numbers: there the lowest excitation is itself a long-range indolium → triphenylamine charge-transfer state (1.1246 eV, 1102.5 nm, f = 0.3992), and its **own** relaxed S1 — which was computed here, not assumed — emits at 0.3277 eV (3783.3 nm) with an oscillator strength of 1.3 × 10⁻⁴, i.e. is essentially dipole-forbidden, against f = 1.5870 for the solution-model emission in the matched condition (a factor of 12403). The two environments therefore contain optically different states at the absorbing *and* at the relaxed geometry, even though the leading orbital pair 202a → 203a is the same in both; an independent measure agrees: the singlet–triplet gap, which vanishes in the charge-transfer limit, is 0.4701 eV for the solution model's absorbing state against 0.1723 eV for the isolated one, and collapses to 2.1 cm⁻¹ at the isolated model's relaxed state (§6.3). The solution model additionally has a **second** relaxed excited-state branch — a charge-transfer state that is weakly allowed (f = 0.0127) and 0.135 eV above the emitting branch at its own relaxed geometry — so the emitting branch is the lowest and by far the strongest there, but it is not the only one. The equivalent branch of the isolated model was started and **cancelled**; its saved record shows that it ran down into a near-degenerate, essentially dark pair of states at an optimization-path geometry (§4.5), so no isolated counterpart of that second branch is claimed — an evidenced refusal, not missing data. The experimentally observed environment-sensitive *intensity* changes remain unexplained: glycerol is not in the available implicit-solvent set and no rate, viscosity or aggregation model was computed.

---

## 2. Species, method and validation

**Species.** The supplied graph was retained unchanged: 109 atoms, C₅₆H₅₀N₃⁺, net charge +1, closed shell (multiplicity 1) in every calculation, and the E configuration of the styryl double bond preserved in every optimized structure. The optimized S0 structures are the common starting point of all optical work, so that the two environments are compared on one electronic-state description.

**Method.** LibXC(B3LYP)/def2-SVP/D3BJ with RIJCOSX and TightSCF, in two environments: SMD implicit solvation (`SMDsolvent "1,2-ethanediol"`) as the solution model, and the identical input without a continuum block as the isolated molecule.

**Why LibXC(B3LYP).** ORCA 6.1.1 cannot differentiate the native B3LYP or wB97X-D3BJ exchange functional in an excited-state gradient ("Third functional derivative of a B88 exchange-containing functional requested … Please, use the LibXC version"; and for wB97X-D3BJ "Error: Invalid or unknown value for Exchange in DFT GXC"). Benzene pilots show the LibXC route is a faithful drop-in for the native one:

| benzene, relaxed-S1 geometry | total energy (Eh) | root-1 excitation (eV) |
|---|---|---|
| LibXC(B3LYP)/def2-SVP/D3BJ | −231.75243080 | 5.225 (42139.4 cm⁻¹) |
| native B3LYP/def2-SVP/D3BJ | −231.75242626 | 5.225 (42139.4 cm⁻¹) |
| native B3LYP/def2-SVP, no D3BJ | −231.72516424 | 5.573 (44950.0 cm⁻¹) |

The difference between the two implementations of the same functional is 4.5 × 10⁻⁶ Eh, while dropping D3BJ moves the excitation by 0.348 eV — which is why every production run keeps D3BJ. The two production optical single points were additionally repeated with ORCA's native B3LYP as an independent check (2.019411 eV / f = 1.010955 in solution; 1.124488 eV / f = 0.399162 isolated).

**Emission route.** ORCA's transient-spectrum output (`DOTRANS true` and `DOTRANS all`, benzene pilots) prints "TRANSIENT ABSORPTION SPECTRUM VIA TRANSITION ELECTRIC DIPOLE MOMENTS" but **contains no S1 → S0 row** in either variant. The emission was therefore obtained as the root-1 transition evaluated at the relaxed S1 geometry: because the transition-dipole matrix element is hermitian, ⟨Ψ₁|μ|Ψ₀⟩ = ⟨Ψ₀|μ|Ψ₁⟩*, the root-1 transition dipole at the relaxed geometry *is* the S1 → S0 emission dipole, and the root-1 excitation energy there is the vertical emission energy of the relaxed state.

---

## 3. Which excitations carry the absorption response

### 3.1 Solution model (SMD 1,2-ethanediol), at the optimized S0 geometry

| state | energy (eV) | wavenumber (cm⁻¹) | λ (nm) | f | leading NTO pair (n) | dominant CI | UPOP: indolium / bis(tolyl)amine / triphenylamine (e) |
|---|---|---|---|---|---|---|---|
| root 1 | 2.019423 | 16287.7 | 614.0 | 1.011307 | 202a→203a (0.99457) | 202a→203a (0.98902) | −0.153388 / +0.225042 / +0.022014 |
| root 2 | 2.352450 | 18973.8 | 527.0 | 1.279381 | 202a→203a (0.97540) | 201a→203a (0.96186) | −0.254591 / +0.042269 / +0.399961 |
| root 3 | 2.912590 | 23491.6 | 425.7 | 0.018962 | 202a→203a (0.96181) | 200a→203a (0.92060) | −0.054733 / +0.076595 / +0.241615 |

The lowest band is a single, sharply defined excitation: the natural transition density is 99.46 % one pair (202a → 203a) and the TDA expansion contains one configuration with 98.9 % weight. It is therefore *not* a mixture and *not* a charge-transfer band — the UPOP redistribution of root 1 is modest and stays within the indolium–styryl–bis(tolyl)amine part of the molecule (−0.153 e on the indolium chromophore, +0.225 e on the bis(4-methylphenyl)amine arm, only +0.022 e on the triphenylamine arm). The long-range indolium → triphenylamine charge transfer that a dye of this architecture usually supports is present, but it belongs to **root 2** (root-2 UPOP: −0.255 e on the indolium chromophore, +0.400 e on the triphenylamine arm, +0.161 e on the triphenylamine nitrogen), and root 2 is *not* the strongest band in this environment.

### 3.2 Isolated molecule, at its own optimized S0 geometry

| state | energy (eV) | λ (nm) | f | leading NTO pair (n) | dominant CI | UPOP: indolium / triphenylamine (e) |
|---|---|---|---|---|---|---|
| root 1 | 1.124554 | 1102.5 | 0.399184 | 202a→203a (0.99573) | 202a→203a (0.99350) | −0.279974 / +0.544734 (N39 +0.218606) |
| root 2 | 2.243199 | 552.7 | 1.854134 | 202a→203a (0.91857) | 201a→203a (0.80235) | −0.189503 / +0.051530 |
| root 3 | 2.548000 | 486.5 | 0.093655 | 202a→203a (0.52453) | 202a→204a (0.51333) | +0.099371 / +0.121351 |

Without a polar medium the **lowest** state is much lower in energy (1.1246 eV instead of 2.0194 eV), much weaker (f = 0.399 instead of 1.011) and is itself the long-range charge-transfer state (−0.280 e on the indolium chromophore, +0.545 e on the triphenylamine arm). The strong allowed band survives but moves to root 2.

### 3.3 Why the root index is not a state identity

Both environments' lowest states carry the *same* leading NTO pair 202a → 203a, yet their physical characters differ (local-excitation-like in solution, charge-transfer-like in the isolated molecule). Worse for a naive reading, in the solution model roots 1, 2 and 3 all have 202a → 203a as their leading NTO pair (n = 0.9946, 0.9754, 0.9618). NTO occupation alone therefore cannot discriminate states. The discriminating evidence is the **CI configuration** (202a→203a versus 201a→203a versus 200a→203a) together with the **direction and size of the UPOP charge transfer**. All state identifications in this report are made on that combined basis, and the environment comparison in §6 matches states on character, never on root number. §4.1 shows the same failure of the root index a second time, at the relaxed geometries.

For reference, the ground-state HOMO–LUMO gaps are 2.2653 eV (solution) and 1.2594 eV (isolated). These are orbital gaps. They are neither excitation energies nor fluorescence, and they are not used as such anywhere in this report.

---

## 4. Emission from the relaxed state, and the band separation

The root-1 excited state of the solution model was relaxed with `%tddft nroots 10 / iroot 1 / FOLLOWIROOT true` starting from the optimized S0 structure. The optimization converged after 14 cycles (ORCA signalled convergence on an overachieved gradient: RMS gradient 1.29 × 10⁻⁵ Eh/a₀, MAX gradient 8.77 × 10⁻⁵ Eh/a₀, energy change 8.4 × 10⁻⁷ Eh). The converged structure was then used for a second TD-DFT/NTO/UPOP single point, which supplies the emission quantities.

| quantity | vertical absorption (S0 geometry) | vertical emission (relaxed S1 geometry) |
|---|---|---|
| energy | 2.019423 eV (16287.7 cm⁻¹) | 1.663111 eV (13413.9 cm⁻¹) |
| wavelength | 614.0 nm | 745.5 nm |
| oscillator strength | 1.011307 | 1.247567 |
| transition dipole | 4.52115 au (11.4916 D) | 5.53340 au (14.0645 D) |
| leading NTO pair (n) | 202a→203a (0.99457) | 202a→203a (0.99372) |

The table above is the default single-point condition (LR-CPCM **non-equilibrium**), which is the correct condition for the vertical absorption. The same two geometries were then re-evaluated under the **equilibrium** condition, i.e. the condition in which the relaxed S1 geometry was actually optimized, and the two conditions differ materially:

| quantity | non-equilibrium (default) | equilibrium (matched to the relaxed geometry) |
|---|---|---|
| vertical absorption, S0 geometry | 2.019423 eV, 614.0 nm, f 1.011307, 11.4916 D | 1.951413 eV, 635.4 nm, f 1.524671, 14.3538 D |
| vertical emission, relaxed S1 geometry | 1.663111 eV, 745.5 nm, f 1.247567, 14.0645 D | **1.576600 eV, 786.4 nm, f 1.586956, 16.2920 D** |
| leading NTO pair (n) at the relaxed geometry | 202a→203a (0.99372) | 202a→203a (0.99275) |

**Stokes shift.** Three pairings are possible and they are not equal:

| pairing | absorption | emission | ΔE | Δλ |
|---|---|---|---|---|
| **matched** (non-eq. absorption, eq. emission) | 2.019423 eV | 1.576600 eV | **0.442823 eV = 3571.61 cm⁻¹** | **+172.4 nm** |
| both non-equilibrium | 2.019423 eV | 1.663111 eV | 0.356312 eV = 2873.85 cm⁻¹ | +131.5 nm |
| both equilibrium | 1.951413 eV | 1.576600 eV | 0.374813 eV = 3023.07 cm⁻¹ | +151.0 nm |

The **matched** pairing is the physically meaningful one and is used as the primary value in this report: the vertical absorption is a Franck–Condon quantity and must be evaluated with a solvent that has *not* yet reorganized (non-equilibrium), whereas the relaxed state was optimized with the solvent fully equilibrated around it (equilibrium), so its emission must be evaluated in that same condition. Mixing the two — or pairing a non-equilibrium absorption with a non-equilibrium emission — is what produced the 0.3563 eV figure quoted in earlier versions of this analysis.

**Adiabatic picture (corrected).** ORCA's printed “Total Energy” is the **ground-state SCF energy** at the printed geometry, so the difference between the SCF energies of the two relaxed geometries is *not* an excitation energy. It is what the **ground state** costs when the nuclei are moved from the S0 minimum onto the S1 minimum:

| quantity | solution (equilibrium) | solution (non-equilibrium) | isolated |
|---|---|---|---|
| ground-state energy rise, printed SCF | +0.196402 eV | +0.196402 eV | +0.427898 eV |
| ground-state energy rise, dispersion-consistent | +0.187704 eV | +0.187704 eV | +0.434860 eV |
| **adiabatic excitation energy**, printed SCF | **1.773002 eV** | 1.859513 eV | 0.755614 eV |
| **adiabatic excitation energy**, dispersion-consistent | **1.764303 eV** | 1.850815 eV | 0.762576 eV |

The adiabatic excitation energy is [SCF(S1 geometry) + DE(CIS)] − SCF(S0 geometry), and it equals the vertical emission energy plus the ground-state energy rise (1.576600 + 0.196402 = 1.773002 eV). The dispersion correction is added consistently on both sides of every difference because ORCA prints the SCF energy **without** it and adds it only at the end of the run (“Dispersion correction”, then “FINAL SINGLE POINT ENERGY”); since it is geometry dependent it does not cancel. It changes the adiabatic energy by −0.0087 eV in solution and +0.0070 eV in the isolated model — small, but it is a large part of the ground-state rise, so it is not negligible there.

**The relaxed state keeps its character.** NTO 202a → 203a with n = 0.99275 (equilibrium) or 0.99372 (non-equilibrium); UPOP redistribution relative to the ground state at the same geometry is −0.0895 e on the indolium chromophore and +0.2144 e on the bis(tolyl)amine arm. The absorbing state and the emitting state are the same electronic state in two geometries.

### Structural basis of the separation

S0 → S1 in the solution model: heavy-atom RMSD 0.4800 Å, maximum heavy-atom displacement 1.3393 Å.

| coordinate | S0 | relaxed S1 | Δ |
|---|---|---|---|
| styryl C=C (Å) | 1.376270 | 1.399190 | +0.022920 |
| indolium N–C2 (Å) | 1.340304 | 1.385326 | +0.045022 |
| C2–styryl (Å) | 1.413602 | 1.390167 | −0.023435 |
| C2–styryl–styryl angle (°) | 125.365 | 127.450 | +2.085 |
| styryl E-torsion (°) | −179.627 | +179.748 | unchanged (mod 360) |
| twist, styryl phenyl about N10 (°) | −51.837 | −38.955 | +12.882 |
| twist, tolyl A about N10 (°) | 128.260 | 139.803 | +11.543 |
| twist, tolyl B about N10 (°) | 128.425 | 141.041 | +12.616 |
| twist, phenyl A about N39 (°) | 137.543 | 135.301 | −2.242 |
| twist, phenyl B about N39 (°) | −42.432 | −43.518 | −1.086 |

The picture that emerges is a **quinoidal-type redistribution** along the indolium–styryl axis: the exocyclic C2–styryl link shortens while the styryl C=C and the endocyclic N–C2 lengthen, i.e. the π-system gains conjugation along the bridge as the indolium ring loses its quinoidal (iminium) character. At the same time the amine arms reorganize: the donor-side bis(tolyl)amine rotates noticeably (11.5–12.9°) while the acceptor-side triphenylamine arm barely moves (−1.1 to −2.2°). All seven aromatic rings stay planar (largest RMS deviation from plane 1.6 × 10⁻¹⁵ Å) and the amine nitrogens remain essentially planar, so the relaxation is a bond-length/torsion reorganization and not a conformational isomerization. The E configuration of the styryl bond is retained.

### 4.1 The isolated model has its own relaxed state, and it is a different state

The same root-1 relaxation was carried out for the isolated molecule with the identical method and no continuum model. It converged after 13 cycles (RMS gradient 3.69 × 10⁻⁵ Eh/a₀, MAX gradient 2.61 × 10⁻⁴ Eh/a₀, energy change −3.43 × 10⁻⁵ Eh; final SCF energy −2325.01092596 Eh). The relaxed structure was exported and used for a TD-DFT/NTO/UPOP single point, which gives the isolated-model emission.

| quantity | solution model | isolated model |
|---|---|---|
| vertical absorption (S0 geometry) | 2.019423 eV, 614.0 nm, f 1.011307, 11.4916 D | 1.124554 eV, 1102.5 nm, f 0.399184, 9.6750 D |
| vertical emission (relaxed S1 geometry), equilibrium condition | 1.576600 eV, 786.4 nm, f 1.586956, 16.2920 D | 0.327716 eV, 3783.3 nm, f 0.000128, 0.3209 D |
| vertical emission (relaxed S1 geometry), non-equilibrium condition | 1.663111 eV, 745.5 nm, f 1.247567, 14.0645 D | 0.327716 eV, 3783.3 nm, f 0.000128, 0.3209 D |
| Stokes shift (matched pairing) | 0.442823 eV = 3571.61 cm⁻¹ = +172.4 nm | 0.796838 eV = 6426.93 cm⁻¹ = +2680.8 nm |
| ground-state energy rise S0 min → S1 min | +0.196402 eV (+0.187704 eV with dispersion) | +0.427898 eV (+0.434860 eV with dispersion) |
| adiabatic excitation energy (S1 → S0 between the relaxed states) | 1.773002 eV (1.764303 eV with dispersion) | 0.755614 eV (0.762576 eV with dispersion) |
| leading NTO pair of the relaxed state | 202a→203a (n 0.99275 eq / 0.99372 non-eq) | 202a→203a (n 0.99998) |
| UPOP of the relaxed state: indolium / triphenylamine | −0.089514 e / +0.057560 e | −0.363676 e / +0.854825 e |
| UPOP of the relaxed state: bis(tolyl)amine | +0.214373 e | −0.107303 e |
| f(emission)/f(absorption), matched condition | 1.5692 | 0.00032 |

Two things follow. First, the **isolated relaxed state is essentially non-luminescent by the electric-dipole criterion**: its vertical emission oscillator strength is 1.3 × 10⁻⁴ (length form; 4.4 × 10⁻⁵ in the velocity form, so the quenching is not an artefact of the length form) and its transition dipole is 0.32 D, i.e. 30 times smaller than the isolated absorption dipole and 51 times smaller than the solution emission dipole in the matched condition. The two emission oscillator strengths differ by a factor of **12403** in the matched condition (9751 if the solution emission is quoted in the non-equilibrium condition). A state with such a weak transition dipole would in practice emit only through vibronic or symmetry-breaking contributions, which these calculations do not model — so 3783.3 nm is a vertical-transition value of a state whose real radiative behaviour is not established here, and it is not a prediction of an observable band.

Second, the two relaxed states carry the **same leading orbital pair** 202a → 203a yet differ in their charge redistribution: the solution relaxed state is a comparatively short-range indolium → bis(tolyl)amine redistribution (−0.0895 e / +0.2144 e), while the isolated relaxed state has moved most of its excited-state density onto the triphenylamine arm across the whole molecule (−0.3637 e on the indolium chromophore, +0.8548 e on the triphenylamine arm, +0.1327 e on the phenyl on the benzoindolium). Root 1 therefore denotes a *different physical state* in the two environments at the absorbing geometry (§3) **and again** at the relaxed geometry — an independent, second demonstration that a root index is not a state identity.

### 4.2 The two relaxations, structurally

The isolated relaxation is the larger one and reaches further into the molecule:

| descriptor | solution S0 → S1 | isolated S0 → S1 |
|---|---|---|
| heavy-atom RMSD (Å) | 0.480016 | 0.673229 |
| max heavy-atom displacement (Å) | 1.339275 | 1.811171 |
| styryl C=C (Å) | 1.376270 → 1.399190 (+0.022920) | 1.383732 → 1.407505 (+0.023774) |
| indolium N–C2 (Å) | 1.340304 → 1.385326 (+0.045022) | 1.345881 → 1.394726 (+0.048845) |
| C2–styryl (Å) | 1.413602 → 1.390167 (−0.023435) | 1.408151 → 1.380398 (−0.027753) |
| C2–styryl–styryl angle (°) | 125.365 → 127.450 | 125.810 → 128.302 |
| styryl E-torsion (°) | −179.627 → +179.748 | −179.669 → −178.694 (E retained) |
| twist, styryl phenyl about N10 (°) | +12.882 | +8.931 |
| twist, tolyl A / tolyl B about N10 (°) | +11.543 / +12.616 | +8.367 / +8.388 |
| twist, phenyl A / phenyl B about N39 (°) | −2.242 / −1.086 | +13.279 / +11.332 |
| twist, benzoindole phenyl about N39 (°) | −1.815 | +11.610 |

The bond-length redistribution is the same in both environments; what differs is the **triphenylamine arm**, which barely moves in solution (−1.1 to −2.2°) but rotates by 11.3–13.3° in the isolated molecule. The medium therefore does not merely scale the energy of the relaxation — it changes which part of the molecule reorganizes.

The environment acts on the relaxed states much more strongly than on the ground states: between the two relaxed S1 structures the heavy-atom RMSD is 0.989481 Å (max displacement 2.521046 Å), against 0.142905 Å (max 0.383272 Å) between the two optimized S0 structures. In other words, the relaxed state is where the two environments genuinely part company.

### 4.3 Which factor does what: a 2 × 2 table

Comparing the two models at their own relaxed geometries mixes two things. To separate them, each model's relaxed S1 geometry was evaluated in **both** continuum models (two extra single points), giving a 2 × 2 table of vertical S1 → S0 transitions. Because the relaxed geometries themselves were obtained under the equilibrium condition, the table is given under both conditions.

**Non-equilibrium condition** (the ORCA single-point default):

| relaxed geometry → continuum | no continuum | SMD 1,2-ethanediol |
|---|---|---|
| **solution relaxed S1** | 1.018644 eV, 1217.1 nm, f 0.792332, 14.3217 D | 1.663111 eV, 745.5 nm, f 1.247567, 14.0645 D |
| **isolated relaxed S1** | 0.327716 eV, 3783.3 nm, f 0.000127948, 0.3209 D | 1.786893 eV, 693.9 nm, f 0.000291054, 0.2073 D |

**Equilibrium condition** (matched to the relaxed geometries):

| relaxed geometry → continuum | no continuum | SMD 1,2-ethanediol |
|---|---|---|
| **solution relaxed S1** | 1.018644 eV, 1217.1 nm, f 0.792332, 14.3217 D | **1.576600 eV, 786.4 nm, f 1.586956, 16.2920 D** |
| **isolated relaxed S1** | 0.327716 eV, 3783.3 nm, f 0.000127948, 0.3209 D | 1.786846 eV, 693.9 nm, f 0.001938164, 0.5348 D |

Reading the table by column (fixed geometry, medium varies):

* at the **solution** geometry the continuum raises the relaxed-state energy by **0.644467 eV** (1.018644 → 1.663111 eV) and changes f by only a factor of 1.57 in the non-equilibrium condition, or by **0.557956 eV** and a factor of 2.00 in the equilibrium condition;
* at the **isolated** geometry it raises the energy by **1.459177 eV** (0.327716 → 1.786893 eV) and changes f by a factor of 2.27, or by 1.459130 eV and a factor of 15.15 in the equilibrium condition.

Reading it by row (fixed medium, geometry varies):

* in the SMD model the isolated relaxed geometry changes the energy by only **+0.123782 eV** (non-equilibrium) or **+0.210246 eV** (equilibrium) but collapses f — from 1.247567 to 0.000291054, a factor of **4286**, or from 1.586956 to 0.001938164, a factor of **819**;
* without a continuum it changes the energy by **−0.690928 eV** and collapses f from 0.792332 to 0.000127948 — a factor of **6192** (condition-independent, since no continuum is present).

So the two factors are not of the same kind. **The medium sets the energy of the relaxed state** (0.56–1.46 eV), while **the relaxed structure decides whether the transition dipole survives at all** (three to four orders of magnitude). The numerical factor depends on the continuum condition — the structural suppression is 4286 in the non-equilibrium condition and 819 in the equilibrium one — but the conclusion does not: the geometry, not the medium, is what switches the dipole off. The medium also chooses the charge-transfer partner at fixed geometry: at the solution geometry the UPOP redistribution moves from indolium(−0.2269 e) → triphenylamine(+0.4764 e) without a continuum to indolium(−0.0895 e) → bis(tolyl)amine(+0.2144 e) in SMD; at the isolated geometry the long-range triphenylamine charge is almost entirely switched off in the polar medium (+0.854825 e → +0.000012 e), with the charge appearing instead on the bis(tolyl)amine arm (−0.107303 e → +0.282816 e).

This decomposition matters for the interpretation of the environmental response: the model-to-model difference in emission wavelength is a *medium* effect, whereas the model-to-model difference in emission *strength* is a *structural* effect of the relaxed state. Both are properties of the two required models; neither is a rate, and neither is a statement about the experimental intensity ordering.

### 4.4 A second relaxed branch in the solution model

The statement “the emission comes from the relaxed S1” is only meaningful if the lowest branch is the emitting one. A second branch was therefore optimized explicitly in the solution model, with `%tddft nroots 10 / iroot 2 / FOLLOWIROOT true`, starting from the same optimized S0 structure.

**The branch was followed without a root switch.** ORCA reports `The IROOT now is: 2` in all 19 optimization cycles, with the largest overlap between consecutive transition densities between 0.929778 and 0.995884, and the optimization converged (RMS gradient 1.69854 × 10⁻⁵ Eh/a₀, MAX gradient 9.62567 × 10⁻⁵ Eh/a₀). The converged structure is a genuinely different stationary point: 1.003724 Å heavy-atom RMSD from the optimized S0 (against 0.480016 Å for the root-1 relaxation) and 0.575361 Å from the relaxed root-1 structure.

| quantity | relaxed root-2 branch, SMD | relaxed root-2 branch, no continuum |
|---|---|---|
| root-2 energy (non-equilibrium) | 1.682535 eV, 736.9 nm, f 0.012697, 1.4107 D | 1.352690 eV, 916.6 nm, f 0.521012, 10.0781 D |
| root-2 energy (equilibrium) | 1.637390 eV, 757.2 nm, f 0.038495, 2.4899 D | — |
| root-1 energy at the same geometry (non-equilibrium) | 1.547121 eV, 801.4 nm, f 0.834378, 11.9254 D | 0.850290 eV, 1458.1 nm, f 0.799589, 15.7472 D |
| CI weight of 201a→203a (charge transfer) | 0.729319 | 0.944363 |
| leading NTO pair | 202a→203a (n 0.994136) | 202a→203a (n 0.974063) |
| UPOP indolium / triphenylamine | −0.262593 e / +0.240949 e | −0.314127 e / −0.009127 e |

The state on this branch is the **indolium → triphenylamine charge transfer**, and in the solution model it is very weakly allowed: f = 0.0127 (0.0385 in the equilibrium condition), i.e. 66 times weaker than the root-1 state at the same geometry. It also lies **above** the root-1 state there by 0.135 eV. Structurally it is a different kind of relaxation: the same quinoidal bond-length redistribution along the indolium–styryl axis (styryl C=C 1.376270 → 1.393953 Å, indolium N–C2 1.340304 → 1.376707 Å, C2–styryl 1.413602 → 1.394948 Å, E configuration retained) but a much stronger reorientation of the donor-side aryl groups — twists about the bis(tolyl)amine nitrogen of +21.5 to +23.0°, against +11.5 to +12.9° on the root-1 branch. Along the tracked branch the charge-transfer weight of the 201a→203a configuration falls from 0.913809 to 0.635125 while the branch energy falls from 2.218 to 1.637 eV: the branch mixes with the local configuration as it relaxes but never becomes the root-1 branch.

Two consequences. First, the emission assignment on the root-1 branch is supported: in the solution model that branch is both the lowest and by far the strongest at the relaxed geometry, so the second branch does not compete for the emission. Second, this is a **third, geometric demonstration that a root index is not a state identity** — the same index labels a different physical excitation in a different part of the same molecule's excited-state landscape. What was *not* computed: whether either branch is populated after vertical excitation, and by what pathway. The equivalent root-2 branch of the **isolated** model was started but was cancelled after 42 cycles; §4.5 reports what its saved trajectory and the two single points run at its final geometry actually show, and why no isolated counterpart of the solution-model root-2 branch is claimed.

### 4.5 The isolated model's second branch: what the cancelled run actually shows

The equivalent root-2 branch of the **isolated** model was started with the identical protocol (`%tddft nroots 10 / iroot 2 / FOLLOWIROOT true`, no continuum) and was **cancelled** after 42 geometry cycles without converging. The run did not fail: every cycle produced a converged SCF and a TD-DFT block, and it left behind a complete record — 41 trajectory frames, the per-cycle state energies and CI content, the root-tracking overlaps, the convergence table and the final geometry (the job's own `input.xyz`, sha256 `f8964b69edf7aa0facfcc95c22a80643098fb1bf1f8dc0adcba2f079d26a4f12`). That record was **reused rather than repeated**: the trajectory was parsed cycle by cycle, and two new TD-DFT/NTO/UPOP single points were run at the geometry where the optimizer stopped — one without a continuum, one in the SMD 1,2-ethanediol model.

**What the branch did.** ORCA's tracking label stayed on root 2 for 28 of the 42 cycles and switched to root 1 in cycles 27 and 31–41 (largest overlap between consecutive transition densities 0.540414–0.974192). The label is a tracking device, not a state identity, so the branch is described by its CI content instead. At the first cycle the tracked state is a mixture of deep-orbital configurations (194a→203a, 200a→203a, 201a→203a, 202a→204a), which is the same excitation that the production isolated-S0 single point reports as its root 2; from cycle 6 it is dominated by the **201a→203a** configuration (the indolium-located charge transfer), and from cycle 29 that configuration is the only one left (weight > 0.99). Its energy and its oscillator strength collapsed together:

| cycle | tracked label | tracked state: energy (eV) / f | dominant CI of the tracked state | lowest state of the cycle: energy (eV) / f |
|---|---|---|---|---|
| 1 | — (state 2) | 2.243 / 1.854134 | 194a→203a, 200a→203a, 201a→203a | 1.125 / 0.399184 |
| 10 | 2 | 1.115 / 0.075717 | 201a→203a + 202a→203a | 0.869 / 0.925435 |
| 20 | 2 | 0.628 / 0.143225 | 201a→203a + 202a→203a | 0.544 / 0.144316 |
| 27 | 1 | 0.193 / 0.019715 | 201a→203a + 202a→203a | 0.193 / 0.019715 |
| 31 | 1 | 0.057 / 0.000502 | 201a→203a (pure) | 0.057 / 0.000502 |
| 41 | 1 | 0.056 / 0.000038 | 201a→203a (pure) | 0.056 / 0.000038 |

So in the isolated model the branch ran down into a **dark** part of the spectrum. The low-lying charge-transfer configuration that carries the isolated model's own weak absorption (1.1246 eV, f 0.399184 at the optimized S0, §3.2) was tracked down to 0.056 eV, and along the way its oscillator strength was extinguished: the lowest state of the cycle was at 0.869 eV with f 0.925435 at cycle 10, at 0.544 eV with f 0.144316 at cycle 20, and at 0.056 eV with f 3.8 × 10⁻⁵ at cycle 41, while the tracked state at the first cycle had carried f 1.854134.

**Where it stopped.** The branch-end geometry is a structure of its own: 1.659 Å heavy-atom RMSD from the isolated S0, 1.378 Å from the isolated relaxed S1, 1.383 Å from the solution relaxed S1 and 1.310 Å from the solution relaxed root-2 structure — all larger than the 0.575 Å separation between the two solution-model branches and than the 0.989 Å separation between the two models' relaxed S1 structures. Its distinctive feature is the styryl phenyl: it is twisted by only **−5.97°** about the bis(tolyl)amine nitrogen, against −54.59° in the isolated S0, −45.66° in the isolated relaxed S1 and −29.78° in the solution relaxed root-2 branch, i.e. this branch rotated that aryl the other way, towards planarity, while the E configuration of the styryl bond was retained (−179.22°).

**Why the branch-end numbers are not an emission.** The single points at that geometry give a lowest excitation of 0.049423 eV (25086.2 nm, f 2.58 × 10⁻⁵) with CI content 201a→203a (weight 0.995646) and a second state at 0.130164 eV (9525.2 nm, f 4.23 × 10⁻⁵) with CI content 202a→203a (weight 0.999250). Those energies are not a band. The SCF at that geometry prints `Warning: op=0 Small HOMO/LUMO gap (  -0.036) - skipping pre-diagonalization` (the SCF itself converged, after 17 cycles), the ground state there lies **+1.062780 eV** above the optimized isolated ground state, and the adiabatic energy of the tracked state falls from 2.243199 eV at cycle 1 to 1.112715 eV at cycle 41 — of which 1.056432 eV is the *ground state rising*, not the state falling. The two states are therefore nearly degenerate at the branch end: this is a near-degenerate pair, not a bound excited-state minimum. **The branch-end geometry is not a usable relaxed state and its excitation energies are not emission energies**, and no isolated counterpart of the solution-model root-2 branch is claimed.

**The reuse is licensed by two explicit checks.** Numbers taken from a cancelled run can only be compared with numbers obtained elsewhere if the two describe the same electronic structure at the same geometry, so that was tested rather than assumed. (i) At cycle 1 the in-loop CIS energy of the tracked root is 2.243199 eV, which reproduces the independently computed root-2 energy at the optimized isolated-molecule ground state (2.243199 eV) to 2 × 10⁻⁸ eV, and the recovered cycle SCF energy (−2325.026661387569 Eh) reproduces the production isolated-S0 SCF energy (−2325.026661388667 Eh) to 3 × 10⁻⁸ eV. (ii) At cycle 41 the in-loop CIS energy of the tracked root is 0.056284 eV against 0.049423 eV for the lowest state of the independent branch-end single point, and the SCF energies differ by 0.006349 eV; that residual is exactly the one optimizer step taken after the last recorded cycle (heavy-atom RMSD 0.0117 Å between the last trajectory frame and the branch-end geometry).

**What the medium does at that same geometry.** The SMD model at the *unchanged* branch-end geometry produces an entirely different spectrum: lowest state 1.354841 eV (915.1 nm, f 6.22 × 10⁻⁴, CI 202a→203a weight 0.993970), second state 1.698158 eV (730.1 nm, f 3.59 × 10⁻⁶, CI 201a→203a weight 0.998808), and a bright state at 2.455787 eV (504.9 nm, f 0.906412) whose CI expansion is dominated by 200a→203a (weight 0.937757). Taking the **complete** ten-root spectrum of both single points (the first characterisation of this geometry covered only roots 1–3, because only those roots carry the NTO and UPOP analyses, and could therefore not identify the strongest state):

| | isolated model, branch-end geometry | SMD 1,2-ethanediol, same geometry |
|---|---|---|
| lowest state | 0.049423 eV, 25086.2 nm, f 2.58 × 10⁻⁵, CI 201a→203a (0.995646) | 1.354841 eV, 915.1 nm, f 6.22 × 10⁻⁴, CI 202a→203a (0.993970) |
| second state | 0.130164 eV, 9525.2 nm, f 4.23 × 10⁻⁵, CI 202a→203a (0.999250) | 1.698158 eV, 730.1 nm, f 3.59 × 10⁻⁶, CI 201a→203a (0.998808) |
| strongest of all ten roots | root 9: 2.155434 eV, 575.2 nm, f 0.167795, CI 195a→203a (0.552515) + 192a→203a (0.382326) | root 3: 2.455787 eV, 504.9 nm, f 0.906412, CI 200a→203a (0.937757) |
| sum of oscillator strengths over the ten roots | 0.271156 | 1.775085 |

Two statements follow. First, in the isolated model the three lowest states at this geometry are all essentially dark (f ≤ 4.73 × 10⁻⁵) and the brightest band the molecule has there is a *deep* orbital transition at 575.2 nm built from a mixture of several occupied-orbital→203a configurations, not the local 202a→203a band that carries the absorption in the solution model. Second, the medium does not merely shift the band: it changes *which state* carries the oscillator strength (root 9 in the isolated model, root 3 in the solution model) and how much of it there is in total (a factor 5.4 for the strongest state, 6.5 for the summed strength). This is the same "same physical states, different selection" picture that §6 establishes at the ground-state geometry, now shown at a second, quite different geometry — but it is shown at an *optimization-path point*, so it describes the spectrum of that point and nothing about an emission band.

---

## 5. Environment effect on the ground state (structure only)

Switching between the isolated molecule and the SMD 1,2-ethanediol model, with everything else fixed:

| descriptor | isolated | SMD 1,2-ethanediol | Δ |
|---|---|---|---|
| heavy-atom RMSD (Å) | — | — | 0.1429 |
| max heavy-atom displacement (Å) | — | — | 0.3833 |
| styryl C=C (Å) | 1.383732 | 1.376270 | −0.007462 |
| indolium N–C2 (Å) | 1.345881 | 1.340304 | −0.005577 |
| C2–styryl (Å) | 1.408151 | 1.413602 | +0.005451 |
| twist, phenyl A about N39 (°) | 133.201 | 137.543 | +4.342 |
| twist, styryl phenyl about N10 (°) | −54.592 | −51.837 | +2.755 |

The environment perturbs bond lengths by at most 0.008 Å and aryl twists by at most 4.4°, and changes neither constitution nor the E configuration. Any large environmental effect on the optics must therefore come from the electronic response to the dielectric field, not from a different molecular structure — which §6 tests directly.

---

## 6. Optical states across environments: character and strength, not root numbers

To separate electrostatics from structural relaxation, the optical single point was repeated at **one fixed geometry** (the SMD-optimized S0 structure) in four dielectric models. Everything else — method, basis, dispersion, charge, multiplicity, atom ordering, nuclear coordinates — was identical.

| medium (SMD) | root-1 energy (eV) | λ (nm) | f | leading NTO pair (n) | dominant CI |
|---|---|---|---|---|---|
| water | 2.042180 | 607.1 | 0.988660 | 202a→203a (0.99454) | 202a→203a (0.98864) |
| 1,2-ethanediol | 2.019423 | 614.0 | 1.011307 | 202a→203a (0.99457) | 202a→203a (0.98902) |
| ethanol | 2.004854 | 618.4 | 0.920112 | 202a→203a (0.99513) | 202a→203a (0.99021) |
| isooctane | 1.440173 | 860.9 | 0.406460 | 202a→203a (0.99811) | 202a→203a (0.99604) |

The lowest state keeps the **same physical identity** everywhere — one dominant 202a → 203a configuration, NTO occupation between 0.9945 and 0.9981 — while its energy falls by 0.579 eV and its oscillator strength drops to 0.40 of the polar-medium value on going to the low-polarity reference. The second state behaves the same way in character and differently in magnitude: it is always the 201a → 203a configuration with the leading NTO pair 202a → 203a (n = 0.969–0.975) and always carries the indolium → triphenylamine transfer, but its energy and oscillator strength move strongly (2.1679 eV / f = 1.8829 in isooctane versus 2.3525 eV / f = 1.2794 in 1,2-ethanediol), and the amount of charge it moves onto the triphenylamine arm varies with the medium (+0.245 e in isooctane, +0.410 e in ethanol, +0.400 e in 1,2-ethanediol).

**Reading of the two required models.** In the 1,2-ethanediol solution model the absorption band is a strongly allowed, locally excited indolium–styryl transition, with a distinct charge-transfer band at 527 nm. In the isolated molecule the lowest state is a weak, long-range charge-transfer state at 1102.5 nm, and the strong band has moved to root 2. The two models therefore differ not by an energy shift but by *which physical state is lowest and how strong it is*. The isolated model's lowest state at 1102.5 nm is far from the 582 nm experimental absorption, which is a property of the model, not a discrepancy to be absorbed by relabelling: a vacuum single cation with no counterion and no polar medium is a deliberately extreme reference.

### 6.1 How much the continuum *condition* matters

The probes above are all in the default (non-equilibrium) condition, because they are vertical excitations. The condition was then varied explicitly with `%tddft CPCMEQ true` at three geometries, and the effect is not uniform across states:

| state (geometry) | non-equilibrium | equilibrium | ΔE | f ratio (eq/non-eq) |
|---|---|---|---|---|
| root 1 at the S0 geometry | 2.019423 eV, 614.0 nm, f 1.011307 | 1.951413 eV, 635.4 nm, f 1.524671 | −0.068010 eV | 1.507624 |
| root 2 at the S0 geometry | 2.352450 eV, 527.0 nm, f 1.279381 | 2.218117 eV, 559.0 nm, f 0.649189 | −0.134333 eV | 0.507424 |
| root 1 at the relaxed S1 geometry | 1.663111 eV, 745.5 nm, f 1.247567 | 1.576600 eV, 786.4 nm, f 1.586956 | −0.086511 eV | 1.272040 |
| root 2 at the relaxed root-2 geometry | 1.682535 eV, 736.9 nm, f 0.012697 | 1.637390 eV, 757.2 nm, f 0.038495 | −0.045145 eV | 3.031718 |

The pattern is chemically informative rather than numerical: the **charge-transfer** configuration (201a→203a) is about twice as sensitive to the condition as the local one (202a→203a) — root 2 moves by 0.134 eV against root 1's 0.068 eV at the same geometry, and its oscillator strength *falls* by a factor of 2 in the equilibrium condition while the local band's rises by a factor of 1.5. This is what one expects: a charge-transfer excitation is stabilized by a solvent that has reorganized around it, so the equilibrium form lowers it more, and the local excitation is stabilized less. Where there is no continuum at all (the isolated model's own relaxed geometry, evaluated with and without the SMD model) the two conditions differ by 0.000047 eV, confirming that the effect is a continuum-response effect and not a numerical artefact.

A separate control confirms that the analysis options do not contaminate the numbers: repeating the relaxed-S1 single point with the `DoNTO` and `UPOP` options switched off reproduces the production emission exactly (1.663111 eV, 745.5 nm, f 1.247567453, dipole components 5.50763 / 0.05445 / −0.53065 au), so the NTO and UPOP analysis does not alter the SCF or the TD-DFT solution from which the reported energies and oscillator strengths are taken.

Practically, this means a single point and an optimization are not automatically comparable: the numbers of this report are quoted with the condition they belong to, and where a comparison between the two is needed the matching condition was computed explicitly.

### 6.2 A continuous dielectric scan, untied to any solvent name

The named-solvent probes above are limited to the 179 solvents in the SMD library, which does not contain glycerol. ORCA's `%cpcm` block also accepts a **manually specified dielectric constant** for a plain CPCM continuum, and this was verified on a probe molecule first (`job_22ca314509064fa69da783c866425e57` prints `Epsilon ... 42.5000`, `Refrac ... 1.4728`, `Solvent: ... CUSTOM`). That makes it possible to scan the dielectric constant continuously at frozen geometry, independently of any solvent name.

At the **solution-model** S0 geometry (frozen; only ε changes):

| ε | root-1 energy (eV) | λ (nm) | f | leading NTO pair (n) | dominant CI | root-2 energy / f |
|---|---|---|---|---|---|---|
| 2 | 1.427000 | 868.6 | 0.406178 | 202a→203a (0.99808) | 202a→203a (0.99601) | 2.163 / 1.889111 |
| 5 | 1.742000 | 711.9 | 0.565661 | 202a→203a (0.99744) | 202a→203a (0.99413) | 2.249 / 1.725084 |
| 10 | 1.857000 | 667.7 | 0.693078 | 202a→203a (0.99672) | 202a→203a (0.99286) | 2.287 / 1.599825 |
| 20 | 1.916000 | 647.2 | 0.785409 | 202a→203a (0.99612) | 202a→203a (0.99193) | 2.308 / 1.509741 |
| 30 | 1.936000 | 640.6 | 0.821815 | 202a→203a (0.99587) | 202a→203a (0.99152) | 2.316 / 1.474297 |
| 40.245 | 1.946000 | 637.3 | 0.841578 | 202a→203a (0.99573) | 202a→203a (0.99129) | 2.320 / 1.455061 |
| 42.5 | 1.945000 | 637.5 | 0.862249 | 202a→203a (0.99564) | 202a→203a (0.99091) | 2.314 / 1.431082 |
| 78.355 | 1.960000 | 632.6 | 0.871228 | 202a→203a (0.99552) | 202a→203a (0.99093) | 2.326 / 1.426212 |

Over the whole range the lowest state keeps **one** dominant configuration and **one** leading NTO pair (n 0.9955–0.9981), while its energy rises by 0.5330 eV (4298.9 cm⁻¹, −236.0 nm) and its oscillator strength more than doubles (ratio 2.1449). The second state keeps the 201a → 203a configuration throughout (leading NTO 202a → 203a, n 0.9685–0.9739) and moves from 2.1630 eV / f 1.8891 to 2.3260 eV / f 1.4262.

Repeating the scan at the **isolated-model** S0 geometry gives the same behaviour and additionally shows the *range* of the charge transfer shrinking with polarity:

| ε | root-1 energy (eV) | λ (nm) | f | UPOP indolium / bis(tolyl)amine / triphenylamine (e) |
|---|---|---|---|---|
| 2 | 1.453000 | 853.6 | 0.480516 | −0.189044 / +0.016738 / +0.322645 |
| 5 | 1.744000 | 711.1 | 0.640957 | −0.129091 / +0.155832 / +0.081058 |
| 10 | 1.851000 | 669.8 | 0.759684 | −0.125988 / +0.175741 / +0.048033 |
| 20 | 1.906000 | 650.5 | 0.842141 | −0.125440 / +0.181043 / +0.037497 |

Total shift over that range: 0.453 eV (3653.7 cm⁻¹, −203.1 nm), oscillator-strength ratio 1.7526, same leading NTO pair throughout. The lowest state at ε = 2 transfers charge from the indolium chromophore to the triphenylamine arm; by ε = 20 it transfers from the indolium chromophore to the *bis(tolyl)amine* arm instead, with the triphenylamine arm nearly back to its ground-state charge. Polarity therefore does not merely scale the energy and the strength of a state — it shortens the range of the charge transfer.

**The ε = 42.5 point and glycerol.** One entry of the scan was run with ε = 42.5 and refrac = 1.4728, which are the bulk dielectric constant and refractive index of glycerol. It is therefore the **electrostatic limit** of the glycerol medium within this model, and the values there are 1.945 eV (637.5 nm, f 0.862249) for the lowest state and 2.314 eV (535.9 nm, f 1.431082) for the second state at the frozen solution geometry. It is **not** a glycerol model: plain CPCM carries only the bulk dielectric response and none of the non-electrostatic terms that SMD adds (dispersion, cavitation, hydrogen bonding), the geometry is frozen, and no glycerol molecule or hydrogen-bond network is present. The point is reported as an electrostatic bound on the medium, not as a reproduction of the experimental environment.

Together with §5, the environment's effect on the *electronic* states is therefore predominantly electrostatic: the ground-state structure barely moves (heavy-atom RMSD 0.1429 Å, bond-length changes < 0.008 Å, aryl-twist changes < 4.4°) while the states themselves move substantially in energy, strength and charge-transfer range.

### 6.3 An independent measure of how charge-transfer-like each state is: the singlet–triplet gap

Every TD-DFT run of this study printed a triplet block next to the singlet block (ORCA's default "Generation of triplets … on"), so the singlet–triplet proximity of the states that carry the optical response is available from runs that were already performed. This is worth reporting because the singlet–triplet gap is set by the **exchange integral of the excitation**, which is large for a local excitation and vanishes in the charge-transfer limit: a state whose singlet and triplet counterparts are nearly degenerate is, by that measure alone, a strongly charge-transfer state. It therefore corroborates the UPOP/NTO assignments of §3 and §4 from a completely different direction.

| geometry | lowest singlet (eV) | lowest triplet (eV) | Δ(S–T) | leading CI of the singlet / of the triplet |
|---|---|---|---|---|
| solution S0 (absorbing) | 2.0194 | 1.5493 | 0.4701 eV (3791.4 cm⁻¹) | 202a→203a (0.989) / 198a, 199a→203a mixture |
| solution relaxed S1, equilibrium | 1.5766 | 1.2535 | 0.3231 eV (2605.6 cm⁻¹) | 202a→203a (0.951) / 198a, 200a→203a mixture |
| solution relaxed S1, non-equilibrium | 1.6631 | 1.2535 | 0.4096 eV (3303.4 cm⁻¹) | 202a→203a (0.990) / as above |
| solution relaxed root-2 | 1.5471 | 1.3023 | 0.2449 eV (1975.0 cm⁻¹) | 201a→203a (0.258) + 202a→203a (0.732) / 197a, 200a→203a mixture |
| isolated S0 (absorbing) | 1.1246 | 0.9523 | 0.1723 eV (1389.3 cm⁻¹) | 202a→203a (0.993) / 202a→203a (0.966) |
| **isolated relaxed S1** | **0.3277** | **0.3275** | **0.0003 eV (2.1 cm⁻¹)** | **202a→203a (0.999563) / 202a→203a (0.999552)** |
| isolated relaxed S1, in SMD | 1.7869 | 1.3374 | 0.4495 eV (3625.4 cm⁻¹) | 202a→203a (0.999) / 191a, 199a→203a mixture |
| branch end, isolated | 0.0494 | 0.0411 | 0.0083 eV (67.3 cm⁻¹) | 201a→203a (0.9956) / 201a→203a (0.9952) |
| branch end, in SMD | 1.3548 | 1.3470 | 0.0078 eV (63.2 cm⁻¹) | 202a→203a (0.9940) / 202a→203a (0.9930) |

Three things follow, and they line up with the independent evidence already in this report.

**The gap is a physical-character diagnostic that agrees with the charge redistribution.** At the same geometry and with the same leading orbital pair 202a → 203a, the gap is 0.4701 eV in the 1,2-ethanediol model and 0.1723 eV in the isolated molecule: the state that is local and short-range in the medium is much more charge-transfer-like without it. At the isolated model's own relaxed geometry the gap collapses to **2.1 cm⁻¹** (0.0003 eV) with *identical* CI content for the singlet (202a→203a, weight 0.999563) and the triplet (202a→203a, weight 0.999552) — the signature of a state that is essentially pure charge transfer, exactly as the UPOP redistribution of −0.3637 e on the indolium chromophore and +0.8548 e on the triphenylamine arm had already indicated. The solution-model relaxed state, by contrast, keeps a gap of 0.3231 eV in the matched condition, i.e. it retains a finite exchange integral and is not in the charge-transfer limit.

**The low-lying triplet is everywhere below the singlet.** At every geometry of both models the lowest triplet lies below the lowest singlet — 1.5493 eV against 2.0194 eV at the solution absorbing geometry, 0.9523 eV against 1.1246 eV at the isolated absorbing geometry. So the states that carry the optical response are not isolated in energy from the triplet manifold; how far above it they sit depends on how charge-transfer-like they are. This is an energetic statement only: **no spin–orbit coupling was computed**, so no intersystem-crossing rate follows from it, and none is claimed. It does, however, place the isolated model's relaxed state — 2.1 cm⁻¹ from a triplet of the same configuration — in a regime where the singlet is not expected to carry the optical response on its own, which is consistent with the vertical oscillator strength of 1.3 × 10⁻⁴ measured in §4.1 and with the small transition dipole of 0.32 D.

**At the branch-end geometry the spin manifolds are inverted.** The lowest triplet (0.0411 eV, CI 201a→203a weight 0.995177) lies below the lowest singlet (0.0494 eV, CI 201a→203a weight 0.995646), and the two are built from the same configuration. So the branch-end geometry is not merely a near-degenerate singlet–ground-state pair: a triplet of the same character lies below both. That is a sharper account of why the tracked singlet branch collapsed there than near-degeneracy alone, and it is again an electronic-structure fact about that geometry, not a statement that a transition between the manifolds occurs. In the medium the same geometry keeps the inversion (triplet 1.3470 eV below singlet 1.3548 eV, same configuration), but the whole pair is lifted by more than 1.3 eV, so in the medium it sits far below any optically active state.

---

## 7. What the experimental environmental response can and cannot mean

The task's observations — WG-1 in glycerol absorbing at 582 nm and fluorescing at 710 nm at 10 µM, fluorescence stronger in glycerol than in PBS and increasing with the glycerol fraction, and enhanced emission at 650 and 710 nm in ethanol/petroleum ether (1:9 v/v) — describe **environments that were not modelled**, and they describe **intensities**, not band positions.

* **Glycerol cannot be modelled here.** An ORCA probe with `SMDsolvent "glycerol"` aborts with "Solvent name not found, please provide a valid solvent name!"; the ORCA 6.1 manual's solvent table (179 solvents) lists 1,2-ethanediol but no glycerol. The required solution model, 1,2-ethanediol, was therefore used throughout, and glycerol remains outside the model set. The manual-epsilon CPCM scan of §6.2 removes the *name* restriction and includes one point at the bulk dielectric constant of glycerol (ε = 42.5), but a dielectric constant is not a solvent: that point carries only the bulk dielectric response, has no SMD-specific terms, a frozen geometry and no hydrogen-bond network, and it is reported as an electrostatic bound on the medium, not as a reproduction of the experimental environment.
* **Ethanol and isooctane are dielectric probes, not models of petroleum ether.** They were used to bracket the electrostatic response of the states at fixed geometry; nothing here is a claim about the petroleum ether mixture.
* **Intensity is a rate property.** No radiative rate, no viscosity-dependent rate, no aggregation or concentration model and no non-radiative (IC/ISC) pathway was computed. The dielectric probes show that the *states* respond to the medium (energy, oscillator strength, charge-transfer extent and range), but they cannot convert those electronic changes into the observed fluorescence-intensity ordering.

Consequently, the calculations supply the molecular states, their physical character and their relaxation relationship — the prerequisites for interpreting the observations — while the origin of the environment-sensitive intensities remains an open question. No photophysical label has been substituted for the missing calculation. Likewise, the solution-model vertical emission (786.4 nm in the matched continuum condition, 745.5 nm in the non-equilibrium one) is red of the observed 710 nm, and it was computed in 1,2-ethanediol rather than in glycerol, so the two numbers are not directly comparable.

---

## 8. Failed, cancelled and partial work (retained)

| job | what was attempted | outcome |
|---|---|---|
| `job_4098e65ae0354805a4c39f7c3ce78507` | native-B3LYP S1 relaxation of WG-1 in SMD | failed: "Third functional derivative of a B88 exchange-containing functional requested … use the LibXC version" |
| `job_b9ff096552ae446d88bc1f9f7a45abf3` | wB97X-D3BJ S1 pilot on benzene | failed: "Invalid or unknown value for Exchange in DFT GXC / Please try using LibXC instead!" |
| `job_ff2df90c193145cfaf377772c9eeed6c` | aniline electronic-state probe | failed: "multiplicity (1) is odd and number of electrons (51) is odd -> impossible" (confirms the strict electronic-state declaration) |
| `job_83f06d266edc4a98972393a10a5a6e0c` | S1 relaxation without D3BJ | cancelled — would have been inconsistent with the production method |
| `job_0b1587ad7f0a484e94ff1d090c74e370` | ground-state deck submitted in error | cancelled |
| `job_2613f52808c5422ca9f799841b5ac23b` | first version of the environment-sensitivity analysis program | failed: `TypeError: unsupported operand type(s) for +: 'NoneType' and 'str'`; fixed and resubmitted as `job_48866bfc2b574022949bd01778a78878` |
| `job_18588f4ee7cf4372b3d1a7d5000469ce` | glycerol SMD availability probe | aborted as designed, evidencing the absence of glycerol from the solvent set |
| `job_22ca314509064fa69da783c866425e57` | manual-epsilon CPCM syntax probe | succeeded; established the capability used for the dielectric scan |
| `job_7ad1c7c43f6d4ced8e5fe58d77defcf5` | isolated-molecule S1 relaxation | **converged** after 13 cycles (RMS grad 3.69 × 10⁻⁵ Eh/a₀); the isolated model is therefore characterised at the relaxed-state and emission level, not only at the vertical-absorption level |
| `job_3c347f7102fb4511be8d8bd01423320f` | first version of the dispersion-consistent energy bookkeeping program | failed: every energy block came back "incomplete" because the ORCA line `DE(CIS) = 0.061118199 Eh (Root 1)` is indented and the regex used `match` instead of `search`; fixed and resubmitted as `job_3e9c9b3821b54cec8807a8eeaecb5ceb` |
| `job_a7cb8ae91f2a41259765459ce878b0ad` | isolated-model **root-2** branch relaxation (`%tddft iroot 2 / FOLLOWIROOT true`, no continuum) | **cancelled** after 42 geometry cycles without converging: at the last recorded cycle (41) the RMS gradient was 4.339165 × 10⁻⁴ Eh/a₀ and the MAX gradient 4.7709502 × 10⁻³ Eh/a₀, against tolerances of 1 × 10⁻⁴ and 3 × 10⁻⁴ (both criteria NO), and the run was stopped rather than continued. The branch also changed character during the optimization — ORCA's tracking label switched from root 2 to root 1 at cycle 27 and stayed at 1 from cycle 31 — and the tracked state ended as a near-degenerate, essentially dark excitation (0.056 eV, f 3.8 × 10⁻⁵). **No value from this run is used as an emission energy.** Its saved trajectory, per-cycle energies and final geometry were reused as *evidence about the branch itself* (§4.5): two new single points were run at the final geometry, and the reuse was licensed by two explicit consistency checks against independently computed numbers (§4.5) |
| `job_e8fd4a3a14e94a9d9bc0e37031370e04`, `job_65d3c0f8a2444233a4958e9539f71a9e` | TD-DFT/NTO/UPOP single points at the geometry where the cancelled isolated branch stopped (no continuum, and SMD 1,2-ethanediol) | **succeeded**; they characterise the spectrum at an optimization-path point (§4.5), which is not a relaxed state |
| `job_80759eaa62e94c4caefedaee6a12f250`, `job_e4fa6948af0d4082a610bb67fbb1f60b` | first and corrected versions of the branch-consistency analysis program | the first version recovered the per-cycle SCF energy from the FINAL SINGLE POINT ENERGY minus the dispersion term only, which is wrong for a TD-DFT run (that quantity is the energy of the *tracked* state); corrected to subtract DE(CIS) as well and resubmitted |

---

## 9. Limitations

1. Glycerol and petroleum ether are absent from the model set; the experimental environments are not represented.
2. No rates, viscosity dependence, aggregation, or non-radiative pathway was computed; intensity changes are unexplained.
3. The isolated model is a vacuum single cation: no counterion, no ion pairing, no second molecule.
4. The isolated-model relaxed S1 is nearly electric-dipole-forbidden (vertical f = 1.3 × 10⁻⁴); such a state would in practice emit only through vibronic or symmetry-breaking contributions that were not computed, so the 3783.3 nm value is a vertical-transition value and not a predicted observable band.
5. One level of theory (LibXC(B3LYP)/def2-SVP/D3BJ + SMD); absolute band positions carry the usual functional/basis uncertainty of a few tenths of an eV and oscillator strengths of order 10–20 %; no functional range was explored.
6. Emission is a vertical transition at the relaxed S1 geometry (0-0 approximation); vibronic coupling, the Franck–Condon progression and Herzberg–Teller effects were not computed.
7. No twisted-state pathway, conical intersection or intersystem crossing was located; the S1 relaxation reported here follows the root-1 branch reached by FOLLOWIROOT. The root-2 branch of the solution model was computed and characterised (§4.4), but no pathway leading to it was computed. The root-2 branch of the isolated model was **cancelled** after 42 cycles (§4.5); its saved trajectory and the two single points at its final geometry show that the branch had descended into a near-degenerate, essentially dark pair of states at an optimization-path geometry, so no isolated counterpart of the solution-model root-2 branch is claimed and the two environments are not compared at that level. The singlet–triplet gaps of §6.3 are energetic proximities; no spin-orbit coupling was computed, so no intersystem-crossing rate or pathway follows from them.
8. The relaxed S1 structures are converged stationary points by ORCA's gradient criteria only; no vibrational analysis of the excited-state surface was performed, so it was not verified that either is a true minimum rather than a saddle point of S1. The same caveat applies to the relaxed root-2 structure.
9. UPOP/NTO charges are analysis quantities, not observables, and the sub-unit partition used here is a bookkeeping convention of this report.
10. The environmental probes sample continuum models at one fixed geometry; they bound the electrostatic component of the environmental response only, without explicit solvent, dielectric heterogeneity, ion pairing or hydrogen-bond networks. The continuous dielectric scan uses a plain CPCM continuum, which contains only the bulk dielectric response and none of the non-electrostatic terms of SMD; its refractive index was held fixed rather than scaled with ε, and its cavity parameters were not re-derived per point.
11. The benzene benchmark establishes numerical consistency between two implementations of the same functional, not the accuracy of the functional for WG-1.
12. Every optical number carries a continuum condition. The excited-state optimizations ran under LR-CPCM (equilibrium) and the standalone single points under LR-CPCM (non-equilibrium), so a number from a single point and a number from a relaxed geometry are not automatically comparable; both conditions were computed explicitly and are reported side by side, and the physically matched pairing is used for the primary Stokes shift. The condition changes band positions by up to 0.13 eV and oscillator strengths by a factor of about 3 for the charge-transfer band.
13. The energy bookkeeping required two corrections that are stated explicitly because they change labels: ORCA's printed “Total Energy” is the ground-state SCF energy at the printed geometry, so a difference of two printed “Total Energy” values is not an excitation energy; and that printed value excludes the D3BJ dispersion term, which is geometry dependent and therefore has to be added to both sides of every energy difference. Both variants are reported for every energy difference so that the correction is auditable. The same bookkeeping applies inside a TD-DFT optimization cycle, where ORCA's FINAL SINGLE POINT ENERGY is the energy of the *tracked* state (SCF + DE(CIS) + dispersion) and not the SCF energy.
14. Every number quoted in §4.5 was obtained at the geometry where the cancelled isolated root-2 branch stopped, which is a point on an optimization path and not a converged stationary point: the SCF there reports a negative HOMO–LUMO gap (−0.036 Eh) and the two lowest states are 0.049 and 0.130 eV apart from the ground state, which is why they are reported as a characterisation of the branch and explicitly not as an emission energy or a band prediction. The corresponding solution-model single point is subject to the same caveat and is used only for the fixed-geometry medium comparison.

---

## 10. Resource use actually recorded

All work ran as observable managed jobs (native ORCA jobs and programmable analysis jobs); no interpreter was launched through a built-in shell for scientific work, and no other environment's `site-packages` were spliced in.

| stage | job(s) | wall time | cores | user CPU | peak RSS |
|---|---|---|---|---|---|
| GS optimization, SMD 1,2-ethanediol | `job_f960ffa01aac457dbba9555fa60a177c` | 13839 s | 12 | 151634 s | 1.8 GB (group 21.5 GB) |
| GS optimization, isolated molecule | `job_b3bb9867f8fc40fc9c3aeac18d72da18` | 11533 s | 12 | 125957 s | 1.0 GB (group 13.0 GB) |
| S1 relaxation, SMD 1,2-ethanediol | `job_edfbb1049a38422abfdea416f56147ad` | 16086 s | 32 | 452605 s (sys 23804 s) | 27.9 GB (group 206.6 GB) |
| S1 relaxation, isolated molecule | `job_7ad1c7c43f6d4ced8e5fe58d77defcf5` | 12414 s | 32 | 355195 s (sys 11155 s) | 27.0 GB |
| Root-2 branch relaxation, SMD 1,2-ethanediol | `job_a17f2819cdd949d78e19bbf44b1f6eb0` | 19241 s | 16 | 274855 s (sys 12725 s) | — |
| Root-2 branch emission single points (SMD non-eq., SMD eq., no continuum) | `job_6fb0494b9d284d3fb7663067e93160f7`, `job_237527a9c0b8406da0e4e211f5ec6c31`, `job_166b254612764175a461d550288702b3` | 946 s, 1098 s, 682 s | 16 / 10 / 12 | 13374 s, 9514 s, 7322 s | ~10 GB each |
| TD-DFT/NTO/UPOP, SMD 1,2-ethanediol | `job_5c681ce89e934d20b052faefd3094ad0` | 833 s | 12 | 8981 s | 10.2 GB |
| TD-DFT/NTO/UPOP, isolated | `job_cf72c4cefd30468f97b04e736af94254` | 640 s | 12 | 6857 s | 10.2 GB |
| Native-B3LYP cross-checks | `job_2ed640caab404344a5b84dfe1e9574d1`, `job_88fec6f08a664c129a110d7f37c64210` | 794 s, 631 s | 12 | 8591 s, 6764 s | ~10 GB |
| Vertical emission at relaxed S1 | `job_a544318dfa3746eb98edb7312961e50f` | 835 s | 12 | 9054 s | 10.2 GB |
| LR-CPCM equilibrium-condition single points (S0, relaxed S1, relaxed root-2, isolated relaxed S1 in SMD) | `job_0a2bcece4ad046eb9b072346b2ae0a14`, `job_0c1149b3444746c082607e0fd15c895b`, `job_237527a9c0b8406da0e4e211f5ec6c31`, `job_38e80fe7b8bc4b0fbb04ebb23c193d99` | 937 s, 958 s, 1098 s, 1074 s | 10 | 8386–9514 s each | ~10 GB each |
| Cross-check single point at the relaxed S1 geometry without NTO/UPOP features | `job_5fa7ec056eb54b169a504211a6f5cbe8` | 717 s | 12 | 7704 s | ~10 GB |
| Fixed-geometry dielectric probes (water, ethanol, isooctane) | `job_8e19460cd8724129b482486f734d2362`, `job_11e45de6b4bb45edbd4300baf427c976`, `job_a4128d633e7b4ef29f7b858ce5ea67dc` | 884 s, 1288 s, 1112 s | 12 / 4 / 4 | 9491 s, 4833 s, 4192 s | 10.4 / 3.5 / 3.5 GB |
| CPCM dielectric scan, solution geometry (ε = 2 … 78.355) | `job_e1daa632f7c045fb8546b127b50f1d0f`, `job_ed22aadca02f43d3bd9ce506f7987540`, `job_90edb2f9423746f596e022445783e336`, `job_3fe96844b5ff4b35a0440439a1c6148e`, `job_21526c1f44a049ee9ec2cd95d19b7894`, `job_4d88d3df27b24536972b2323aec1164d`, `job_d13f9b85a512444bb0405ccaed832287`, `job_22c9e59d559c4f569e4564a0c781010f` | 1229–1374 s each | 4 | 4731–5134 s each | ≈ 3.4 GB each |
| CPCM dielectric scan, isolated geometry (ε = 2, 5, 10, 20) | `job_8ac8a729a7d24f06bed9c18c4906a98b`, `job_8c437c92f60942f7a0a36e057ab19b62`, `job_8c770b501d014ab98c7ef971c23c9636`, `job_ed1f4811e603402089315fdfde631b6a` | 1207–1337 s each | 4 | ≈ 4700–5100 s each | ≈ 3.4 GB each |
| Vertical emission at the isolated relaxed S1 | `job_b2ee2cf5d3f94838986670ace272749c` | 636 s | 12 | 4586 s | 6.7 GB |
| Cross-geometry emissions (isolated relaxed S1 in SMD; solution relaxed S1 in vacuum) | `job_b433cf644ff24680b0c2097db9a9bbcd`, `job_43df50bf2595468c8e4fd9192e256721` | 914 s, 739 s | 8 | 6593 s, 5315 s | 6.7–7.0 GB |
| Manual-epsilon capability probe | `job_22ca314509064fa69da783c866425e57` | 8 s | 2 | 8 s | 70 MB |
| Benzene method-validation pilots | `job_023d30f2ced7411a814f9023badc712f`, `job_c2ccee69809c4440bc23d5cbcda96d38`, `job_3cf5fb97f13d4bd999ec8235f926f427`, `job_b3f1618715db4917b32014be3d8a2f08` | 44–281 s | 4 | 128–866 s | ≤ 128 MB |
| Transient-spectrum pilots | `job_ecb5e7eb392348b0a016b984a507db4e`, `job_81731d4fa7bd4288861ce14e7ed62cb0` | 44–49 s | 4 | ≈ 130 s | ≈ 120 MB |
| Glycerol solvent probe | `job_18588f4ee7cf4372b3d1a7d5000469ce` | 1.7 s | 2 | 0.4 s | 57 MB |
| Analysis programs (30 successful) | `job_1e8287e0de9f4506832c833c9735aee1`, `job_0fb31f334d4a41e3bf42bf508cf78c08`, `job_aa46afbe36f04b3b85b1e38adab3f002`, `job_48866bfc2b574022949bd01778a78878`, `job_8d12c89c823443c68970b4ef172442cc`, `job_30d22ee14c8a4853b6a16127e8729c93`, `job_1f04d5415a244947a222261a6cc6c499`, `job_fce9cade0bb640bb9df8a6ed82403f3c`, `job_10bb1a03908844339d6e2d5b5550a599`, `job_96b7eae53cec4d14aae9781020bab460`, `job_a5dc784409d64b82876b1a73fe82d7c9`, `job_d31982bec1b54c6b89543c2b44fd9edc`, `job_237329c16b5d46908cb36543b7b1ead4`, `job_3c347f7102fb4511be8d8bd01423320f`, `job_3e9c9b3821b54cec8807a8eeaecb5ceb`, `job_c194d23a9f0541d89ff4f0809225172e`, `job_503202f0afcd4b069e90d2b36132a05a`, `job_554660b07e2e4d2e806adcce78dde8ea`, `job_78604cb8ec4b4058b3d4f52815cfdeaf`, `job_639b8d89c064477dbfe1258ac12d7dd8`, `job_a5a253ddcb0247cdb23960a19fafd204`, `job_ae936400f5f34ce1813c8193827bc600`, `job_80759eaa62e94c4caefedaee6a12f250`, `job_e4fa6948af0d4082a610bb67fbb1f60b`, `job_8b5ea6f6223f452693d28ca9a2860ea5`, `job_adc1c217c680491996763d8a96e96f18`, `job_9ace8b80353349fca895a6656bafff6c`, `job_979efe58ed3f4ef49fb06e5ce8f4e642`, `job_d71d187d765a44b8b521c7245e0910bc` | 1.0–2.1 s each | 1 | 0.11–0.95 s each | 34–63 MB |
| Branch-end single points of the cancelled isolated root-2 branch (no continuum; SMD 1,2-ethanediol) | `job_e8fd4a3a14e94a9d9bc0e37031370e04`, `job_65d3c0f8a2444233a4958e9539f71a9e` | 628 s, 758 s | 12 | 6680 s, 8164 s | 10.4 GB each (group 59.8 / 74.5 GB) |
| Isolated root-2 branch relaxation (cancelled) | `job_a7cb8ae91f2a41259765459ce878b0ad` | 29749 s | 16 | 426929 s (sys 12323 s) | 83.6 GB (group) |
| Submission self-checks (11 successful) | `job_1ae93ebfd8b14f009e2b8de4d8be32ea`, `job_51fda0d932994a32a8cfe3ca994b718e`, `job_dde026e4de8f472aa079ece872b38145`, `job_57ff020a0b244daab4e63e509ee9e51b`, `job_83a8e8ade0b046d5adb12b9c37762791`, `job_c7bd20bb6c8e49fc9702d57f12d500ed`, `job_1a9e02fef5ad4290aad9b6fa739137ea`, `job_fc80bed778e74f6f9db0e7fd8fbe847e`, `job_97899646fc6c4b4b82a2daa13976c391`, `job_dd3bb78d20464eeba94e58459d5f0806`, `job_357eaaede48f4f3aac2561f7cc1e9a75`, `job_9f495dec5a444120904f4cdc74ed7bcf` | 1.3–1.9 s each | 1 | 0.20–0.42 s each | 35–37 MB |
| Failed analysis programs (retained with their logs) | `job_2613f52808c5422ca9f799841b5ac23b`, `job_c71d5de85f1046bba5a8cd434db34139`, `job_66f25b65555a44078a309340970639b3` | 1.2–1.7 s each | 1 | 0.12–0.25 s each | 34–60 MB |

---

## 11. Where the evidence lives

Native inputs, outputs and logs remain at their original workspace paths under `outputs/execution_jobs/<job_id>/`; analysis programs are under `code/`; the machine-readable submission is `report/results.json`, whose `reproducibility.artifact_index` lists every referenced path with the job that produced it. The principal artifacts are:

* `code/wg1_gs_smd.xyz`, `code/wg1_gs_gas.xyz` — optimized S0 geometries of the two models (identical atom ordering);
* `code/wg1_s1_smd.xyz`, `code/wg1_s1_gas.xyz` — converged relaxed-S1 geometries of the solution and isolated models;
* `code/wg1_s2_smd.xyz` — the converged relaxed **root-2** geometry of the solution model (sha256 3176588da43de0ef34ffb2a9044aeabe7612f3be765486e340e04042239e9463, identical to `outputs/execution_jobs/job_a17f2819cdd949d78e19bbf44b1f6eb0/input.xyz`);
* `outputs/execution_jobs/job_5c681ce89e934d20b052faefd3094ad0/stdout.log` and `.../job_cf72c4cefd30468f97b04e736af94254/stdout.log` — the two production optical single points;
* `outputs/execution_jobs/job_edfbb1049a38422abfdea416f56147ad/stdout.log` and `.../job_a544318dfa3746eb98edb7312961e50f/stdout.log` — the solution-model S1 relaxation and its vertical-emission single point;
* `outputs/execution_jobs/job_7ad1c7c43f6d4ced8e5fe58d77defcf5/stdout.log` and `.../job_b2ee2cf5d3f94838986670ace272749c/stdout.log` — the isolated-model S1 relaxation and its vertical-emission single point;
* `outputs/execution_jobs/job_a17f2819cdd949d78e19bbf44b1f6eb0/stdout.log`, `.../job_6fb0494b9d284d3fb7663067e93160f7/stdout.log` and `.../job_166b254612764175a461d550288702b3/stdout.log` — the solution-model root-2 branch relaxation and the two single points at its relaxed geometry;
* `outputs/execution_jobs/job_0a2bcece4ad046eb9b072346b2ae0a14/stdout.log`, `.../job_0c1149b3444746c082607e0fd15c895b/stdout.log`, `.../job_38e80fe7b8bc4b0fbb04ebb23c193d99/stdout.log` and `.../job_237527a9c0b8406da0e4e211f5ec6c31/stdout.log` — the four single points computed under the **equilibrium** LR-CPCM condition (`%tddft CPCMEQ true`);
* `outputs/execution_jobs/job_1e8287e0de9f4506832c833c9735aee1/outputs/wg1_optical_comparison.json`, `.../job_0fb31f334d4a41e3bf42bf508cf78c08/outputs/wg1_relaxation_report.json`, `.../job_aa46afbe36f04b3b85b1e38adab3f002/outputs/wg1_emission_report.json`, `.../job_48866bfc2b574022949bd01778a78878/outputs/wg1_environment_sensitivity.json`, `.../job_8d12c89c823443c68970b4ef172442cc/outputs/wg1_dielectric_scan.json`, `.../job_30d22ee14c8a4853b6a16127e8729c93/outputs/wg1_gas_dielectric_scan.json`, `.../job_1f04d5415a244947a222261a6cc6c499/outputs/wg1_two_environment_emission.json`, `.../job_fce9cade0bb640bb9df8a6ed82403f3c/outputs/wg1_relaxation_comparison.json`, `.../job_10bb1a03908844339d6e2d5b5550a599/outputs/wg1_geometry_environment_decomposition.json` — the nine original analysis outputs;
* `outputs/execution_jobs/job_96b7eae53cec4d14aae9781020bab460/outputs/wg1_second_state_branch.json`, `.../job_a5dc784409d64b82876b1a73fe82d7c9/outputs/wg1_root2_geometry.json`, `.../job_d31982bec1b54c6b89543c2b44fd9edc/outputs/wg1_cpcm_equilibrium_emission.json`, `.../job_237329c16b5d46908cb36543b7b1ead4/outputs/wg1_energy_bookkeeping.json`, `.../job_3e9c9b3821b54cec8807a8eeaecb5ceb/outputs/wg1_energy_bookkeeping_dispersion.json` and `.../job_c194d23a9f0541d89ff4f0809225172e/outputs/wg1_condition_comparison.json` — the six analysis outputs for the root-2 branch, the geometry comparison, the continuum-condition comparison, and the two energy-bookkeeping corrections;
* `outputs/execution_jobs/job_c7bd20bb6c8e49fc9702d57f12d500ed/outputs/wg1_submission_check.json` — the mechanical self-audit of this submission against the public schema (all checks passed);
* `outputs/execution_jobs/job_a7cb8ae91f2a41259765459ce878b0ad/stdout.log` and `.../job_a7cb8ae91f2a41259765459ce878b0ad/input_trj.xyz` — the **cancelled** isolated root-2 branch: its log and its 41-frame optimization trajectory, the record reused in §4.5;
* `code/wg1_isolated_branch_end.xyz` — the geometry at which that branch stopped (sha256 `f8964b69edf7aa0facfcc95c22a80643098fb1bf1f8dc0adcba2f079d26a4f12`, byte-identical to `outputs/execution_jobs/job_a7cb8ae91f2a41259765459ce878b0ad/input.xyz`), on which the two branch-end single points of §4.5 were run;
* `outputs/execution_jobs/job_e8fd4a3a14e94a9d9bc0e37031370e04/stdout.log` and `.../job_65d3c0f8a2444233a4958e9539f71a9e/stdout.log` — the two branch-end single points (no continuum; SMD 1,2-ethanediol);
* `outputs/execution_jobs/job_a5a253ddcb0247cdb23960a19fafd204/outputs/wg1_isolated_branch_trajectory.json`, `.../job_ae936400f5f34ce1813c8193827bc600/outputs/wg1_isolated_branch_end.json`, `.../job_e4fa6948af0d4082a610bb67fbb1f60b/outputs/wg1_isolated_branch_consistency.json` and `.../job_adc1c217c680491996763d8a96e96f18/outputs/wg1_isolated_branch_end_spectrum.json` — the four analysis outputs behind §4.5 (trajectory history, branch-end characterisation, consistency checks, complete ten-root spectrum);
* `outputs/execution_jobs/job_979efe58ed3f4ef49fb06e5ce8f4e642/outputs/wg1_spin_gaps.json` — the singlet–triplet gaps of §6.3, read from the triplet blocks that the production runs printed alongside the singlet blocks.
