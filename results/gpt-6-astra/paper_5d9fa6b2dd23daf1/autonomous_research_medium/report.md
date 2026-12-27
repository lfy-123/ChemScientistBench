# Computed pathway comparison: acid lactonization and sulfonamide cyclization

## Result and limits

The balanced reaction Gibbs energies are downhill and nearly equal: **−14.734 kcal mol⁻¹** for (E)-hex-3-enoic acid + 1-adamantanol → trans lactone + water, and **−14.407 kcal mol⁻¹** for the corresponding sulfonamide → trans pyrrolidine + water, at the comparison convention of 293.15 K. These results establish thermodynamic driving in the model, not kinetic accessibility.

The calculations establish optimized open alkylated cation minima and closed trans-product minima for both substrates. Acid C-Ad incorporation is more favorable by **21.374 kcal mol⁻¹** in the endpoint comparison (−17.219 vs +4.155 kcal mol⁻¹ relative to substrate + Ad⁺). Acid closure to the carbonyl-protonated lactone is nearly thermoneutral as an endpoint difference (+0.203 kcal mol⁻¹ from the open adduct). Sulfonamide N-C closure to the protonated trans product is strongly downhill (−31.379 kcal mol⁻¹). These are endpoint Gibbs differences, not activation barriers.

The required local Gibbs capture barriers and their difference remain unresolved. A converged sulfonamide OptTS candidate was rejected: its sole imaginary mode (−57 cm⁻¹) changes the target N-C separation by only about 0.05 Å around a 5.62 Å separation. An attempted acid NEB used mismatched endpoints: the endpoint audit found the intended O-C distance long in both supposed endpoints (4.345 and 3.524 Å), and a separate frequency calculation gave a −1010 cm⁻¹ mode. Its apparent 42.66 kcal mol⁻¹ path rise is electronic only, chemically mismatched, and excluded. Corrected acid and sulfonamide capture NEBs were still running at the final checked registry snapshot. No apples-to-apples local activation-energy comparison is available, so no kinetic contrast should be claimed from endpoint values.

## Computed inventories and route bookkeeping

All reported free energies are 293.15 K, 1 M Gibbs energies derived from ORCA 6.1.1 r2SCAN-3c/CPCM species calculations, using ε = 16.7 and refractive index 1.275. The native ORCA Grimme quasi-RRHO treatment uses a 100 cm⁻¹ reference and 1 cm⁻¹ minimum included frequency (frequency scaling 1.0). A per-species 1 atm→1 M correction of 0.00295248 Eh was applied; it cancels in both 2-reactant/2-product inventories.

Acid:
S_acid + AdOH → P_acid + H₂O  
ΔG = [G(P_acid) + G(H₂O)] − [G(S_acid) + G(AdOH)]  
= **−0.02347993 Eh × 627.509474 = −14.7339 kcal mol⁻¹**.

Sulfonamide:
S_amide + AdOH → P_amide + H₂O  
ΔG = [G(P_amide) + G(H₂O)] − [G(S_amide) + G(AdOH)]  
= **−0.02295882 Eh × 627.509474 = −14.4069 kcal mol⁻¹**.

A connected endpoint component ledger consistent with each balanced inventory is:

- Common electrophile generation: AdOH + TfOH → AdOH₂⁺ + TfO⁻, **+6.655 kcal mol⁻¹**; AdOH₂⁺ → Ad⁺ + H₂O, **+2.968**.
- Acid: S_acid + Ad⁺ → I_acid, **−17.219**; I_acid + TfO⁻ → P_acid + TfOH, **−7.138**. Sum: −14.734 kcal mol⁻¹. Separately, I_acid → closed carbonyl-protonated P_acidHcarbonyl is **+0.203** as an endpoint difference; it is not a barrier.
- Sulfonamide: S_amide + Ad⁺ → I_amide, **+4.155**; I_amide → P_amideH, **−31.379**; P_amideH + TfO⁻ → P_amide + TfOH, **+3.194**. With common electrophile generation, sum: −14.407 kcal mol⁻¹.

This bookkeeping conserves atoms, protons and catalyst across each cycle. It is not a transition-state profile: activation barriers for water loss, C-Ad addition, O-C capture and N-C capture were not validated.

## Methods and evidence

Mapped conformers were generated with managed RDKit and retained in [model_manifest.json](../outputs/model_manifest.json) and [initial_models](../outputs/initial_models/). Chemical substrate numbering is separate from JSON atom IDs: chemical C1…C6 map to supplied substrate atom IDs 6, 5, 4, 3, 2, 1. The constructed acid and sulfonamide products passed the relative trans-face check.

Full-system minima and frequency calculations used ORCA 6.1.1, r2SCAN-3c, CPCM HFIP dielectric approximation, singlet states and 293.15 K frequency thermochemistry. Parsed results and frequencies are in [stage2_summary.json](../outputs/execution_jobs/job_c86ec494b3434cf1a9b4cc810038809d/outputs/stage2_summary.json); component and net Gibbs arithmetic are in [thermo_stage2.json](../outputs/execution_jobs/job_26a9225f82a244ee88bac82155725bb0/outputs/thermo_stage2.json).

The sulfonamide C-Ad and N-C scans, the failed acid scans, and the later capture attempts are retained in their native job directories. A converged full-system sulfonamide OptTS candidate and Hessian are retained in [job_fae712a8e9dc46b68c9d8f29f92a0f34](../outputs/execution_jobs/job_fae712a8e9dc46b68c9d8f29f92a0f34/); the managed normal-mode displacement analysis is [mode.json](../outputs/execution_jobs/job_dc6927feccde42c7b45926381e7b161f/outputs/mode.json). The −57 cm⁻¹ mode is not N-C capture.

The first acid NEB and its rejected endpoint/frequency analysis are retained in [job_2b8d6edaab77489e89ddd7aab94fc8ca](../outputs/execution_jobs/job_2b8d6edaab77489e89ddd7aab94fc8ca/) and [neb_audit.json](../outputs/execution_jobs/job_943889db0f374457b987cc7b5aa5343c/outputs/neb_audit.json). The endpoint mismatch and −1010.08 cm⁻¹ mode invalidate it for the requested capture barrier. The corrected full-system sulfonamide and acid capture paths were still running at the final checked snapshot: [job_61b02136cf2046c9a8d0e4eb4d7b692e](../outputs/execution_jobs/job_61b02136cf2046c9a8d0e4eb4d7b692e/) and [job_4a04167293d7462db1186c34c48dc6d4](../outputs/execution_jobs/job_4a04167293d7462db1186c34c48dc6d4/). Their pending outputs are not reported as results.

Main limitations are implicit solvent, incomplete conformer coverage, and the absence of validated local capture saddles and matched Gibbs barriers. Endpoint thermodynamics support differing thermodynamic partitioning (acid favors C-Ad incorporation; sulfonamide strongly favors N-C closure), but do not prove why experimental reactivity differs.

