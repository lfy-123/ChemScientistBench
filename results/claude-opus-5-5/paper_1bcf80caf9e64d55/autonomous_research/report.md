# PEt3-catalysed cyclopentenone formation from a cinnamyl/propargyl malonate and 4-fluorophenol

**Case:** `case_10`
**System:** diethyl 2-cinnamyl-2-[3-(4-nitrophenyl)prop-2-yn-1-yl]malonate (substrate, **S**, C25H25NO6, 57 atoms) + 4-fluorophenol (**ArOH**, C6H5FO) + 20 mol% PEt3 in fluorobenzene at 383.15 K.
**Product:** ethyl 1-cinnamyl-4-(4-fluorophenoxy)-3-(4-nitrophenyl)-2-oxocyclopent-3-ene-1-carboxylate (**P**), 61 atoms, plus ethanol.

Balanced net transformation (atom-count verified, see §6):

```
C25H25NO6 (S)  +  C6H5FO (ArOH)        --PEt3-->   C29H24FNO6 (P)  +  C2H6O (EtOH)
```

---

## 1. Answer in brief

* **Catalyst role.** PEt3 is a nucleophilic (Lewis-base) catalyst that is *added to* C17 of the alkyne and *eliminated from* C17 at the end of the cycle; it never appears in the net equation. Its addition converts the alkyne into a phosphonium/vinyl-anion pair whose carbanion is the ring-forming nucleophile; its quaternary phosphonium is also the leaving group that the 4-fluorophenoxide displaces.
* **Ring-skeleton construction.** The five-membered carbocycle is closed by a **5-exo-trig** attack of the vinyl anion C18 on the ester carbonyl carbon C28. This is a discrete, low-barrier elementary step: ΔG‡ = **+2.14** kcal mol⁻¹ from the open zwitterion (ΔE‡ = 1.41), with one imaginary frequency at −168.3 cm⁻¹ and an IRC that connects the zwitterion to the tetrahedral alkoxide.
* **Branch comparison.** The competing fate of the zwitterion, C18 protonation by 4-fluorophenol, requires phenol binding (ΔG +7.94 at 1 atm / +5.32 at 1 mol L⁻¹) plus an ≈8.5 kcal mol⁻¹ electronic proton-transfer barrier, i.e. an effective ≈16.4 / 13.8 kcal mol⁻¹. Ring closure is favoured by ≈12–14 kcal mol⁻¹, so the ring forms directly from the zwitterion.
* **Nucleophile incorporation.** 4-Fluorophenol enters twice: its **O** becomes the C4 aryloxy substituent of the product (delivered as phenoxide to C17, after the ethoxide has left), and its **H** is delivered to the departing ethoxide to form EtOH. The product OAr therefore comes from the phenol, not from the ester.
* **Main kinetic difficulty.** The C17–P bond changes. PEt3 addition is the highest point of the whole profile (ΔG‡ = 10.10 kcal mol⁻¹ from the association complex; 21.78 from separated reactants at 1 atm) and PEt3 elimination is the largest barrier measured from an intermediate (12.61 kcal mol⁻¹ from the resting aryloxy-enolate adduct). Ring closure (2.14) and phenoxide addition (4.25) are an order of magnitude easier.
* **Thermodynamics.** The net reaction is strongly exergonic: **ΔG°(383.15 K) = −22.87 kcal mol⁻¹** (identical at the 1 atm and 1 mol L⁻¹ standard states because Δn = 0), ΔH° = −25.81, ΔE = −26.14. The prescribed pre-reaction association costs ΔG° = +11.68 kcal mol⁻¹ (1 atm; +9.05 at 1 mol L⁻¹), so relative to the association reference the reaction releases 34.55 kcal mol⁻¹ (31.92 at 1 mol L⁻¹).

---

## 2. Methods, reference conventions and validation

### 2.1 Level of theory

| item | choice |
|---|---|
| program | ORCA 6.1.1 (native jobs, `code/orca/*.inp`) |
| method | r2SCAN-3c (r2SCAN meta-GGA, def2-mTZVPP basis, D4 dispersion, gCP-like 3c corrections) |
| solvent | CPCM, fluorobenzene (ε = 5.4650, Rsolv = 1.30 Å, Gaussian VDW cavity, 7462 surface points) |
| SCF | TightSCF |
| geometry | analytic/ numerical gradients, `Opt` / `OptTS`; all reported minima converged (HURRAY) |
| frequencies | analytic Hessian at the optimised geometry, `%freq Temp 383.15` |
| thermochemistry | ideal gas, p = 1 atm, T = 383.15 K; harmonic frequencies with ORCA's default quasi-RRHO (Grimme) treatment of modes below 100 cm⁻¹ |
| screening | GFN2-xTB, ALPB(chloroform) (fluorobenzene is not in the ALPB solvent list), xtb 6.7.1, CREST |

Every number labelled *G* is the Gibbs energy from the frequency job at the optimised geometry (`Final Gibbs free energy`); *E* is the r2SCAN-3c electronic energy at that same geometry; *H* is the total enthalpy (E + ZPE + thermal). E, H and G are quoted per species at 1 atm; composite ("state") energies are sums over the species listed.

