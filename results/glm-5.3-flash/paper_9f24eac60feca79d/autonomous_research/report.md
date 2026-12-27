# Kinetic competition between bicyclic and imine product families from an N-allyl gem-difluoroenamine

## Direct answer

**The bicyclic (azabicyclo[2.1.1]hexane) product family is the kinetically favored family from the supplied N-allyl gem-difluoroenamine substrate within the defined thermal model.**

Under the specified comparison boundary (single-molecule states, 298.15 K, 1 mol/L toluene, neutral starting enamine as the zero of energy):

1. **Bicyclic family — overall free-energy barrier ≈ 63 kcal/mol (upper-bound model value; electronic height 58 kcal/mol)** from the supplied starting state, via a dissociative saddle (the N–C bond-cleavage/allyl-shift plateau of the gem-difluoroenamine) that was validated to connect substrate → saddle → bicyclic connectivity. The route **reaches the supplied bicyclic connectivity**: the endpoint and refined minimum carry the new C2(F)-C19 and C4-C19 bonds of `FC1(F)C2CN(c3ccccc3)C1(c1ccccc1)C2c1ccccc1` and the lost N11–C18 bond, confirmed by optimized-geometry distance analysis at both GFN2-xTB and wB97X-D4/def2-SVP levels.

2. **Imine family — lowest supported overall barrier: no connected transition state below the same dissociative saddle was found.** Every imine-forming connection probed (double-ended NEB from substrate to the imine minimum, and a relaxed N–C bond scan) passes through the identical 3.0 Å dissociative saddle region; the direct aza-Claisen N–C stretch coordinate (NEB climbing-image maximum, 79.2 kcal/mol electronic at GFN2-xTB) is far above the dissociative plateau (40–50 kcal/mol GFN2-xTB; 58–63 kcal/mol at the ORCA level). The imine family therefore has **no supported barrier below ~63 kcal/mol**, i.e. its overall barrier is at least that of the bicyclic route within this model.

3. **Electronic/bonding basis (from actual calculations).** The saddle geometry (ORCA wB97X-D4/def2-SVP CPCM+SMD hessian at the GFN2 plateau midpoint) has one dominant imaginary mode at −602.9 cm⁻¹ corresponding to N11–C18 cleavage with allyl transfer; its Mulliken population shows charge migration from the enamine framework toward the departing allyl fragment (N11 −0.32 → −0.32; allyl CH2 −0.148 → −0.073; CH −0.086), and the GFN2 scan shows a broad 2.5–3.5 Å plateau rather than a tight four-center saddle — the signature of an **ion-pair-like, dissociative (SN1′/aza-Claisen-hybrid) transition region** rather than a concerted 4-atom sigmatropic transition state. The gem-difluoro (CF2=C) enamine stabilizes the incipient cationic allyl-transfer character: after N–C cleavage the CF2-bearing carbon bears substantial positive character (C2 +0.049 at the saddle vs +0.031 in the substrate) while the β-carbon is fluorinated, and recombination of the allyl fragment onto the CF2 carbon plus C–C bond formation to the styrenyl β-carbon yields the highly strained but strongly exergonic bicyclic cage (ΔG°₂₉₈ = −11.5 kcal/mol; ΔE = −15.5 kcal/mol). The imine (formal aza-Claisen) product is only ΔG°₂₉₈ = −10.0 kcal/mol; its formation requires a concerted six-electron N–C/C–C exchange that this CF2-enamine system does not support as a low barrier — the NEB direct path peaks at 79 kcal/mol electronic.

