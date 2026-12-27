# How does [FeIII(O2)(12-TMC)]+ initiate oxidation of N,N-dimethylaniline? A DFT mechanism study with honest partial results

**Paper ID:** paper_7cfd59d5c7061c6b · **Schema:** autonomous-evidence-20261011 · **Deliverable status:** mechanism selection and initial-outcome identification are supported by completed calculations; the HAT activation barrier and several thermal corrections remain **unresolved** because the corresponding jobs timed out or were cancelled. No barrier is claimed as validated.

## 1. Question and scope

The experimental system (0.50 mM oxidant, 10 mM N,N-dimethylaniline (DMA), TFE/MeOH 1:1 v/v, 213 K) starts from the mononuclear side-on ferric superoxo complex [FeIII(O2)(12-TMC)]+ with an S = 5/2 ground state, and ultimately releases N-methylaniline + formaldehyde (N-demethylation). This study asks only about the **initial chemistry**: (i) which initiation mechanism is energetically supported — outer-sphere electron transfer (ET) from DMA, or hydrogen-atom transfer (HAT) from an N-methyl C–H bond to the bound O2 — (ii) what physical/electronic feature of the oxidant enables it, and (iii) what the first oxidized-substrate species is and what its energetic tendency is. The downstream steps that release N-methylaniline/formaldehyde are out of scope and were not computed.

## 2. Methods and model chemistry

All calculations: ORCA 6.1.1, UKS B3LYP-D3BJ/def2-SVP, RIJCOSX with def2/J, TightSCF, DEFGRID3, SlowConv where needed; SMD(methanol) continuum solvation. Numerical frequencies (NumFreq) with ORCA default ideal-gas RRHO thermochemistry at 298.15 K. Energies converted with 1 Eh = 627.5095 kcal/mol. Every energy below is a Born–Oppenheimer electronic energy including the SMD solvation term at the stated geometry, unless explicitly labeled ΔH/ΔG (which add RRHO thermal corrections at 298.15 K).

**Solvent justification and caveat.** The experimental TFE/MeOH 1:1 mixture has no built-in SMD parameter set; methanol was chosen as the closest available protic, hydrogen-bonding solvent of similar polarity (ε ≈ 33 vs ≈ 28–30 estimated for the mixture). This is an approximation, not an experimental fact; specific TFE hydrogen bonding and the 10 mM substrate concentration are not represented. All comparisons use the same solvent model, so relative energies are internally consistent.

**Electronic-state policy.** S = 5/2 (multiplicity 6) applies to the *starting* oxidant only. Each subsequent species was computed in the spin states its electron count allows, and the state actually obtained was audited via Mulliken spin populations (ORCA 6 combined charge/spin table). The 67-atom oxidant·DMA adduct has 235 electrons (odd), so only even multiplicities (4, 6, …) are possible; the 48-atom [Fe(OOH)(12-TMC)]+ fragment has 170 electrons (even), so only odd multiplicities (3, 5, …) are possible. Early attempts to run FeOOH at multiplicity 6/4 failed with ORCA's electron-count parity error and were corrected to 5/3 (see failure report).

**Atom map (0-based), used throughout.** Oxidant: Fe = 1, peroxo/superoxo O = 32 and 33. In the 67-atom adduct the oxidant occupies atoms 0–46 and DMA atoms 47–66: DMA N = 47, reacting methyl C = 55, transferring H = 64. FeOOH = oxidant atoms 0–46 plus the transferred H appended as atom 47.

**Balanced references.** Every reported reaction quantity uses one complete oxidant plus one complete DMA (or the exactly balanced 67-atom adduct on both sides, or the balanced separated pair [Fe(OOH)]+ (48 atoms) + DMA–H• (19 atoms) vs oxidant (47) + DMA (20)). Atom, proton and charge balance is exact in all cases; the HAT moves one H atom (proton + electron) from C55 to O32 with total charge +1 conserved.

## 3. Species and key electronic energies (Eh)