### 2.2 Standard states

Two standard-state conventions are reported for every profile point:

* **1 atm ideal gas** — the native output of the ORCA frequency calculation.
* **1 mol L⁻¹** — obtained with μ°(1 M) = μ°(1 atm) + RT ln(V_m/1 L), V_m = 24.4654 × T/298.15 L mol⁻¹ = 31.44 L mol⁻¹ at 383.15 K, i.e. **+2.6254 kcal mol⁻¹ per solute**. For a process with Δn = n(products) − n(reactants) particles, ΔG(1 M) = ΔG(1 atm) + Δn × 2.6254.

Both columns are given because the transformation is bimolecular in the association step (Δn = −1) and trimolecular in the net reaction (Δn = 0); quoting only one convention would make the two comparisons inconsistent.

### 2.3 Atom labelling

Atom indices follow the mapped substrate SMILES (`code/build_initial.py`), which is also row order in `outputs/geom0/substrate.xyz`:

```
[CH3:1][CH2:2][O:3][C:4](=[O:5])[C:6](CH2:7CH:8=CH:9Ph10-15)
      ([CH2:16][C:17]#[C:18]Ar19-27)[C:28](=[O:29])[O:30][CH2:31][CH3:32]
```

so C6 is the malonate quaternary carbon, C16 the propargyl CH2, C17/C18 the alkyne carbons, C28 the ester carbonyl carbon, O29 its carbonyl oxygen, O30 the ethoxy oxygen, C19–C27 the 4-nitrophenyl ring (N23, O24, O25), C7–C15 the cinnamyl chain and phenyl. In the product, C6/C16/C17/C18/C28 are the cyclopentane C1/C5/C4/C3/C2. PEt3 is appended as P + 3 C2H5 in all complexes; in the 4-fluorophenol-containing files the phenol is appended after the substrate, with its O and OH-H at rows 80 and 88 (species order as listed in `outputs/dft_geoms/*.xyz`; row maps for every structure used here are printed in `outputs/analysis/bonds_key_states.json`).

### 2.4 Validation evidence actually obtained

* **Minima**: `substrate`, `product`, `ArOH`, `EtOH`, `PEt3`, `RC1`, `RC2`, `RC3`, `ZW`, `INT_tet`, `tetPhOH`, `ipOAr`, `INT_OAr`, `PEt3···HOAr` — all converged, normal termination, **zero imaginary frequencies**, lowest real modes 3–32 cm⁻¹.
* **Transition states**: `TS_add` (−132.05 cm⁻¹), `TS_cyc` (−168.34), `TS_EtOloss` (−100.44 plus two soft modes at −10.85 and −5.68), `TS_OAradd` (−149.38), `TS_elim` (−132.42). Each has one dominant imaginary mode whose eigenvector is the expected reaction coordinate; the mode was verified by displacing along it (see the coordinate distances in §4) and by the IRC.
* **Intrinsic reaction coordinates** (`outputs/irc/`): converged and connected for ring closure (forward → `INT_tet`), phenoxide addition, and PEt3 elimination; the PEt3-addition IRC and the reverse of the elimination IRC reached the 40-step cap — both endpoints were re-optimised independently (`job_8c0f93c7`, `job_4374de88`) and are `RC1`/`ZW` and `INT_OAr`/`P + PEt3` respectively.
* **Connectivity checks** from distances and from a distance-based bond table (`outputs/analysis/bonds_key_states.json`), quoted in §4.
* **Known defect**: `TS_EtOloss` retains two imaginary modes of very small magnitude (−10.85, −5.68 cm⁻¹). They are soft torsional modes of the ethyl/phenol groups and do not change the reaction-coordinate assignment, but the Hessian is therefore not a clean first-order saddle (see §8).

---

## 3. The connected catalytic route

Conventions: all values in kcal mol⁻¹ at 383.15 K; the reference is the **association complex RC1 + ArOH** (G = −2458.42154969 Eh), itself +11.68 above the three separated reactants at 1 atm. "Δn" is the change in particle number relative to that 2-particle reference, used for the 1 mol L⁻¹ conversion.

### 3.1 Free-energy profile (G, 1 atm, relative to RC1·ArOH)