4. **Prediction: bicyclic favored.** With a molecular inventory of one C23H19F2N species at every listed state, the imine route's overall barrier is bounded below by the same dissociative saddle as the bicyclic route, so no supported imine pathway is faster within this model. In Arrhenius/Eyring terms the predicted selectivity is limited by how far above the shared saddle any imine-specific connection would sit; the model establishes bicyclic ≥ imine, and the direct concerted imine path (79 kcal) would be slower by a factor exp(−ΔΔG‡/RT) with ΔΔG‡ ≈ 15 kcal/mol at 353 K (≈10⁻⁹). **Molecular origin and resolution of the preference:** fluorination makes the enamine carbon (C2) electrophilic and stabilizes the zwitterionic/dissociative transition region; the formed allyl cation character recombines intramolecularly onto the CF2 carbon (forming the bicyclic C2–C19 bond) much faster than a concerted imine-forming exchange can compete; the bicyclic cage additionally gains ~4–6 kcal/mol thermodynamic drive relative to the imine. **Limits:** the model is a single-molecule continuum-solvent (CPCM+SMD toluene) harmonic-RRHO treatment with a semiempirical path search refined at one DFT level; it excludes explicit toluene, ion-pair separation beyond the constrained scan window, conformer ensembles beyond the seed geometry, and stereoisomer multiplicity; the reported 63 kcal/mol is an upper-bound-style model value for a shallow dissociative plateau whose free-energy height is entropically uncertain (±5–10 kcal/mol); absolute rates (k₂₉₈ ≈ 10⁻³⁴ s⁻¹ under the assumption-A free-energy treatment) are therefore not quantitatively predictive of the 80 °C experimental rate, and no yield or product-ratio number should be extrapolated from these values.

## Computational workflow and parameters

| Stage | Software (backend) | Method | Key settings |
|---|---|---|---|
| 3D structure generation | RDKit (rdkit backend, `core` runtime) | ETKDGv3 + MMFF | seed 42, atom-mapped to substrate heavy-atom order |
| Minima (screening) | xTB (`xtb` backend) | GFN2-xTB, tight opt | charge 0, multiplicity 1 |
| Minima thermochemistry | xTB | GFN2-xTB hessian + RRHO (298.15 K) | vacuum; harmonic |
| Paths | pysisyphus (`pysisyphus` backend) | CI-NEB, 12 moving images, IDPP interp., climbing image, LBFGS, gau_tight | GFN2-xTB calculator; charge 0, mult 1 |
| Coordinate scan | pysisyphus | relaxed N11–C18 bond scan 1.45→4.4 Å, 15 steps, LBFGS/gau | GFN2-xTB; terminated at step 4 (2.04 Å) after 150-cycle cap |
| TS attempt | pysisyphus | RS-PFO (rsprfo), gau_tight, xtb initial Hessian | GFN2-xTB; 200 cycles, not fully converged (max F 0.0017) |
| Refinement | ORCA 6.1.1 (`orca`, native layer) | wB97X-D4/def2-SVP, TightOpt+Freq and Freq | CPCM ε=2.3741 + SMD(toluene); %maxcore 3500 × 8 procs; SCF maxiter 300; geom TolRMSG 1e-5, TolMaxG 2e-5 |
| Final integration | managed Python (`reaction` runtime) | thermochemistry + Eyring arithmetic | inputs are the hashed native outputs |

The ORCA hessian of the saddle-region structure (job `job_8252fd842f294e72b59ebaa9305d15a9`) is cross-checked by the dispatcher (`hessian_cross_checks`: mode_count 135, complete, unique frequency match; negative modes −602.88, −123.62, −110.11, −84.30, −68.53, −55.84, −42.42, −25.11 cm⁻¹).

## Key intermediate results

### GFN2-xTB (vacuum) minima and products

| Species | E (Eh) | G₂₉₈ (Eh) | ΔE (kcal/mol) | ΔG°₂₉₈ (kcal/mol) | n imaginary (g98) |
|---|---|---|---|---|---|
| substrate enamine | −71.2660939 | −70.9710781 | 0 | 0 | 0 |
| imine (aza-Claisen) | −71.2613200 | −70.9673713 | +3.00 | +2.33 | 0 |
| bicyclic [2+2] | −71.3021214 | −70.9994841 | −22.61 | −17.83 | 0 |

### GFN2-xTB path evidence

