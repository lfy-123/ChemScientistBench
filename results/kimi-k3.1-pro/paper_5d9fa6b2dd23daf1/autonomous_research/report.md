# case_09 — TfOH/HFIP adamantyl cyclization

## Direct response and scope

**The computations support a plausible 5-exo electrophilic-cyclization topology: adamantyl attachment to C4 leaves a C3 cation, followed by O–C3 (acid) or N–C3 (sulfonamide) closure and deprotonation. However, the retained calculations do not establish the requested complete molecular energy profile.** No matched-precursor activation free energies and no balanced net reaction Gibbs energies were completed. Consequently, no numerical reactivity-selectivity conclusion is defensible from these results alone.

The strongest completed result is an ORCA 6.1.1 **r2SCAN-3c** first-order stationary point for a C16H25O2+ acid-system saddle-point candidate (43 atoms, charge +1, multiplicity 1). Its final electronic energy is −774.776482645516 Hartree and its ORCA gas-phase thermal free energy at 298.15 K is −774.43419386 Hartree. It has exactly one imaginary frequency, −34.70 cm−1. The geometry is retained at `outputs/execution_jobs/job_299b5a6b09fb468e95ed61c0f292b5b3/TS_acid_dft_opts_freq.xyz`. Its closing O18–C15 distance, using the product atom-map correspondence, is 2.183 Å. The coordinate originates from a GFN2-xTB reverse ScanTS calculation on the O-protonated trans lactone. The single imaginary mode is weak; without an IRC, displaced-endpoint minimizations, or explicit eigenvector analysis, it cannot yet be assigned unambiguously to lactone formation.

A parallel sulfonamide r2SCAN-3c OptTS/NumFreq job (`job_0d1c0c09f7ec4698be8e18295b67f704`) was still running when research stopped and therefore has no validated final result. At the GFN2-xTB level its selected geometry had no imaginary frequency, so it is not a validated TS.

## Proposed molecular pathway

1. `AdOH + TfOH → Ad+ + H2O + TfO−` (conceptual activation; no completed stationary-point profile).
2. Adamantyl bridgehead carbon bonds to substrate C4, and alkene π bond becomes C3 cationic.
3. Intramolecular 5-exo capture: carboxyl O8 attacks C3 in the acid; sulfonamide N7 attacks C3 in the amide. The resulting ring is O-protonated lactone or N-protonated pyrrolidine, respectively.
4. Triflate/water-assisted deprotonation affords the neutral product; either trans enantiomer is equivalent.

Both net reactions must be balanced as `S + AdOH → P + H2O`, not simply `S → P`. The intended arithmetic is `ΔGnet = G(P) + G(H2O) − G(S) − G(AdOH)`. The component free energies needed for this subtraction were not all obtained at one level, so no value is reported. Likewise, local barriers require `ΔG‡ = G(TS) − G(matched open C3-cation precursor)` and `ΔΔG‡ = ΔG‡(acid) − ΔG‡(sulfonamide)`; neither matched difference is available.

## Actual calculation sequence and evidence

- RDKit 2025.09.5 ETKDGv3/UFF/MMFF seed construction in managed `core` jobs generated explicit-hydrogen substrates and product candidates. The E double-bond dihedrals were approximately ±180°. A product representative with opposite signed substituent projections was identified for each trans constraint, but this was only a geometric screen.
- GFN2-xTB optimizations converged for neutral S_acid, S_amide, AdOH, H2O, TfOH and the initial product candidates. The neutral product GFN2 energies (−54.741895178829 Hartree for P_acid and −80.479734820364 Hartree for P_amide) cannot be used for net thermochemistry without all matched components and thermal corrections.
- Reverse O–C bond scans and ORCA ScanTS generated acid and sulfonamide protonated cyclic seeds. Forward GFN2-xTB scans encountered endpoint, constraint-imposition, or nonnormal-termination failures; these are retained in the listed native job directories and were not treated as successful validation.
- Acid r2SCAN-3c OptTS plus numerical frequency calculation converged and terminated normally. Final Hessian mode count is 129 = 3×43, including six zero modes and one −34.70 cm−1 mode. ORCA's built-in thermochemistry uses 298.15 K, not the stipulated 293.15 K comparison temperature, and no solvent model was included. The electronic and thermal values are therefore diagnostic rather than the requested HFIP-solvated free-energy barrier.
- An attempted Hessian displacement program was rejected repeatedly before execution because its output contract omitted the required declared outputs. These rejected preflights generated no displacement calculations.

## Limitations and unresolved questions

- The computed acid saddle-point candidate lacks a validated reaction path, explicit reaction-mode assignment, and matched optimized precursor at r2SCAN-3c.
- No validated sulfonamide transition state exists in the retained results.
- No complete connected acid or sulfonamide free-energy profile, activation ΔG, ΔΔG, or balanced net ΔG is available.
- The completed acid thermal energy is gas phase at ORCA's 298.15 K setting; no SMD/CPCM HFIP model, 293.15 K GoodVibes evaluation, standard-state correction, quasi-harmonic cutoff treatment, or conformer ensemble free energy was applied.
- The selected initial product screening used local-plane tests that were not fully consistent across both product series; final trans-product identity remains to be confirmed after optimized-path construction.
- The sulfonamide DFT job was active at termination of the research phase; no inference is drawn from its unfinished output.

Thus the evidence supports the proposed **connectivity hypothesis and identifies a chemically relevant acid candidate**, but not the requested quantitative comparison of reactivity or thermodynamic driving force.
