# 5-Methoxyflavone: reconciling dark aprotic solutions, emissive protic media, and the acidity-dependent film bands

## 1. What was asked and what was done

The observations to be reconciled are: (i) negligible fluorescence in 1,4-dioxane, THF, acetonitrile and DMSO, but appreciable emission in ethanol and ethylene glycol; (ii) emission rising with added water in THF, maximal near 90 % water and falling at 98 %; (iii) in the aqueous acidity series almost no change of absorption shape, emission roughly constant from pH 4.5 to 11 and falling below pH 3.3; (iv) films cast from pH 6.2 solution emitting near 420 nm, films from more acidic precursors showing a new band near 500 nm with reduced 420 nm, and the corresponding polymer solutions emitting near 460 nm.

No emitting species was assumed. Twelve candidate species were built and screened (the 5-hydroxyflavone tautomers appear only as structural references):

| label | species | composition / charge |
|---|---|---|
| `N` | neutral 5-methoxyflavone | C16H12O3, 0 |
| `N_W1` | monohydrate, water donates to C4=O | +H2O, 0 |
| `N_W2` | water chain, one direct donor at C4=O | +2 H2O, 0 |
| `N_EtOH` | ethanol donates to C4=O | +C2H5OH, 0 |
| `N_diol` | pentane-2,4-diol chelating C4=O (PVA surrogate) | +C5H12O2, 0 |
| `N_diol_cage2` | two diols bridging C4=O and the ring O | +2 C5H12O2, 0 |
| `C_O4H` | C4-carbonyl-O protonated (flavylium-type) cation | C16H13O3+, +1 |
| `C_O1H` | pyran ring-O protonated (pyrylium-type) cation | C16H13O3+, +1 |
| `C_OMeH` | 5-methoxy-O protonated cation | C16H13O3+, +1 |
| `T_O5H` | O5–H tautomer of `C_O4H` (proton moved to the methoxy O) | C16H13O3+, +1 |
| `IP` | contact / solvent-separated ion pair, `C_O4H` + ethanolate | 0 |
| `N_dimer` | rigid cofacial antiparallel dimer, 3.4 Å, three lateral offsets | 0 |
| `T_keto`, `E_enol` | 5-hydroxyflavone keto and enol tautomers (reference only) | C15H10O3, 0 |

The reference tautomers are not accessible to the methoxy compound; they are computed only to establish what a ~500 nm band would require structurally.

## 2. Method

All electronic structure is ORCA 6.1.1, CAM-B3LYP/def2-SVP with D3BJ and RIJCOSX, SMD continuum solvation with the solvent named per job, TDA-TD-DFT (NRoots 6 for absorption and for excited-state gradients, 4 for emission single points), analytic excited-state gradients with `IRoot`/`FOLLOWIROOT`, `%geom MaxIter 100`. Every deck states charge and multiplicity explicitly. Geometries: RDKit ETKDGv3 + MMFF94s for cluster construction (host atoms fixed), DFT re-optimisation of S0 and S1, rigid placement for the dimer, ion pairs and proton transfers.

Transition dipoles are projected onto the local carbonyl frame: **a** = unit(C→O), **n** = normal of the plane through C and its two carbon neighbours, **b** = **n**×**a**. |cos a| is the in-plane C=O-axis component, |cos b| in-plane perpendicular to C=O, |cos n| out-of-plane. This lets a state be labelled in-plane π→π* (large a/b, small n) or out-of-plane n→π* (large n) without assuming the labels in advance.

Nothing is shifted, scaled or refitted. All wavelengths and oscillator strengths are read verbatim from the ORCA tables; all structural descriptors are geometric quantities of the coordinates ORCA used. Vertical absorption is at the S0 minimum, vertical emission at the S1 minimum; oscillator strength is used only as a brightness proxy, never as a yield.

### 2.1 A methodological finding that limits the numbers

Emission single points and excited-state optimisations do not use the same continuum limit. ORCA prints `LR-CPCM (equilibrium)` for every TD step inside a geometry optimisation and `LR-CPCM (non-equilibrium)` for a fresh vertical single point. At identical geometry, identical NRoots, identical everything else, this changes the first excitation energy by