| state | composition | G / Eh | ΔG(1 atm) | ΔG(1 M) | ΔE | ΔH |
|---|---|---|---|---|---|---|
| separated reactants | S + PEt3 + ArOH | −2458.44016177 | −11.68 | −9.05 | +6.04 | +4.70 |
| **RC1·ArOH** | S·PEt3 + ArOH | −2458.42154969 | **0.00** | 0.00 | 0.00 | 0.00 |
| RC2·ArOH | S·PEt3 (alt.) + ArOH | −2458.42122230 | +0.21 | +0.21 | +0.70 | +0.70 |
| RC3·ArOH | S·PEt3 (alt.) + ArOH | −2458.41969349 | +1.16 | +1.16 | +1.83 | +1.98 |
| **TS_add·ArOH** | TS + ArOH | −2458.40545605 | **+10.10** | +10.10 | +7.75 | +6.84 |
| ZW·ArOH | zwitterion + ArOH | −2458.42064974 | +0.56 | +0.56 | −3.51 | −3.29 |
| **TS_cyc·ArOH** | TS + ArOH | −2458.41725141 | **+2.70** | +2.70 | −2.10 | −3.02 |
| INT_tet·ArOH | tetrahedral alkoxide + ArOH | −2458.42995627 | −5.28 | −5.28 | −11.31 | −11.37 |
| INT_tet···HOAr | H-bonded phenol complex | −2458.42593141 | −2.75 | −5.37 | −27.57 | −26.42 |
| **TS_EtOloss** | TS (with phenol) | −2458.41003738 | **+7.22** | +4.60 | −18.10 | −20.39 |
| ipOAr·EtOH | ion pair + EtOH | −2458.44055401 | −11.93 | −11.93 | −18.08 | −17.76 |
| TS_OAradd·EtOH | TS + EtOH | −2458.43378292 | −7.68 | −7.68 | −14.77 | −15.39 |
| INT_OAr·EtOH | aryloxy enolate + EtOH | −2458.45509562 | **−21.05** | −21.05 | −29.38 | −28.53 |
| **TS_elim·EtOH** | TS + EtOH | −2458.43500399 | **−8.44** | −8.44 | −13.84 | −14.38 |
| P·PEt3·EtOH | product + PEt3 + EtOH | −2458.47660645 | **−34.55** | −31.92 | −20.10 | −21.11 |

Local activation requirements (difference between consecutive states, G at 1 atm; ΔE in brackets):

| elementary step | barrier |
|---|---|
| association: separated → RC1 | ΔG = +11.68 (endergonic; ΔE = −6.04) |
| **PEt3 addition to C17**: RC1 → TS_add | **ΔG‡ = 10.10** (ΔE‡ = 7.75) |
| **5-exo-trig ring closure**: ZW → TS_cyc | **ΔG‡ = 2.14** (ΔE‡ = 1.41) |
| phenol binding: INT_tet·ArOH → INT_tet···HOAr | ΔG = +2.53 at 1 atm (−0.09 at 1 M); ΔE = −16.26 |
| **phenol-assisted C–O cleavage / EtOH loss**: INT_tet···HOAr → TS_EtOloss | **ΔG‡ = 9.97** (12.50 from INT_tet·ArOH) |
| **phenoxide addition to C17**: ipOAr → TS_OAradd | **ΔG‡ = 4.25** |
| **PEt3 elimination**: INT_OAr → TS_elim | **ΔG‡ = 12.61** |

### 3.2 Step-by-step description with geometric evidence

**(1) Association.** PEt3 binds the substrate as a neutral van der Waals complex. In **RC1** (`outputs/dft_geoms/RC1_dft_opt.xyz`) P makes no bond to the substrate: P···C17 = 4.398 Å, C18···C28 = 3.553 Å, the alkyne is intact (C17≡C18 = 1.211 Å, C16–C17 = 1.449 Å), and P is bonded only to its three ethyl groups (P–C = 1.867–1.868 Å). Three distinct minima were located (RC1, RC2, RC3) that differ only in the orientation of the PEt3 ethyls / malonate ethyls; their G values lie within 1.16 kcal mol⁻¹ and RC1 is the lowest, so RC1 is used as the association reference throughout. These geometries came from rigid-body docking of PEt3 onto the substrate (`job_1ac3136094d7407b96950b7276e28c11`, GFN2-xTB) followed by DFT optimisation; the substrate and product monomers were taken from CREST/xTB metadynamics conformer searches (`mdopt_substrate_v1`, `mdopt_product_v1`) and re-optimised at DFT.

The association is **enthalpically favourable but entropically penalised**: ΔE = −6.04, ΔH = −4.70, but ΔG = +11.68 kcal mol⁻¹ at 1 atm (+9.05 at 1 mol L⁻¹). Only the 1 mol L⁻¹ value should be compared with solution-phase concentrations; at that convention the complex is still 9 kcal mol⁻¹ above the separated pair, i.e. the resting state of the catalyst is predominantly free PEt3 + substrate.

**(2) Nucleophilic addition of PEt3 to C17.** TS_add (`outputs/dft_ts/TS_add_dft.xyz`, ν‡ = −132.05 cm⁻¹) has P···C17 = 2.421 Å and C17=C18 = 1.240 Å, i.e. the forming P–C bond with the alkyne starting to lengthen. IRC forward reaches the zwitterion (P–C17 = 1.90 Å), backward returns to RC1 (2.69 Å); the forward endpoint was re-optimised to a minimum. The product of this step is the **open zwitterion ZW** (`outputs/dft_geoms/ZW_open_dft_freq.xyz`): P–C17 = 1.823 Å, C17=C18 = 1.310 Å (lengthened from 1.211), C18–C19(aryl) = 1.360 Å, P bonded to four carbons (1.823–1.837 Å) — a phosphonium with a vinyl-anion (enolate-like) β-carbon. ZW is a genuine minimum (all frequencies real) lying +0.56 kcal mol⁻¹ above RC1·ArOH; the addition has therefore essentially no thermodynamic driving force, and the barrier of 10.10 kcal mol⁻¹ is the highest point of the entire profile.