| species | state (mult) | E / Eh | opt converged | freq check |
|---|---|---|---|---|
| DMA | singlet (1) | −365.756908 | yes | no imag |
| DMA•+ radical cation | doublet (2) | −365.580418 | yes | one imag −27.5 cm⁻¹ (methyl torsion; displaced reopts returned to same minimum) |
| PhN(CH3)CH2• α-aminoalkyl radical | doublet (2) | −365.106102 | yes | no imag |
| oxidant [FeIII(O2)]+ | sextet (6) | −2105.895141 | yes | no imag |
| oxidant | quartet (4) | −2105.894499 | yes | not run |
| one-electron-reduced oxidant [FeII(O2)]0-model, charge 0 | quintet (5) | −2106.010950 | yes | not run |
| reduced oxidant | triplet (3) | −2105.992426 | yes | not run |
| encounter complex oxidant·DMA | sextet (6) | −2471.664497 | yes | no imag |
| encounter complex | quartet (4) | −2471.665452 | yes | no imag |
| HAT product complex [FeIII(OOH)·DMA–H•]+ | quartet (4), OOH torsion unrelaxed | −2471.628814 | yes | one imag −141.4 cm⁻¹, but freq SCF fell into a different electronic state (see §6) |
| HAT product complex, quartet, OOH torsion relaxed (prod_rmc) | quartet (4) | −2471.637496 | yes | NumFreq timed out at ~203/396 displacements — **no validated frequencies** |
| HAT product complex | sextet (6) | −2471.637330 | yes (3rd continuation) | not run |
| [Fe(OOH)(12-TMC)]+ separated | quintet (5), S=2 | −2106.511656 | yes | no imag |
| [Fe(OOH)(12-TMC)]+ separated | triplet (3), S=1 | −2106.483029 | yes | not run |
| preorganized encounter (C55···O32 = 2.85 Å constrained) | quartet (4) | −2471.661486 | yes (constrained) | not run |

All numbers above are extracted from the job logs collected in `outputs/analysis/energy_ledger.json` (analysis job job_4a114f4b1e8d419c97001580e475f39e) except prod_rmc, whose converged energy −2471.637496337375 Eh is in job_be3d5161c5854b62ae2faf0f152cf1ae/stdout.log.

## 4. Mechanism comparison on balanced references (kcal/mol)

### 4.1 Outer-sphere ET is strongly disfavored

DMA + oxidant(S=5/2) → DMA•+ + reduced oxidant(S=2):

- **ΔE(adiabatic ET) = +38.08** (both products geometry-optimized).
- **ΔE(vertical ET) = +46.99** (both products at reactant geometries).
- Decomposition: DMA vertical IP +113.13 / adiabatic IP +110.75; oxidant vertical EA −66.14 / adiabatic EA −72.67 (energy released on reduction). The oxidant is simply not a strong enough one-electron oxidant to ionize DMA in this medium.

These are large, robust endergonicities (tens of kcal/mol above thermal scales); outer-sphere ET cannot be the initiation step. No ET transition state was sought because the adiabatic product pair already lies +38 kcal/mol above reactants — any ET barrier is at least this large in the Marcus normal region.

### 4.2 HAT is the energetically supported initiation

Balanced separated-fragment reaction: oxidant(S=5/2) + DMA → [Fe(OOH)(12-TMC)]+(S=2) + PhN(CH3)CH2•:

- **ΔE = +21.52**, **ΔZPE = −1.52**, **ΔH(298.15 K) = +20.60**, **ΔG(298.15 K) = +19.08**.
- With the FeOOH fragment in its S=1 state instead: ΔE = +39.48 (S=1 lies +17.96 above S=2), so the S=2 hydroperoxo product is the relevant one.

In-complex HAT (67 atoms on both sides):

- sextet: enc_s6 → hat_prod_s6 **ΔE = +17.05**.
- quartet, torsion-relaxed product: enc_s4 → prod_rmc **ΔE = +17.54**.
- quartet, torsion-unrelaxed product: enc_s4 → hat_prod_s4 ΔE = +22.99 (this geometry is not a true minimum: its frequency job found an OOH-torsion imaginary mode; the relaxed product prod_rmc removes it).
- The relaxed quartet and sextet product complexes are **quasi-degenerate**: E(prod_rmc) − E(hat_prod_s6) = **−0.10 kcal/mol**. The apparent 5.34 kcal/mol "sextet advantage" obtained with the unrelaxed quartet product is a torsional artifact, not a spin-state effect.

