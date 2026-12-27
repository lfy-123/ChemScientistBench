# Molecular account of 5-methoxyflavone emission

## Scope and interpretation

The calculations address local chemical species, singlet-state ordering and excited-state structural relaxation. They do **not** calculate fluorescence quantum yields, nonradiative rates, film morphology, solid-state pH, or absolute band intensities. Film pH values below refer only to the precursor solutions. Calculated values below are electronic excitation energies at optimized geometries, not vibrationally broadened emission maxima.

## Molecular models and methods

The exact neutral chromophore was generated with RDKit and preoptimized with GFN2-xTB. Carbonyl-O-protonated and pyran/ring-O-protonated singlets were treated as distinct +1 species. Ground states were refined with ORCA 6.1.1 using wB97X-D4/def2-SVP, D4 and tight optimization, with SMD water or without continuum solvent as labelled. One- and two-water clusters preserve neutral total charge and probe local carbonyl and ring-O solvation rather than bulk water.

Vertical TDA/wB97X-D4/def2-SVP singlet spectra used six roots (ETol=RTol=1e-6 hartree). Native TDA/wB97X/def2-SVP optimizations followed the lowest singlet root for five representative systems. wB97X was required because the installed ORCA build stopped at the XC third derivative for wB97X-D4 excited-state gradients. Single-point wB97X-D4 checks were therefore performed at every relaxed geometry. A separate initially bright S2 optimization was attempted, but did not converge in 100 geometry cycles; it is not used as a minimum.

## Main result: hydration can reverse the relaxed bright/dark ordering

At their optimized ground-state geometries, neutral flavone has a very weak lowest singlet and a stronger higher singlet. This holds both without solvent and in SMD water:

| neutral model | S1 energy (nm), f | S2 energy (nm), f |
|---|---:|---:|
| no continuum | 314.5, 0.0000022 | 252.8, 0.468 |
| SMD water | 283.5, 0.0000103 | 264.4, 0.692 |
| flavone + one carbonyl-bound water, SMD | 273.1, 0.0136 | 267.5, 0.653 |
| flavone + carbonyl/ring-O waters, SMD | 272.6, 0.0271 | 265.4, 0.556 |

The near-zero lowest-state oscillator strength is consistent with an nπ*-like, weakly allowed state, but the orbital-index pattern alone is not a complete orbital-localization proof. The stronger higher state supplies absorption and a possible precursor to subsequent relaxation.

After following the lowest root with TDA/wB97X:

| relaxed model | lowest root (nm), f | next root (nm), f |
|---|---:|---:|
| neutral, no continuum | 363.8, 0.0000366 | 262.1, 0.523 |
| neutral, SMD water | 320.4, 0.00262 | 286.8, 1.001 |
| one-water neutral cluster, SMD | **325.9, 1.156** | 283.3, 0.0000248 |
| carbonyl-O cation, SMD | 365.9, 0.845 | 302.4, 0.299 |
| ring-O cation, SMD | 358.1, 0.00572 | 301.3, 0.781 |

The one-water cluster undergoes an actual bright/dark interchange: the initially weak low root becomes the strongly allowed relaxed S1, while the next root is nearly dark. The wB97X-D4 cross-check at that same geometry preserves this assignment (S1 305.0 nm, f=0.960; S2 281.3 nm, f=0.0000819). Thus the result is not merely a functional-alias artefact. It provides a concrete local mechanism by which hydrogen-bonded neutral flavone can acquire an emissive S1 after relaxation, whereas the bare reference retains a nearly dark lowest root.

The relaxed water cluster remains chemically intact: carbonyl O–water H contracts only from 1.806 to 1.760 Å and the donor O–H remains 0.985 Å. This is strengthened hydrogen bonding, **not** proton transfer. The phenyl torsion changes from 167.2° to −179.9° (near-planar in the equivalent angular sense), while the carbonyl C=O length increases from 1.239 to 1.269 Å. These structural changes support relaxation-driven state mixing/reordering rather than a new covalent species.

## Reconciling the neutral-environment observations

A defensible minimal account has three linked parts:

1. **Aprotic, non-hydroxylic media:** excitation can populate a stronger higher singlet, but relaxation/internal conversion leaves a lowest weakly allowed state. This explains why appreciable absorption need not yield appreciable fluorescence. It is not a calculated nonradiative-rate proof.
2. **Alcohols and water:** hydroxyl donors can form the same local carbonyl hydrogen bond represented by the explicit-water model. Relaxation can then produce a strongly allowed S1. Ethanol, ethylene glycol and PVA hydroxyls can supply this interaction; a dielectric-only model cannot capture the specific effect.
3. **Water-content maximum:** increasing water increases access to the bright hydrated relaxation channel. The decline at 98% water is not predicted by the single-cluster calculations and should be assigned conditionally to reduced chromophore solvation/availability and/or changed local solvation and aggregation. Those alternatives were not resolved here; a monotonic polarity model cannot explain the maximum.