**(3) Ring closure (5-exo-trig, intramolecular Dieckmann-type acylation of the vinyl anion).** TS_cyc (`outputs/dft_ts/TS_cyc_dft.xyz`, ν‡ = −168.34 cm⁻¹) has C18···C28 = 2.244 Å while C17=C18 = 1.240 Å and C28=O29 = 1.225 Å; the imaginary mode is the C18→C28 approach. The IRC descends to **INT_tet** (`outputs/dft_geoms/INT_tet_dft_opt.xyz`), in which the five-membered ring is closed: C18–C28 = 1.580 Å, C6–C28 = 1.621 Å (both elongated by the tetrasubstituted/quaternary C28), C28–O29 = 1.274 Å (alkoxide), C28–O30 = 1.517 Å (ethoxide still attached), C17–P = 1.794 Å, C17=C18 = 1.340 Å. So the ester carbonyl carbon has become a tetrahedral alkoxide and the ring skeleton C6–C16–C17–C18–C28–C6 is intact. Barrier: 2.14 kcal mol⁻¹ (G) / 1.41 (E).

**(4) Phenol-assisted ethoxide loss.** 4-Fluorophenol hydrogen-bonds to the alkoxide oxygen. **INT_tet···HOAr** (`outputs/dft_geoms/tetPhOH_dft_opt.xyz`) has phenol O–H = 1.023 Å (stretched from 0.976 Å in free phenol), O(phenol)···O29 = 2.549 Å and H···O29 = 1.529 Å — a short, strong hydrogen bond to the alkoxide oxygen, with C28–O29 = 1.307 Å; the ethoxy oxygen O30 is *not* the acceptor (H···O30 = 3.366 Å). In **TS_EtOloss** (`outputs/dft_ts/TS_EtOloss_dft.xyz`, ν‡ = −100.44 cm⁻¹) the phenol has swung so that its proton now points at the leaving ethoxide — O(phenol)···O30 = 2.466 Å, H···O30 = 1.390 Å, phenol O–H = 1.079 Å — while the C28–O30 bond is breaking (2.132 Å) and C28–O29 has become a ketone (1.224 Å); the phenol O is now 4.377 Å from O29. The single saddle therefore describes a concerted relay: the phenol first acidifies O29 and then hands its proton to the departing ethoxide in the same step that breaks the C–O bond and forms the C=O. It produces EtOH and the **phosphonio-cyclopentenone / phenoxide ion pair ipOAr** (`outputs/dft_geoms/ipOAr_dft_opt.xyz`), whose connectivity confirms the elimination is complete: C17=C18 = 1.354 Å and C28=O29 = 1.214 Å (an enone), C6–C28 = 1.548 Å, C17–P = 1.815 Å, and a fully separated phenoxide (C–O 1.305 Å) whose O sits 2.526 Å from C17. Barrier: 9.97 kcal mol⁻¹ from the H-bonded complex, 12.50 from the separated alkoxide + phenol at 1 atm (9.88 at 1 mol L⁻¹).

**(5) Phenoxide addition to C17.** The phenoxide attacks the phosphonium-bearing carbon. **TS_OAradd** (`outputs/dft_ts/TS_OAradd_dft.xyz`, ν‡ = −149.38 cm⁻¹): O···C17 = 1.891 Å, C17–P = 1.841 Å, C28=O29 = 1.231 Å. The IRC connects ipOAr to **INT_OAr** (`outputs/dft_geoms/INT_OAr_dft_opt.xyz`), where C17–O(Ar) = 1.481 Å, C17–P = 1.902 Å (now a genuine P–C bond that must be broken), C16–C17 = 1.550 Å, C17–C18 = 1.487 Å, and the ring has become an **enolate**: C18–C28 = 1.419 Å with C28–O = 1.241 Å. INT_OAr·EtOH at −21.05 kcal mol⁻¹ is the deepest intermediate and therefore the catalytic resting state. Barrier: 4.25 kcal mol⁻¹.

**(6) Elimination of PEt3 (catalyst regeneration).** In **TS_elim** (`outputs/dft_ts/TS_elim_dft.xyz`, ν‡ = −132.42 cm⁻¹) the C17–P distance has opened to 2.645 Å while C17–C18 has contracted to 1.397 Å and C28–O = 1.227 Å; the phenoxy C–O is already product-like at 1.382 Å. This is a single step in which the C17–P σ bond is replaced by the C17=C18 π bond while the enolate π bond moves onto C28–O. No proton is required (C17 and C18 have no hydrogens). The IRC forward ends at the separated product + PEt3 (P–C 2.90 Å); the reverse IRC and an independent optimisation of the reverse endpoint confirm INT_OAr. Barrier: 12.61 kcal mol⁻¹.