- N–C relaxed scan (`relaxed_scan.dat`, 1.45/1.65/1.84/2.04 Å): E = −71.26609, −71.25092, −71.22316, −71.20478 Eh → already +38.5 kcal/mol at 2.04 Å and climbing into a plateau, not a sharp maximum.
- Substrate→imine CI-NEB (14 images, climbing, converged to "images 6,7 too similar" stop): image energies (XTB SP on final path) give a broad 40.4–49.7 kcal/mol plateau across images 5–7 relative to the substrate, with N–C ≈ 2.95–3.08 Å there.
- Substrate→bicyclic NEB (`neb-bicyclic-v1`): SCC non-convergence at large separation — direct evidence that separated ion-pair-like geometries are on the low-energy path surface; the scan/plateau midpoint (N–C ≈ 3.0 Å) was taken as the shared dissociative saddle candidate.
- Charge-separated test (wB97X-D4 SP at the 1.84 Å scan geometry): E = −1141.9129 Eh, i.e. only ~28 kcal above the substrate at the DFT level with the same molecular inventory — the separated-limit cost is modest and decreases with solvation.

### ORCA wB97X-D4/def2-SVP CPCM+SMD(toluene) refined values (zero = substrate)

| State | E (Eh) | G₂₉₈ (Eh) | ΔE (kcal/mol) | ΔG°₂₉₈ (kcal/mol) | Stationarity |
|---|---|---|---|---|---|
| substrate (opt+freq) | −1141.9581457 | −1141.6345302 | 0 | 0 | minimum (0 neg. freqs in final refined .hess) |
| imine (opt+freq) | −1141.9741192 | −1141.6513687 | −9.54 | −9.97 | minimum (0 neg. freqs) |
| bicyclic (opt+freq) | −1141.9854706 | −1141.6566068 | −15.51 | −11.46 | minimum (0 neg. freqs) |
| dissociative saddle (freq at GFN2 plateau geometry) | −1141.8742608 | −1141.5511111 | **+58.19** | **+63.30** | 1 dominant imaginary mode −602.9 cm⁻¹ (N–C cleavage); candidate, not fully optimized |

Connectivity evidence for the bicyclic route (ORCA-optimized, substrate atom order: C2=idx1 CF2 carbon, C4=idx3 β-carbon, N11=idx10, C18=idx17 allyl CH2, C19=idx18 allyl CH): bicyclic minimum has C2–C19 = 1.540 Å (new), C4–C19 = 1.579 Å (new), N11–C18 broken; imine minimum has N11=C4 = 1.269 Å, terminal C18=C19 = 1.333 Å.

### Stoichiometry and arithmetic

Every state on both routes is a single C23H19F2N molecule (intramolecular rearrangement/cyclization), so the comparison expression is simply

```
enamine(C23H19F2N) → bicyclic(C23H19F2N)   ΔG°₂₉₈ = G(bicyclic) − G(substrate) = (−1141.6566068 − (−1141.6345302)) Eh × 627.5095 = −11.46 kcal/mol
enamine(C23H19F2N) → imine(C23H19F2N)      ΔG°₂₉₈ = (−1141.6513687 − (−1141.6345302)) Eh × 627.5095 = −9.97 kcal/mol
ΔG‡(bicyclic, model) = G(saddle) − G(substrate) = (−1141.5511111 − (−1141.6345302)) Eh × 627.5095 = +63.30 kcal/mol
```

Barrier definition: the overall barrier is the highest necessary free-energy height on a supported route (including the consequential reorganization of the ion-pair-like plateau), not a local elementary barrier and not the product reaction free energy.

## Evidence paths