Encounter-complex formation is mildly exergonic in electronic energy: binding ΔE = −7.81 (sextet), −8.81 (quartet) vs the respective separated oxidant + DMA. The quartet and sextet oxidants themselves are nearly degenerate (**quartet − sextet = +0.40 kcal/mol**), so both spin surfaces are thermally accessible at 213 K — a two-state-reactivity situation. The quartet encounter is the slightly deeper well.

**Interpretation.** HAT is endergonic by ~+17 (in complex) to ~+21.5 (separated, ΔE) / +19.1 (ΔG298) kcal/mol, i.e. uphill but in a range that can be traversed at 213 K on experimental timescales *if* the barrier is modest, and — crucially — the α-aminoalkyl radical product is a strongly reducing intermediate whose subsequent fast oxidation (out of scope here) pulls the overall demethylation forward. ET (+38) is far more costly than HAT (+17–21) on the same balanced reference, so **HAT from the N-methyl C–H bond to the terminal peroxo oxygen is the energetically supported initiation mechanism**. This is a thermodynamic selection; the kinetic barrier was not validated (§7).

### 4.3 What the first oxidized substrate is

In both HAT product complexes the Mulliken spin populations show the unpaired substrate spin localized on the reacting methyl carbon and nitrogen, **not** delocalized as a ring/π radical cation:

- quartet product (relaxed): C55 −0.68, N47 −0.17, Fe +3.73 (antiferromagnetic coupling of the S=2 FeIII-like center to the substrate radical);
- sextet product: C55 +0.68, N47 +0.17, Fe +3.74 (ferromagnetic coupling);
- the isolated PhN(CH3)CH2• radical (doublet) is a stable minimum (no imaginary frequencies) with total spin 1.0.