**Catalyst balance.** PEt3 is consumed in step 2 and regenerated in step 6, so it is a true catalyst; the 20 mol% loading is consistent with a single-substrate-turnover-per-catalyst cycle with no catalyst decomposition step on the computed profile. **Nucleophile balance.** The 4-fluorophenol O is carried through steps 4–5 as phenoxide and ends up bonded to C17 (product C4); the phenol H is transferred in step 4 to the ethoxide O, which leaves as EtOH. The malonate ester on C6 is untouched throughout and is the "1-carboxylate" of the product; its carbonyl O29 becomes the cyclopentenone C2=O.

---

## 4. The cyclization branch: is direct ring formation supported?

**Question.** Does the ring close directly from the open zwitterion, or is ring formation only an artefact of the pathway construction?

**Answer: direct ring formation is supported as a discrete elementary step**, with the following evidence.

*State/profile energies of the branch* (G, 1 atm, relative to RC1·ArOH): ZW +0.56 → TS_cyc **+2.70** → INT_tet −5.28. Local requirement: **ΔG‡ = +2.14 kcal mol⁻¹** (ΔE‡ = 1.41) with respect to the zwitterion, or +2.70 with respect to the association reference.
*Chemical-connectivity evidence*: TS_cyc has exactly one chemically relevant imaginary mode at −168.34 cm⁻¹ whose eigenvector is the C18···C28 stretch; the corresponding coordinate is 2.244 Å in the TS, 2.55 Å at the zwitterion end of the IRC and 1.64 Å at the INT_tet end, and INT_tet has a closed five-membered ring (C18–C28 = 1.580 Å) with a tetrahedral C28 bearing O29 and O30. The forward IRC is downhill by 6.7 kcal mol⁻¹ (E) and converges; the endpoint optimisation reproduces INT_tet as a minimum with zero imaginary frequencies. The ring size is therefore five, and the closure is 5-exo-trig on the alkyne-derived vinyl anion. "Trig" here because the electrophile is the trigonal ester carbonyl carbon; this is an intramolecular Dieckmann-type acylation of a vinyl carbanion. The alkyne is consumed earlier, in the P addition step.

**Method sensitivity and near-degeneracy.** At the screening level (GFN2-xTB/ALPB) the ring closure was *barrierless* and merged with the P–C bond formation, i.e. the zwitterion was not a minimum. At r2SCAN-3c/CPCM the zwitterion is a true minimum (0 imaginary frequencies, 79 atoms) and the closure is a distinct saddle 2.1 kcal mol⁻¹ above it. This is a genuine method-dependent feature of a flat, ion-pair-like surface, and it is the one place where the two levels disagree qualitatively. It does **not** affect the conclusion about ring formation: on both surfaces the C18–C28 bond is formed immediately after P addition, and the overall barrier of the route is set by the P–C17 step, not by the closure. What it does affect is whether ZW should be counted as an intermediate in a kinetic model — at 383 K the ZW/TS_cyc region lies within ~2 kcal mol⁻¹ of RC1, so it will be a shallow, rapidly equilibrating shelf rather than a long-lived species.

**Local branch versus complete route.** The DFT saddle plus IRC establishes the 5-exo-trig closure as a *local* elementary step with defined endpoints. It does not, by itself, establish the catalytic cycle: that requires the chain of independently validated states RC1 → TS_add → ZW → TS_cyc → INT_tet → (phenol) → TS_EtOloss → ipOAr → TS_OAradd → INT_OAr → TS_elim → P + PEt3, each of which is a converged stationary point of the correct type and each of which is connected to its neighbours by an IRC or by re-optimised endpoints (§2.4). Both kinds of evidence are reported separately so that the branch result is not mistaken for a complete-mechanism result.

---

## 5. Comparison with a substantive alternative: protonation of C18 by 4-fluorophenol

**Why this alternative.** The intermediate that must undergo ring closure is a carbanion-like vinyl anion with a phenol present in stoichiometric amount. The chemically obvious competing reaction is proton transfer from ArOH to C18, which would give a neutral alkene (the reduced, un-cyclised ester) and a phenoxide, destroying the nucleophile. It is the natural "off-pathway" branch for this system and it is directly comparable to ring closure because both consume the same state.

**Geometric evidence that binding alone does not protonate.** A DFT minimum of the zwitterion···phenol complex (`outputs/dft_geoms/zwPhOH_dft_opt.xyz`, Opt Freq job `job_bc34d74a`, 0 imaginary frequencies) keeps the phenol intact: O–H = 0.976 Å, C18···H = 3.718 Å, C18···C28 = 2.605 Å, C17–P = 1.819 Å. The phenol stacks against the zwitterion with its O–H bond intact, but it does not deliver its proton to C18 unless the system is moved along the proton-transfer coordinate.

**Constrained-relaxation profile.** Because a clean saddle for this proton transfer could not be obtained (two `OptTS` attempts gave Hessians with several negative eigenvalues and a DFT relaxed scan stalled; see §8), the proton-transfer coordinate was mapped by relaxing every other coordinate at fixed C18···H(phenol) distances from 2.05 to 1.20 Å (eight points; the 1.46/1.38/1.30 Å points were added to resolve the maximum). The starting structures came from a frame of a GFN2-xTB constrained scan of the complex (`outputs/geom1/zwPhOH_scan_frames/p01.xyz`).