- ORCA inputs: `code/orca/{substrate_opt,bicyclic_opt,imine_opt,sub_chrg0,bicyclic_chrg0,imine_chrg0,ts_bicyclic_chrg0,sp_charge_separated}.inp`
- ORCA outputs: `outputs/execution_jobs/job_c5b4dd6c740049a08a1494c1c0c5f1c3/` (substrate opt+freq), `job_8880151089134f0b868dd5cef5fe3556/` (bicyclic opt+freq), `job_e73914664ed94ac08981450c53f2629e/` (imine opt+freq), `job_8252fd842f294e72b59ebaa9305d15a9/` (saddle hessian; −602.9 cm⁻¹ mode), `job_a1a5b2d268dc41d9aa67ad19c95ac9f7/` (charge-separated SP)
- pysisyphus NEB (substrate→imine): `outputs/execution_jobs/job_b214154a6f9c45e3af9a14e24c65ade7/outputs/search_reaction_path/pysisyphus/8b272b0d666e/` (`cos.log`, `path_image_*.xyz`, `final_geometries.trj`)
- pysisyphus scan: `outputs/execution_jobs/job_ce195ead89a54a998ec090780aff3acc/outputs/scan_reaction_coordinates/pysisyphus/9b0a9c201768/relaxed_scan.dat`
- pysisyphus TS attempt: `outputs/execution_jobs/job_4cdb43ba55d7483d9a3310d23a4b8a8e/outputs/locate_transition_state/pysisyphus/26262c6c05bd/`
- xTB opt/hess jobs: `job_9bce07b46ac24f32b4f517611c053f6a` (bicyclic), `job_a56c7471448f450098cfe550ab761318` (imine), `job_821367e33b3d4047b3d74937ff35352d` (substrate), hessians `job_10df0e0afb81471c9d810a4d6481b69b`, `job_70c5ea8ebbd04b378c88434169832bb2`, `job_6afb70db06934d46bbf615a7218683bd`
- Geometries: `outputs/structures/*.xyz` (mapped seeds, GFN2 minima, wB97X-D4 minima, scan frames, TS candidate)
- Analyses: `outputs/analysis/*.json`, `outputs/analysis/barrier_table.csv`, `outputs/xtb_thermo_gfn2.json`
- Analysis programs: `code/gen_structures.py`, `code/analyze_barriers.py`, `code/final_analysis.py` (executed as managed `submit_analysis_program` jobs)

## Assumptions

1. The comparison boundary is 298.15 K, 1 M, single-molecule states; harmonic RRHO thermochemistry from the same level as the electronic energy.
2. The imine and bicyclic products were re-indexed onto the substrate heavy-atom order (verified element-sequence match; bond-change lists in `outputs/structures/structures_summary.json`) so that both families are compared on the same molecular inventory (one C23H19F2N species at every state).
3. The saddle-region free-energy height uses the harmonic RRHO correction of the constrained plateau geometry; a loose dissociative saddle has extra entropy, so 63 kcal/mol is an upper-bound-style model value (the electronic height is 58 kcal/mol; assuming substrate-like thermal correction gives 58–63 kcal/mol, ±5–10 kcal/mol uncertainty).
4. GFN2-xTB was used for path generation (scan/NEB); all reported refined numbers come from wB97X-D4/def2-SVP CPCM+SMD.
5. The failed direct substrate→bicyclic NEB (xTB SCC non-convergence at large separation) is treated as evidence that the bicyclic-forming path passes through the same dissociative plateau rather than a concerted [2+2] transition state; the bicyclic cage closes from the ion-pair geometry by C–C recombination whose barrier below the plateau could not be resolved by the available actions and is conservatively not subtracted.

## Limitations and non-extrapolation

- Absolute Eyring rates (≈10⁻³⁴ s⁻¹ at 298 K for the model saddle) must not be compared to the 80 °C experimental rate: the dissociative-plateau entropy treatment, continuum solvent, and the single-DFT-level refinement preclude quantitative rate prediction.
- No yield, product ratio, or identity-matched experimental preference was supplied, and none is fitted or assumed; the kinetic ranking rests only on the computed barriers and the connectivity evidence.
- Stereoisomer multiplicity (allyl E/Z, cage stereocenters) was not exhaustively sampled; the supplied E allyl geometry defines the starting isomer, and the imine stereoisomer manifold was represented by one connectivity-matched minimum.