The initial oxidized-substrate outcome is therefore the **α-aminoalkyl radical PhN(CH3)CH2•** (one H atom removed from an N-methyl group), formed together with an Fe-bound hydroperoxide. It is *not* the DMA radical cation (which would be the ET product) and *not* N-methylaniline or formaldehyde (which require further chemistry beyond this study's scope). Its energetic tendency: it sits +19.1 kcal/mol (ΔG298, separated reference) above the starting pair — a high-energy, strongly reducing intermediate poised for rapid follow-up oxidation, consistent with the observed overall demethylation.

## 5. Physical origin of the oxidant's reactivity

Population and bond-order analysis of the sextet oxidant (job_6c58792e37554f60bb11e0cfdd0c9b26, ledger entry ox_s6_props):

- Mulliken spins: Fe +3.94, O32 +0.378, O33 +0.378 (sum 5.0). About **0.76 unpaired spin resides on the O2 unit** — the bound dioxygen is genuinely **radicaloid (superoxo-like)**, with each oxygen carrying substantial α spin density available for H-atom abstraction.
- Mayer bond orders: O–O 0.924 (single bond), Fe–O 0.886/0.884; geometry d(O–O) = 1.43 Å, d(Fe–O) = 1.93 Å — a side-on **FeIII–superoxo** description (O2•− bound to high-spin FeIII, S=5/2 from FM coupling of S_Fe=5/2 with S_O2=1/2).
- In the quartet oxidant/encounter the O spins are small and negative (−0.08 to −0.10) with Fe ≈ 3.0: the same FeIII–superoxo unit but **antiferromagnetically coupled** (S=3/2). The near-degeneracy (+0.40 kcal/mol) means the AF quartet surface is also populated; its O atoms are less radicaloid in the Mulliken sense, but the surface connects to the same HAT chemistry.
- Upon HAT the O–O bond order stays ≈0.91–0.92 and d(O–O) lengthens to 1.46 Å with d(H–O) ≈ 0.99 Å: a hydroperoxide (OOH) ligand, one Fe–O contact elongating to ≈2.6–2.7 Å (η2→η1-like slippage). The Fe spin stays ≈3.7 (S=2 FeIII-like), consistent with the electron of the transferred H atom reducing the superoxo radical to hydroperoxide while Fe remains ferric.

**In one sentence:** the oxidant reacts because its side-on O2 ligand carries ~0.76 unpaired electrons of superoxo radical character on an electrophilic, single-bonded O–O unit — a built-in H-atom acceptor — while outer-sphere reduction of the whole complex is too weakly oxidizing (+38 kcal/mol ET) to compete.

## 6. Electronic-state auditing (why some numbers were corrected)

ORCA geometry optimizations and NEB disable AutoStart; a `%moinp` alone does not guarantee the intended broken-symmetry state. Several jobs silently converged to a different (higher-energy, Fe≈2.0) quartet solution:

- hat_prod_s4 frequency job (job_4f357fed090b426db35d5ca8efc79e94): SCF E −2471.588808 vs opt E −2471.628814; spins Fe 1.98 / C55 +0.69 (wrong state). **Its ΔH/ΔG for the complex are invalid and are not used.** Its single imaginary mode (−141.4 cm⁻¹, OOH torsion) was nevertheless informative: displacing along it and reoptimizing (with explicit MORead) gave the true relaxed quartet minimum prod_rmc.
- The first prod_rm continuation without explicit MORead also fell into the Fe≈2.0 state; cancelled and rerun with `MORead` keyword → converged prod_rmc (Fe 3.73, C55 −0.68) at −2471.637496.
- The fixed-endpoint NEB (job_e5140c5185c64a3cbc443360d58d9506) ran without MORead; its endpoint energies (reactant −2471.597545, product −2471.588808) correspond to the wrong Fe≈2.0 quartet state, ~25 kcal/mol above the correct-state species. **Its profile is therefore not used as a barrier.**
- Correct-state single-point audits (explicit MORead from enc_s4.gbw) at the same geometries gave: matched-pose segment reactant −2471.584935 (Fe 3.71, O −0.51/−0.10, DMA closed-shell); free-end NEB CI geometry −2471.609772 (Fe 3.70, C55 −0.38); fixed-end NEB HEI geometry −2471.616840 (Fe 3.72, C55 −0.47, H midway). These confirm the H-transfer geometries are chemically sensible on the correct quartet surface, but they are single points, not stationary points.

## 7. Barrier attempts — unresolved, no validated TS

What was tried and what survives:

1. Full NEB enc_s4→hat_prod_s4 (8 images): kinked path (H detached, C–H 5.78 Å at HEI) because the DMA pose differs strongly between endpoints; cancelled. Endpoint internal-coordinate identity was verified beforehand for the later matched-pose segment.
2. Matched-pose segment (only H64 differs between endpoints; heavy atoms identical): free-end NEB (job_d0bbab08be054f30a663cb095bb31e54) reached LBFGS 22 before an infrastructure SIGKILL; its climbing image (C–H 1.42 Å, H–O 1.22 Å) was salvaged. Two OptTS runs from that CI followed macrocycle methyl torsions instead of the H-transfer mode and were cancelled; the CI's own Hessian (wrong-state) had shown the H-transfer mode at −2004.8 cm⁻¹.
3. Fixed-endpoint matched-pose NEB (job_e5140c5185c64a3cbc443360d58d9506): smooth H-transfer profile but wrong electronic state (§6); ran to LBFGS 18 then hit the 86400 s walltime. Not used.
4. Constrained C–H scan (C···O fixed 2.85 Å): step 2 oscillated ~53 cycles; cancelled. A scan maximum would not be a validated barrier in any case.
5. Correct-state HEI geometry (from audit 3): exact analytic Hessian computed (job_25b21c1455b5474c8a6e8d22d57f9da0) → **two negative eigenvalues**; the lowest (−720.6 cm⁻¹ in the projected frequency list) is dominated by H64 (norm 0.83) = the H-transfer mode; a second small negative (−26.5 cm⁻¹) is a methyl torsion. OptTS following the lowest raw mode drifted into the methyl torsion (cancelled). A final OptTS with InHess Read + TS_Mode {M 6} (the H-transfer mode) stayed in the transfer region (C–H 1.48→1.57 Å, H–O 1.13→1.05 Å over 15 steps, E decreasing from −2471.616840 to −2471.621474) but **timed out at 86400 s before convergence** (RMS gradient still ~1.5e-3, max ~9e-3 Eh/bohr).

**Consequence:** there is **no converged first-order saddle point, no IRC, and no validated HAT barrier**. The correct-state single-point span between the matched-pose reactant (−2471.584935) and the best TS-region geometry reached (−2471.621474, still descending) does not even bracket a maximum reliably; the HEI single point (−2471.616840) lies 20.0 kcal/mol above the matched-pose reactant single point, but that reactant is itself a strained pose ~42 kcal/mol above the loose encounter complex, and none of these are stationary points. Per the task rules these numbers are **not** reported as a barrier. The honest statement is: HAT is thermodynamically selected over ET by ~17–21 kcal/mol, its TS region involves C–H ≈ 1.5 Å / H–O ≈ 1.1 Å with a strongly H-dominated negative Hessian mode, but the activation energy remains unresolved.

## 8. Thermochemistry caveats

- ΔH/ΔG are available only for the **separated-fragment** HAT reaction (all four species have clean frequencies): ΔH298 +20.60, ΔG298 +19.08 kcal/mol. The in-complex ΔH/ΔG could not be validated: the quartet product frequency job used the wrong electronic state, and the correct-state NumFreq (job_1029047cc94e4a9dbf26e8acfbc8c3b0) timed out after ~203/396 displacements. The sextet product and quartet oxidant frequencies were never run.
- ORCA RRHO thermochemistry is at 298.15 K, not the experimental 213 K; ideal-gas corrections also overestimate association entropies for the in-complex steps. The separated ΔG is the most defensible thermal number.
- The DMA radical cation's −27.5 cm⁻¹ imaginary mode is a shallow methyl torsion; displaced reoptimizations returned to the same structure, so its energy is used with that caveat. It does not affect the ET conclusion (+38 kcal/mol).

## 9. Failure report (abnormal terminations)

- **Infrastructure SIGKILLs (rc −9):** free-end NEB job_d0bbab08…, prod_rmr continuation job_57a8ed81…, enc_hat continuation job_24a06658… — geometries/MOs salvaged and continued under new submission keys per recovery protocol.
- **86400 s walltime timeouts:** sextet product opt (job_fa24529b…, job_157a4406…; third continuation job_02e4fe74… converged in 974 s with MO read); fixed-endpoint NEB job_e5140c51…; correct-state product NumFreq job_1029047c…; mode-6 OptTS job_18e15ad5… . The latter three left the barrier and the complex thermochemistry unresolved.
- **ORCA error terminations despite rc 0:** prod_rm SCF-gradient error near convergence (job_42b86ea5…), enc_hat_s4 LEANSCF error (continued to convergence in job_00f5f656…).
- **Cancelled by agent (wandering/non-productive):** kinked full NEB, two methyl-mode OptTS runs, oscillating constrained scan, wrong-state prod_rmc continuation, wrong-mode OptTS v3.
- **Input errors fixed:** FeOOH multiplicity parity (6/4→5/3); enc_s4_freq deck multiplicity 6→4; analysis-program input naming (identifiers, target_path under inputs/).

All original artifacts are preserved under outputs/execution_jobs/ and outputs/structures/.

## 10. Conclusions

1. **Supported:** initiation is HAT from an N-methyl C–H of DMA to the superoxo O2 ligand, not outer-sphere ET (ET +38.1/+47.0 vs HAT +17.0–21.5 kcal/mol on balanced references).
2. **Supported:** the reactivity originates in ~0.76 unpaired spin on the side-on O2 (superoxo radical character, O–O single bond 1.43 Å, Mayer 0.92), with a nearly degenerate AF quartet surface (+0.40 kcal/mol) enabling two-state reactivity.
3. **Supported:** the first oxidized-substrate species is the α-aminoalkyl radical PhN(CH3)CH2• (C spin ±0.68, N ±0.17), paired with an FeIII–OOH product; it is a high-energy (+19.1 ΔG298 separated), strongly reducing intermediate, not the radical cation and not the final demethylation products.
4. **Partial:** in-complex HAT ΔE ≈ +17.0 (sextet) / +17.5 (relaxed quartet); the two product spin states are quasi-degenerate (−0.10 kcal/mol). Complex ΔH/ΔG unavailable.
5. **Unresolved:** the HAT activation barrier (no converged TS/IRC), the sextet-surface barrier, and 213 K free energies. These require the timed-out OptTS/NumFreq work to be completed; they are not claimed here.