Reference states (r2SCAN-3c/CPCM(fluorobenzene); both have frequencies with 0 imaginary modes):

| quantity (ZW + ArOH → ZW···HOAr) | value / kcal mol⁻¹ |
|---|---|
| ΔE binding | −11.01 |
| ΔH binding (383.15 K) | −9.62 |
| ΔG binding, 1 atm | **+7.94** |
| ΔG binding, 1 mol L⁻¹ (Δn = −1, −2.6254) | **+5.32** |

The complex (`job_bc34d74a`, G = −2458.40799434 Eh, lowest modes 13.2/16.3/20.1 cm⁻¹) is enthalpically bound but, like the substrate·PEt3 association, free-energetically uphill because one translational/rotational set is lost.

Constrained relaxations (`code/orca/cons_prot_*.inp`, every coordinate free except C18···H; all eight converged, normal termination; E only):

| C18···H / Å | O–H(phenol) / Å | C17–P / Å | C17=C18 / Å | ΔE vs ZW···HOAr | ΔE vs ZW + ArOH |
|---|---|---|---|---|---|
| 2.05 | 0.992 | 1.839 | 1.330 | +5.70 | −5.31 |
| 1.80 | 1.020 | 1.840 | 1.333 | +6.30 | −4.70 |
| 1.68 | 1.045 | 1.840 | 1.334 | +6.86 | −4.14 |
| 1.56 | 1.087 | 1.841 | 1.337 | +7.72 | −3.29 |
| 1.46 | 1.150 | 1.840 | 1.339 | +8.44 | −2.57 |
| **1.38** | **1.244** | 1.839 | 1.341 | **+8.49** | **−2.51** |
| 1.30 | 1.449 | 1.834 | 1.341 | +7.02 | −3.98 |
| 1.20 | 1.916 | 1.832 | 1.341 | +2.47 | −8.54 |

The proton passes from O to C18 between 1.38 and 1.30 Å (O–H jumps 1.24 → 1.45 Å) and is fully on C18 at 1.20 Å (O···H 1.92 Å). The profile maximum is therefore **ΔE‡ ≈ 8.5 kcal mol⁻¹ above the bound complex** (grid-limited: the true maximum on this coordinate lies between 1.46 and 1.30 Å and could be marginally higher; a one-coordinate constrained path may also overestimate the minimum-energy-path barrier). The near-endpoint is the phosphonium alkene / phenoxide pair, still +2.47 kcal mol⁻¹ (E) above the complex at the constrained 1.20 Å geometry. Through the whole scan C17–P stays at 1.83–1.84 Å and C18···C28 is 3.1–3.4 Å, i.e. the protonation branch does not form the ring.

Comparable activation requirements for the two fates of the zwitterion:

| measure | ring closure (ZW → TS_cyc) | C18 protonation (via ZW···HOAr) | difference (protonation − closure) |
|---|---|---|---|
| ΔE‡, intrinsic (from the species that reacts) | 1.41 (from ZW) | 8.49 (from ZW···HOAr) | **+7.1** |
| ΔE of the saddle region vs ZW + ArOH | +1.41 | −2.51 | −3.9 |
| ΔG‡ vs ZW + ArOH, 1 atm | 2.14 | ≈ 16.4 (= 7.94 + 8.49) | **≈ +14.3** |
| ΔG‡ vs ZW + ArOH, 1 mol L⁻¹ | 2.14 | ≈ 13.8 (= 5.32 + 8.49) | **≈ +11.7** |

The protonation ΔG‡ column combines a frequency-based binding ΔG with an electronic barrier, so it is an estimate (no ZPE/thermal correction for the moving proton — a ZPE loss for the O–H stretch would typically *lower* the barrier by 1–3 kcal mol⁻¹, which does not change the ordering). The like-for-like electronic comparison is the first row, and the free-energy comparison the third/fourth rows.

**What the comparison establishes.** Both fates start from the same zwitterion. Ring closure is intramolecular, needs only 2.1 kcal mol⁻¹ (G; 1.4 in E), and is exergonic to INT_tet. C18 protonation first needs the phenol to bind (+7.9 kcal mol⁻¹ in G at 1 atm, +5.3 at 1 mol L⁻¹) and then crosses an ≈8.5 kcal mol⁻¹ electronic barrier, giving an effective ≈14–16 kcal mol⁻¹. Ring closure is therefore favoured by roughly 12–14 kcal mol⁻¹ in G (≈7 kcal mol⁻¹ even on the intrinsic electronic barriers alone). At 383 K a 12 kcal mol⁻¹ difference is a rate ratio of order 10⁷, so the zwitterion closes long before it can be protonated. Ring formation is directly from the zwitterion, and the phenol's role is limited to the later steps (EtO⁻ capture and phenoxide delivery), where it is required. This is a selectivity statement within the branch. It does not change which step sets the overall rate (§6), and the protonation estimate is not a fully validated saddle (§8, item 1).