| system | λ (opt, equilibrium) | λ (single point, non-eq.) | ΔE | Δλ |
|---|---|---|---|---|
| `C_O4H` water, S1 min | 390.8 nm, f = 0.537 | 376.6 nm, f = 0.340 | 0.120 eV | 14.2 nm |
| `N_EtOH` ethanol, S1 min | 332.4 nm, f = 0.936 | 319.2 nm, f = 0.637 | 0.154 eV | 13.2 nm |
| `N` ethanol, S1 min | 344.9 nm | 344.3 nm | 0.007 eV | 0.6 nm |
| `N` dioxane, S1 min | 377.0 nm | 376.9 nm | 0.001 eV | 0.1 nm |

Two artefact hypotheses were excluded first. (i) Davidson space: repeating the two bright single points with MaxDim 20 instead of 8 reproduces 376.6 and 319.2 nm to three decimals, so the expansion space is not the cause. (ii) Keyword block: repeating the same single points *with* `IRoot 1 / FOLLOWIROOT` and without `Opt` reproduces 376.6 nm (S1 minimum) and 333.6 nm (S0 minimum) exactly, so the IRoot block is not the cause. The difference is the solvation limit alone.

Consequence: **relaxed dark states are insensitive (≤ 0.6 nm), relaxed bright states carry a ±0.15 eV / ±14 nm methodological uncertainty.** Emission energies of bright species are quoted below both ways where the distinction matters. The cause is physically sensible: the equilibrium limit lets the slow solvent polarisation follow the excited-state density, which matters only for states with appreciable charge redistribution — exactly the bright, polar states, not the near-zero-oscillator-strength dark ones.

A second limitation is that a net-charged species in a continuum without a counterion has no meaningful total energy relative to neutral species. Cation total energies are therefore never compared with neutral ones; comparisons are made only within a species family (e.g. different protonation sites at the same charge and composition, where the comparison is valid).

## 3. Results

### 3.1 The neutral chromophore in aprotic media: a symmetry-frustrated dark S1

Vertical absorption at the S0 minimum:

| solvent (SMD) | S1 λ / f | S1 (&#124;cos a&#124;, &#124;cos b&#124;, &#124;cos n&#124;) | S2 λ / f | S2−S1 gap |
|---|---|---|---|---|
| 1,4-dioxane | 315.8 nm / 5.7×10⁻⁵ | 0.59, 0.79, 0.15 | 270.6 nm / 0.538 | 0.655 eV |
| ethanol | 298.7 nm / 1.3×10⁻⁴ | 0.61, 0.79, 0.03 | 277.7 nm / 0.530 | 0.313 eV |
| water | 294.7 nm / 2.4×10⁻⁴ | 0.60, 0.80, 0.01 | 279.2 nm / 0.527 | 0.234 eV |

The lowest singlet is **in-plane**, essentially not out-of-plane, with an oscillator strength three to four orders of magnitude below the second state. In the dioxane calculation S1 is 75 % (63a→66a) and S2 is 79 % (65a→66a): the same virtual orbital reached from different occupied orbitals. The low intensity is therefore a cancellation within the in-plane π system, not a different (n→π*) orbital type. I call this a symmetry-frustrated dark state: it is dipole-allowed by orbital type but nearly forbidden by the orientation of the transition moment relative to the molecular frame.

This already accounts for the aprotic/protic contrast at the level of the *absorption* step: excitation prepares the chromophore in a bright state, and the question is whether the subsequent relaxation reaches a bright or dark minimum.

### 3.2 Protic media: H-bond donation collapses the S1–S2 gap

Adding H-bond donors at the C4 carbonyl changes the gap monotonically and, beyond one donor, inverts the ordering:

| species | donor···O=C contact | S1 λ / f | S2 λ / f | gap (eV) |
|---|---|---|---|---|
| `N` dioxane | — | 315.8 / 5.7×10⁻⁵ | 270.6 / 0.538 | 0.655 |
| `N_diol_cage2` | O9–H61 1.87 Å (+ second diol) | 293.9 / 0.0066 | 265.8 / 0.387 | 0.447 |
| `N` ethanol | continuum only | 298.7 / 1.3×10⁻⁴ | 277.7 / 0.530 | 0.313 |
| `N_diol` | O9–H42 1.78, O9–H46 1.80 | 291.8 / 0.0051 | 285.5 / 0.551 | 0.093 |
| `N_W2` | O9–H32 1.71 | 285.1 / **0.523** | 282.6 / 0.025 | 0.039 |
| `N_W1` | O9–H32 1.77 | 285.8 / 2.6×10⁻⁴ | 283.7 / 0.534 | 0.031 |
| `N_EtOH` | O9–H39 1.74 | 285.6 / **0.232** | 284.6 / 0.290 | 0.014 |

The gap falls from 0.655 eV (aprotic) to 0.014–0.04 eV with a single donor. At that point the two states are nearly degenerate and share intensity; the labels "dark S1" and "bright S2" stop being meaningful, and the two-water and ethanol clusters give a *bright* lowest state at the vertical geometry. This is the microscopic mechanism for "protic media unlock emission": the donor does not create a new chromophore, it removes the gap that kept the bright state spectroscopically separated from the dark one.

The trend is not monotonic in the number of donors — the monohydrate retains a dark S1 (f = 2.6×10⁻⁴) while the ethanol complex and the two-water chain are bright. What matters is whether the donor is positioned to stabilise the in-plane π* state without simultaneously lowering the out-of-plane state (Section 3.3).

### 3.3 Structural relaxation: the dark minimum, and where a bright one appears

S1 (IRoot 1) relaxation of the neutral chromophore and its clusters converges to a strongly Stokes-shifted minimum in which the C4=O bond lengthens from 1.22–1.24 Å to 1.30–1.31 Å:

| system | S1 min λ (emission) | f | &#124;cos n&#124; | d(C4–O4) | converged |
|---|---|---|---|---|---|
| `N` dioxane | 376.9 nm | 1.6×10⁻⁶ | **1.00** | 1.300 Å | yes, 12 cycles |
| `N` ethanol | 344.3 nm | 2.6×10⁻⁵ | 0.01 | 1.302 Å | yes, 13 cycles |
| `N_W1` ethanol | 353.2 nm | 3.5×10⁻⁵ | 0.12 | 1.305 Å | yes, 49 cycles |
| `N_W2` ethanol | 340.4 nm | 0.013 | 0.07 | 1.305 Å | yes, 51 cycles |

In dioxane the relaxed state is essentially pure out-of-plane (|cos n| = 1.00); the carbonyl carbon nevertheless stays planar (pyramidalisation 0.1–4.1°), so this is an n→π* state of a planar carbonyl, not a pyramidalised one. **Hydration does not brighten the relaxed dark state**: one water leaves it dark, two waters leave f = 0.013. The dark minimum is a robust feature of the neutral chromophore, not an artefact of the bare molecule.

Two exceptions were found, and they matter for the film:

* **Ethanol complex.** The IRoot 1 relaxation converges in 13 cycles to a *bright* minimum: 332.4 nm, f = 0.936 in the optimisation's equilibrium limit, 319.2 nm, f = 0.637 at the single point. The trajectory is smooth (no root switching) and the final geometry step is 0.0085 Å, so this is a genuine minimum of a bright state, not a root-flip artefact. But it is a minimum reached only because the two states are degenerate at the vertical geometry (gap 0.014 eV), so the state being followed is a mixture; its brightness is shared with the partner state.
* **Diol complex (PVA surrogate).** The IRoot 2 relaxation plateaus at 328.6 nm with f = 0.395 (single point at the final geometry: 328.2 nm, f = 0.378). It was cancelled at 62 cycles: the energy-change and RMS-gradient criteria were satisfied (4.1×10⁻⁵ against 1.0×10⁻⁴) but the maximum-gradient and step criteria were not, and the reported spectrum had been stable within 1.7 nm over the last eight cycles. I treat it as a **plateau, not a proven minimum**. The IRoot 1 (dark-branch) relaxation of the same complex did not converge either: 89 cycles, four changes of which state is brightest, and a minimum S1–S2 gap of 0.012 eV. Both diol branches are recorded as non-converged (Section 6).

The bare molecule's bright branch (IRoot 2, ethanol) never converged: 100 cycles, 18 changes of the brightest state, minimum S1–S2 gap 0.0032 eV. This is a negative result about the *bare* molecule, which the task explicitly does not require to have a stable bright minimum: the bright and dark surfaces of the uncomplexed chromophore are degenerate, and the optimisation wanders between them. The supported statement is therefore about the hydrated/alcohol complexes, not about the bare molecule.

### 3.4 The acidic species: only C4-carbonyl protonation is bright

| species | S1 λ / f (absorption) | S2 λ / f | S1 min λ / f (emission) |
|---|---|---|---|
| `C_O4H` water | 333.6 nm / **0.430** | 292.0 nm / 0.540 | 376.6 nm / 0.340 (non-eq), 390.8 nm / 0.537 (eq) |
| `C_O4H` dioxane | — | — | 388.1 nm / 0.333 |
| `C_O1H` water (ring O) | 316.9 nm / 2.1×10⁻⁴ | 293.3 nm / 0.521 | not relaxed |
| `C_OMeH` ethanol (methoxy O) | 270.6 nm / 0.078 | 260.0 nm / 0.667 | not relaxed |
| `T_O5H` ethanol (O5–H tautomer) | 322.8 nm / 7×10⁻⁵ | 280.9 nm / 0.941 | not relaxed |

Protonation at the carbonyl oxygen gives the only bright acidic chromophore: a 20–40 nm red-shifted absorption (333.6 nm in water against 294.7 nm for the neutral in the same continuum) with f = 0.43, and a relaxed S1 minimum that is also bright (376.6–390.8 nm, f = 0.33–0.54) with the C4–O bond lengthened to 1.344 Å. Protonation at the ring oxygen or at the methoxy oxygen, and moving the proton from O4 to O5, all leave S1 dark (f ≤ 0.08) — so the bright acidic species requires the proton to *stay* on the carbonyl oxygen.

The cation emission shifts with continuum polarity: 388.1 nm in dioxane against 376.6 nm in water, an 11.5 nm blue-shift in the more polar medium. Both are single points at the same water-optimised S1 geometry (`geom_C_O4H_s1`), so only the continuum differs; the comparison is of solvatochromism, not of two separately relaxed minima.

### 3.5 Ion pairs, dimers and the red-shifted dark states

| model | S1 | S2 | first bright state |
|---|---|---|---|
| contact ion pair, O4–H···OEt 1.80 Å (O···O 2.77 Å) | 458.8 nm / 2.4×10⁻⁴ | 431.5 nm / 0.0010 | S3 328.3 nm / 0.471 |
| solvent-separated ion pair, 3.40 Å (O···O 4.37 Å) | 523.5 nm / 4×10⁻⁷ | 488.1 nm / 4.6×10⁻⁶ | S3 333.8 nm / 0.445 |
| cofacial dimer, offset 2.0 Å (min. contact 2.59 Å) | 314.5 nm / 9×10⁻⁵ | 314.5 nm / 3×10⁻⁵ | 275–277 nm, f ≤ 0.50 |
| cofacial dimer, offset 2.8 Å (2.58 Å) | 315.7 nm / 6×10⁻⁵ | 313.3 nm / 8×10⁻⁵ | 277.0 nm / 0.231 |
| cofacial dimer, offset 3.6 Å (2.64 Å) | 317.5 nm / 5×10⁻⁵ | 314.2 nm / 4×10⁻⁵ | 279.8 nm / 0.520 |

Two results matter. First, placing a base next to the protonated chromophore creates **low-lying, essentially dark charge-transfer states at 430–520 nm**. This is a concrete quenching channel: the protonated chromophore, when it has a deprotonation partner in contact, acquires a lower dark state. Second, **simple cofacial aggregation does not produce a bright red-shifted band**: at all three physically reasonable offsets the two lowest states are degenerate at 313–318 nm with f < 10⁻⁴, and the bright exciton component stays in the 270–280 nm region. Excimer-type aggregation is therefore not supported as the origin of the film's red band.

### 3.6 What a ~500 nm band requires: the 5-hydroxyflavone reference

| model | absorption S1 | emission from S1 minimum |
|---|---|---|
| `T_keto` (5-hydroxyflavone keto, ESIPT product) | 409.9 nm / 0.291 | **511.5 nm / 0.151** (relaxed S1: 528.8 nm / 0.210) |
| `E_enol` (5-hydroxyflavone enol) | 278.1 nm / 0.217 | **461.7 nm / 0.173** (relaxed S1: 475.9 nm / 0.246) |

These are the only species in the entire set that emit with significant oscillator strength in the 460–530 nm window. Both require an O5–H. **5-Methoxyflavone has no O5–H**, so excited-state intramolecular proton transfer — the classical origin of the ~500 nm flavone emission — is structurally unavailable to the intact methoxy compound. This is the sharpest structural constraint the calculations provide.

### 3.7 Structural descriptors used in the argument

Selected quantities from the same logs: C4–O4 bond length 1.218 Å (dioxane S0) to 1.238 Å (H-bonded S0) to 1.300–1.305 Å (relaxed S1) to 1.344 Å (relaxed cation S1); phenyl/chromenone twist 1.3–9.4° with no correlation to brightness; carbonyl pyramidalisation ≤ 4.1° everywhere (the carbonyl stays planar even in the out-of-plane state); closest intermolecular contacts 1.70–1.87 Å for the designed H-bonds and 2.58–2.64 Å for the dimer stacks.

## 4. A consistent account of the neutral and acidic cases

The account that survives the tests has three layers.

**(a) Aprotic darkness is electronic, not dynamic.** The lowest excited singlet is an in-plane state whose transition moment nearly cancels; the bright π→π* lies 0.23–0.66 eV higher. Excitation therefore populates S2, which internally converts to S1, and S1 relaxes by lengthening C=O to 1.30 Å into a state that is dark in every aprotic environment modelled (dioxane 376.9 nm, f = 1.6×10⁻⁶, pure out-of-plane; ethanol 344.3 nm, f = 2.6×10⁻⁵). No bright minimum was found for the uncomplexed chromophore.

**(b) Protic emission follows from gap collapse, not from a new species.** An H-bond donor at the carbonyl lowers S1 relative to S2 and, at one donor, makes them degenerate; the relaxed S1 then borrows intensity (ethanol complex: f = 0.64–0.94; diol complex plateau: f = 0.38–0.40). This explains why ethanol and ethylene glycol are emissive while dioxane, THF, MeCN and DMSO are not, and why the effect appears with the *first* donor. The non-monotonic THF/water behaviour has a natural counterpart in the models: single H-bonding gives near-degenerate, intensity-sharing states (bright), whereas the monohydrate and the two-water chain relax back into the dark well (f = 3.5×10⁻⁵ and 0.013). A maximum near 90 % water followed by a fall at 98 % is consistent with the chromophore passing from a singly-solvated, gap-collapsed regime into a multiply-hydrated regime where the dark minimum is re-established; at 98 % water, reduced solubility and chromophore aggregation are an additional, unmodelled loss channel.

**(c) Acidity acts twice, in opposite directions in solution and in film — and the calculations say why.** In solution the absorption shape barely changes with pH. If the chromophore were substantially protonated in the ground state, the absorption would move: the C4-protonated cation absorbs at 333.6 nm against 294.7 nm for the neutral in the same continuum (+39 nm), and the alternative protonation sites at 316.9 and 270.6 nm. The invariance of the absorption therefore argues that **ground-state protonation is not the cause of the emission loss below pH 3.3**. The ion-pair models supply a better candidate: a protonated chromophore with a base in contact develops low-lying dark states at 431.5–458.8 nm (contact pair) or 488.1–523.5 nm (separated pair). In solution, where Cl⁻ and water are mobile deprotonation partners, that channel is available and quenches. In a dry film the proton is held by the polymer matrix, the counter-base is not mobile, and the bright cation state survives: the same protonation that quenches in solution can emit in the film. That is the one mechanism in this study that links the solution and film acidity data with a single species.

For the 500 nm film band the honest conclusion is narrower. No species derived from the *intact* methoxy compound gives a bright band there — the cations are bright but at 377–391 nm; the ion pairs are red but dark; the dimers are neither red nor bright. Only the 5-hydroxyflavone tautomers, which require an O5–H, emit brightly in the 460–530 nm window. The 500 nm band therefore most plausibly signals an acid-generated species in which the 5-methoxy group has been converted into an O5–H (the keto tautomer of 5-hydroxyflavone is calculated at 511.5 nm), or a species outside the set examined here. This conclusion is **conditional**: it rests on the negative result that nothing else in the set reaches 500 nm with appreciable oscillator strength, and on the assumption that the 500 nm band is fluorescence rather than, for example, scattering or a second emissive impurity.

## 5. What a finite molecular model can and cannot say about solution versus film

The models used here are finite clusters in a continuum: the chromophore plus its first solvation shell, with the polymer represented by one or two pentane-2,4-diol molecules that carry the same –CH(OH)– donor motif as PVA. This is the right level for the question actually asked, and the wrong level for others.

What it *can* do: it isolates the local motif that switches the chromophore between dark and bright. The calculations show that the number, strength and geometry of H-bonds at the carbonyl, the protonation site, and the presence of a contact base each change the calculated spectrum by tens of nanometres and change the oscillator strength by orders of magnitude. Because those motifs are the same in solution and in a PVA film, the model can rank mechanisms and make testable predictions: which protonation site is bright, which is dark, what the ion-pair channel does, and whether aggregation can produce a red band (it cannot, at these geometries). It also provides a quantitative statement of what the film adds — a rigid, multi-donor, low-mobility environment — and shows that rigidity alone changes which state relaxes (the diol complex has a bright plateau where the bare molecule in the same continuum has a dark minimum).

What it *cannot* do: represent the polymer's connectivity, free volume, chain dynamics, or the local proton-activity gradients that make a dried film from a pH 2.3 precursor far more acidic than the precursor solution. It cannot give absolute band positions reliably — the calculated neutral-species emission (319–377 nm) lies 40–140 nm to the blue of the observed 420 and 460 nm bands, a discrepancy larger than any single correction we can justify, so the numbers are used for *ordering and mechanism*, not for assignment by wavelength. It cannot report fluorescence yields, decay rates, proton-transfer trajectories, conical intersections, or polymer morphology, all of which are outside the request.

## 6. Failures, negative results and what remains unresolved

* **Bare-molecule bright branch does not converge** (100 cycles, 18 bright-state switches, minimum S1–S2 gap 0.0032 eV). Recorded as a negative result; the task does not require a stable bare-molecule bright minimum.
* **Diol-complex dark branch does not converge** (89 cycles, 4 bright-state switches, minimum gap 0.012 eV; cancelled). **Diol-complex bright branch plateaus but does not meet the step criteria** (62 cycles; cancelled). Both are quoted as plateaux.
* **Early deck failures.** Four excited-state decks were rejected by ORCA with `Unknown identifier in GEOM block ... OPTIMIZATION` (invalid `%geom` content); they were rebuilt and rerun. One zwitterion build was submitted with charge 0 for a 133-electron species and failed with `multiplicity (1) is odd and number of electrons (133) is odd`; the species is in fact the C16H13O3+ cation, and was rebuilt with charge +1.
* **Ion-pair misplacement, caught and corrected.** A first ion-pair model placed the ethanolate inward along O4→H (minimum intermolecular distance 0.43 Å) and produced a spurious 2823 nm state. The rebuilt model places the alkoxide on the outward O–H extension (O···O 2.77 Å, minimum contact 1.80 Å) and gives the 458.8 / 431.5 nm result quoted above.
* **Equilibrium vs non-equilibrium CPCM.** Bright-state emission energies carry a ±0.15 eV / ±14 nm uncertainty from the solvation limit alone (Section 2.1). No attempt was made to correct this; it is reported.
* **Charged-species energies are not comparable with neutral ones** in a continuum without a counterion, so no relative thermochemistry between the cation and the neutral chromophore is claimed.
* **The 420 and 460 nm bands are not assigned.** The calculated neutral-species emission is too far to the blue. The models support the *mechanism* (which local motif makes a bright relaxed state) but not the absolute position, and a species not in the set may be the actual emitter.
* **The 460 nm polymer-solution band versus the 420 nm film band.** The two differ by 40 nm with the same precursor, so matrix rigidity or local polarity — not only protonation — must matter. Our models show that rigidity changes which state relaxes, but they do not reproduce the direction of this particular shift, and no claim is made about it.
* **The 500 nm assignment is conditional** on an acid-mediated conversion that installs an O5–H (e.g. cleavage of the methyl ether to give 5-hydroxyflavone). No experiment in this dataset tests that directly; the falsifiable prediction is that the 500 nm-emitting film should also show the 5-hydroxyflavone absorption signature near 410 nm (calculated `T_keto` S1 409.9 nm) and should be insensitive to whether the parent was the methoxy compound, if the conversion is real.

## 7. Resource use and reproducibility

The run used 119 managed jobs: 101 completed, 16 failed (invalid decks, the charge error, and script-declaration mismatches described above), 2 cancelled by me after they had stopped making progress. Of these, 71 were ORCA jobs with recorded start/finish times summing to about 60 hours of single-job wall time, executed at 8 cores each within the 48-core budget (typically two or three concurrently); the remaining jobs were short analysis programs (about 2 s each). All ORCA inputs, outputs and logs remain at `outputs/execution_jobs/<job_id>/`.

Consolidated machine-readable results: `round5_summary.json` (35 systems, absorption/emission/relaxation), `round6_summary.json` (dimer offsets, ion-pair distance), `round7_summary.json` (cancelled branches, reproducibility probes), `repro_diagnostic.json` (solvation-limit audit). Species provenance: `build_summary.json` (cluster construction), `round3_build.json` (decks built from DFT minima), `dimer_build.json`, `ionpair_build.json`, `pyrylium_build.json`, `tautomer_build.json`, `nr6_probe_build.json`, `maxdim_probe_build.json`, `iroot_probe_build.json`.