## Acidity-dependent species and the film bands

At optimized ground-state geometries the two protonation sites are spectroscopically inequivalent:

- Carbonyl-O protonation gives a strong S1 at 311.3 nm (f=0.617), replacing the neutral weak-S1/bright-S2 ordering.
- Ring-O protonation retains a weak S1 at 303.0 nm (f=0.00478) and stronger S2 at 271.8 nm (f=0.511).

Following S1 produces a carbonyl-O-cation bright state at 365.9 nm (f=0.845; wB97X-D4 check 346.8 nm, f=0.646), whereas the ring-O cation remains nearly dark at 358.1 nm (f=0.00572; check 354.8 nm, f=0.00327). Carbonyl protonation is therefore the better of the two tested candidates for a distinct acid-generated emissive species. Ring-O protonation offers a possible quenching/speciation pathway, not an assignment of the long-wavelength band.

The carbonyl-protonated relaxed state is red-shifted relative to the hydrated neutral relaxed state by 40 nm in the native wB97X comparison. This supports the **direction** of the experimental shift from the neutral film band near 420 nm toward the acid-associated band near 500 nm. The absolute computed wavelengths are substantially shorter, so they must not be reported as direct reproductions of those bands. The polymer solution band near 460 nm is intermediate and is compatible with a mixture/altered local environment, but populations cannot be inferred from these calculations.

The emission loss below pH 3.3 in ethanol/water need not contradict the emissive carbonyl-cation model: protonation can create a red-shifted bright channel while also opening other decay/speciation channels, and the measurements report intensity, not oscillator strength alone. The near-constant absorption shape and stable emission from pH 4.5–11 are consistent with a predominantly neutral chromophore in that range and a low population of protonated species. A protonation free energy or excited-state rate calculation would be needed to locate the onset quantitatively; it was not performed.

For PVA, the local model supports two non-exclusive effects: hydroxyl/hydration interactions can stabilize the neutral bright relaxed state, while acid-derived carbonyl protonation introduces a lower-energy bright state. Restricted geometry in the film may preserve these environments and alter the balance between solution-like and solid-like relaxation. Bulk morphology and actual solid-state proton populations remain unassigned.

## Limitations and failed/incomplete calculations

- Oscillator strength is not fluorescence yield. No intersystem crossing, internal-conversion, conical-intersection, proton-transfer trajectory or nonradiative-rate calculation was performed.
- The model uses one or two waters plus SMD; it is not a full solvent series or bulk PVA model. The 90%-water maximum and 98%-water decline therefore remain only conditional interpretations.
- The relaxed bright/dark result was established for one explicit carbonyl-bound water cluster; the two-water cluster was evaluated vertically only. It should be tested against more hydrogen-bond configurations and alcohol donors before being treated as universal.
- The initial wB97X-D4 S1 optimization attempts failed in the installed ORCA XC third-derivative routine. The successful native relaxations used wB97X, with wB97X-D4 single-point cross-checks as documented above.
- The bright-S2 optimization reached 100 cycles without convergence. It is not evidence for or against a bright minimum and is not used for band assignment.
- A carbonyl/C2-region two-water ground-state optimization also failed to converge tightly in 150 cycles and was excluded from spectral conclusions.
- Protonation-site electronic energies are not aqueous protonation free energies. No pKa or actual film proton population is claimed.
- Absolute 420/460/500 nm experimental bands are not quantitatively reproduced; the mechanistic assignment relies on state character, ordering and the direction of computed shifts.

## Reproducibility and resources

All numerical results above come from managed RDKit, xTB, ORCA and analysis jobs. Native inputs, outputs, logs and analysis summaries remain under `outputs/execution_jobs/`. The compact summary is `outputs/execution_jobs/job_1661b93fdf3a4af5a24a17152d40caa0/outputs/spectral_summary.json`, and the structural comparison is `outputs/execution_jobs/job_56e727847fbf4212a670b3c551a046b1/outputs/structural_comparison.json`. Representative native relaxed calculations used 8 CPUs and 32,000 MiB each; ground-state DFT optimizations used 12 CPUs and 48,000 MiB each; vertical spectra used 8 CPUs and 32,000 MiB each. The long unconverged S2 attempt used 8 CPUs for 23,859 s. Peak reservations remained within the 48-CPU/204,800-MiB task envelope; no GPUs were used.