**A second, weaker comparison (regiochemistry).** PEt3 could in principle add to C18 rather than C17. GFN2-xTB relaxed scans of the P–C distance give a barrier of ≈10.7 kcal mol⁻¹ for addition at C17 versus ≈29 kcal mol⁻¹ for addition at C18, i.e. an ≈18 kcal mol⁻¹ preference. Only the C17 channel was carried to DFT (TS_add, §3.2); the C18 channel is a screening-level result and is not part of the validated profile. Its role here is to show that the ring skeleton can only be built after C17 addition — C18 is the carbon that must remain nucleophilic, which is exactly why the protonation branch above matters.

**What a single established branch supports.** The validated 5-exo-trig branch supports the *structure* of the product (ring size, substitution pattern, the origin of each atom) and identifies which bond-making step is cheap. The branch *comparison* is what supports a statement about **selectivity**: among the low-barrier fates of the zwitterion, ring closure is the one that leads to product, and proton transfer is a competing but non-productive (and reversible) sink. Neither result alone establishes the reaction rate; the rate statement comes from the full profile in §3.

---

## 6. Which transformation sets the kinetic difficulty?

Measured on a common G scale (1 atm, 383.15 K), the barriers along the validated route are 10.10 (P addition), 2.14 (ring closure), 9.97 (C–O cleavage within the H-bonded complex) and 12.61 (P elimination); phenoxide addition is 4.25.

* The **highest absolute point** of the profile is TS_add, +10.10 above RC1·ArOH and +21.78 above the separated reactants at 1 atm (+19.15 at 1 mol L⁻¹).
* The **largest local barrier** measured from an intermediate is PEt3 elimination from the resting aryloxy enolate, 12.61 kcal mol⁻¹.
* Both of these are **C17–P bond changes**. Ring formation, which is what makes the new skeleton, costs only 2.1 kcal mol⁻¹.

Hence the main kinetic difficulty is the **making and breaking of the C17–P bond**, i.e. the two steps in which the phosphine enters and leaves. The C–O cleavage that ejects ethanol is in the same range (9.97–12.50 depending on whether the H-bonded complex or the separated alkoxide + phenol is taken as the starting state), so a defensible statement is that the difficult region is the pair of heterolytic bond reorganisations at C17/C28, not the C–C bond formation. This is also consistent with the qualitative chemistry: the C–C bond is formed by an intramolecular attack of a nucleophile held at close range, whereas the P–C bond must be broken with a phenoxide as the only nucleophile available to replace it.

If a single rate-determining step must be named for a catalytic-cycle model, it is PEt3 elimination (12.61 from the resting state), with PEt3 addition (10.10 from the association complex, 19–22 from separated reactants at the two standard states) setting the overall barrier from the ground state.

---

## 7. Thermodynamic direction of the net transformation

**Inventories (G at 383.15 K, 1 atm, in Eh):**

| inventory | components | ΣG / Eh |
|---|---|---|
| initial | S (−1473.05750055) + PEt3 (−578.77898861) + ArOH (−406.60367261) | **−2458.44016177** |
| final | P (−1724.73418066) + PEt3 (−578.77898861) + EtOH (−154.96343718) | **−2458.47660645** |

**Net ΔG = −0.03644468 Eh = −22.87 kcal mol⁻¹**; ΔH = −25.81; ΔE = −26.14. The reaction is strongly exergonic and exothermic: the direction is **towards product** (and it is thermodynamically driven, not just kinetically accessible).

**Association free energy and reference conversion.** For S + PEt3 → S·PEt3 (RC1):
ΔE = −6.04, ΔH = −4.70, **ΔG°(1 atm) = +11.68 kcal mol⁻¹**. Since Δn = −1, the 1 mol L⁻¹ value is ΔG(1 M) = 11.68 − 2.6254 = **+9.05 kcal mol⁻¹**.

The alternative references then give, consistently:

* relative to separated reactants (three particles, Δn = 0): ΔG = **−22.87** at 1 atm = **−22.87** at 1 mol L⁻¹ — the two conventions coincide because both sides have three particles;
* relative to the prescribed association reference RC1·ArOH (two particles, Δn = +1 for the forward reaction): ΔG = **−34.55** at 1 atm, **−31.92** at 1 mol L⁻¹. Check: −34.55 + 11.68 = −22.87 and −31.92 + 9.05 = −22.87, so the two references are related by exactly the computed association free energy in the corresponding convention.

The 12 kcal mol⁻¹ difference between the two references is thus entirely the computed cost of assembling the noncovalent pre-reaction complex, not a difference in the reaction thermodynamics.

---

## 8. Limitations and unresolved issues

1. **The protonation branch has no validated saddle.** The constrained-relaxation profile (§5) is an electronic-energy (E) profile along one coordinate; the constrained points have no frequencies, so the barrier ΔG is estimated by adding the frequency-based binding ΔG of the complex to the electronic scan maximum. The maximum is grid-limited and comes from a single-coordinate constrained path rather than from a first-order saddle. Two `OptTS` attempts (one giving six negative eigenvalues) and a DFT relaxed scan failed to converge.
2. **`TS_EtOloss` is not a clean first-order saddle.** Besides the −100.44 cm⁻¹ reaction mode it retains soft imaginary modes at −10.85 and −5.68 cm⁻¹ (ethyl/phenol torsions). Their amplitude is small and the connectivity is confirmed by the IRC, but the free energy of this TS carries additional uncertainty (ca. 0.5 kcal mol⁻¹ from the low-frequency partition function).
3. **Two IRCs were truncated** at the 40-step cap (PEt3 addition forward, elimination reverse). Connectivity was confirmed by independent endpoint optimisations rather than by a fully converged IRC.
4. **Regiochemistry and the barrierless-closure observation rest on xTB**, not on DFT. The C17 vs C18 addition comparison (≈10.7 vs ≈29 kcal mol⁻¹) is GFN2-xTB/ALPB(chloroform) with a different solvent model from the DFT profile and is not directly comparable numerically.
5. **Standard-state/entropy treatment of the ion-pair states.** The 1 atm ideal-gas standard state assigns full translational entropy to each species; the zwitterionic and ion-pair states (ZW, ipOAr, INT_OAr) would be more stabilised in a polar medium than CPCM suggests, and the separated ion pair is treated as two free particles. This affects the absolute G of those states (probably by several kcal mol⁻¹), less so the barrier differences that are quoted between states of the same particle count.
6. **No explicit solvent or explicit proton shuttle beyond one phenol.** Proton transfers were modelled either as phenol-mediated (step 4) or constrained (branch in §5). A solvent- or phenol-chain-mediated proton transfer could lower the protonation barrier.
7. **Single conformer per species** (the DFT minimum of an xTB/CREST search), no Boltzmann averaging over conformers; for the flexible cinnamyl and ethyl groups this may shift G by a few tenths of a kcal mol⁻¹.
8. **The 20 mol% loading and 383 K** were not converted into predicted rates or yields; only relative barrier heights are reported.

---

## 9. File map

| purpose | path |
|---|---|
| SMILES/atom maps, structure building | `code/build_initial.py`, `outputs/geom0/build_info.json` |
| ORCA input decks | `code/orca/*.inp` |
| optimised minima | `outputs/dft_geoms/{RC1,ZW_open,INT_tet,tetPhOH,ipOAr,INT_OAr,PEt3_HOAr,zwPhOH}_*opt.xyz` |
| transition states | `outputs/dft_ts/{TS_add,TS_cyc,TS_EtOloss,TS_OAradd,TS_elim}_dft.xyz` |
| IRC trajectories | `outputs/irc/` |
| DFT relaxed scans | `outputs/dft_scans/` |
| energy table + arithmetic | `code/energy_table.py` → `outputs/analysis/energies_v2.json` |
| connectivity tables | `code/bonds.py` → `outputs/analysis/bonds_key_states.json` |
| distance tables | `code/distances.py` → `outputs/analysis/dist_states_v2.json`, `dist_ts_irc_v2.json`, `dist_irc_add_elim.json` |
| protonation profile | `code/orca/cons_prot_*.inp`, `outputs/dft_geoms/cons_prot_*.xyz`, `code/prot_profile.py` → `outputs/analysis/prot_profile.json`, `outputs/analysis/dist_cons_prot.json` |
| structured results | `report/results.json` |

### Summary of computed values used above

All in kcal mol⁻¹, 383.15 K, r2SCAN-3c/CPCM(fluorobenzene). G values at 1 atm unless stated.

* association (S + PEt3): ΔG +11.68 (1 atm) / +9.05 (1 M); ΔH −4.70; ΔE −6.04
* PEt3 addition: ΔG‡ 10.10 (from RC1), 21.78 (from separated, 1 atm), 19.15 (1 M); ΔE‡ 7.75
* ring closure: ΔG‡ 2.14 (from ZW), 2.70 (from RC1); ΔE‡ 1.41
* phenol binding to INT_tet: ΔG +2.53 (1 atm) / −0.09 (1 M); ΔE −16.26
* C–O cleavage: ΔG‡ 9.97 (from the H-bonded complex) / 12.50 (from separated alkoxide + phenol, 1 atm) / 9.88 (1 M); ΔE‡ 9.47 from the complex
* phenoxide addition: ΔG‡ 4.25
* PEt3 elimination: ΔG‡ 12.61
* net reaction: ΔG −22.87 (1 atm and 1 M), ΔH −25.81, ΔE −26.14
* net reaction relative to the association reference: ΔG −34.55 (1 atm) / −31.92 (1 M)
* ZW + ArOH → ZW···HOAr: ΔG +7.94 (1 atm) / +5.32 (1 M); ΔE −11.01
* C18 protonation within ZW···HOAr: ΔE‡ ≈ 8.49 (constrained scan max, C18···H 1.38 Å); effective ΔG‡ from ZW + ArOH ≈ 16.4 (1 atm) / 13.8 (1 M) vs 2.14 for ring closure
* PEt3···HOAr: ΔG +9.33 (1 atm) / +6.70 (1 M); ΔE −6.96; P···H 2.32 Å (a neutral H-bond, no phosphonium phenoxide)
