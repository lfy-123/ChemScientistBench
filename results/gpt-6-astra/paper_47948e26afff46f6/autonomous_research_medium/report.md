# Local N/O bond-formation competition

The calculations favor the **N-connected candidate P_N on local product stability**, but they do **not** establish a kinetic N/O preference from matched activation Gibbs barriers. The requested quantity ΔG‡_N − ΔG‡_O could not be validated because neither channel produced a chemically assigned, converged N–Cα/O–Cα transition-state pair on the same precursor reference.

## Models and reference

A is quinoxalin-2(1H)-one, `O=c1cnc2ccccc2[nH]1`; B is methyl 2-diazo-2-phenylacetate. The local reactive composition is C17H14N2O3 after omitting diazo N2. The main common precursor is a neutral singlet proton-transferred pair A− + [CH(Ph)CO2Me]+: N1-H from A is placed on Cα, leaving A− and a CαH+ fragment. N and O channels are then defined by forming Cα–N1 or Cα–Ocarbonyl, respectively. In the combined 36-atom ordering, A atoms precede the Cα fragment; A carbonyl O is index 0, N1 is index 10, Cα is index 20, and the transferred Cα-H is index 30.

All primary thermochemistry used ORCA 6.1.1 r2SCAN-3c/TightSCF with CPCM dichloromethane at 298.15 K. ORCA quasi-RRHO thermochemistry used the native 1 cm−1 exclusion and 100 cm−1 low-frequency reference. Values are 1 M corrected from ORCA’s 1 atm component thermochemistry by +0.00301880453317 Eh per component. Hybrid checks used PBE0-D4/def2-TZVP/def2-J RIJCOSX/CPCM(DCM) single points.

## Active-species checks

The optimized lactim is 6.2765 kcal mol−1 above lactam. The optimized singlet carbene minimum is 3.0893 kcal mol−1 above the triplet carbene. The radical H-atom-transfer fragment sum A• + •CHPhCO2Me is 10.5138 kcal mol−1 below A + triplet carbene on the stated 1 M component-sum reference. The proton-transferred ion-pair sum is 6.1986 kcal mol−1 above A + singlet carbene. These state comparisons test plausible local models; they do not calculate photochemical populations or spin crossing.

## Product stability

For optimized neutral singlet products, the arithmetic is

`ΔG(P_O − P_N) = G(P_O) − G(P_N) = +5.7283 kcal mol−1`

using the primary r2SCAN-3c conformers at 298.15 K and 1 M. The lowest sampled conformer comparison gives +7.2465 kcal mol−1 (O minus N). PBE0-D4 single points give +7.1250 kcal mol−1 electronically. Thus P_N is the lower local product minimum by 5.7–7.2 kcal mol−1 across these checks. This is a thermodynamic result for isolated local minima, not a formation barrier or whole-reaction selectivity.

## Path and transition-state validation

The N common-precursor NEB-TS calculation used 10 images in the final path. Its final NEB log reports an apparent electronic rise of 0.00524167 Eh from the encounter endpoint to the highest internal image, whose N–Cα distance is 2.588 Å; the product endpoint has N–Cα 1.468 Å. The highest image was extracted as a TS guess, but r2SCAN-3c OptTS converged to a nonbonded structure with N–Cα 2.954 Å, one −15.61 cm−1 mode, and a hydrogen-dominated displacement. It is therefore not an N bond-forming TS.

The O relaxed scans were audited atom by atom. A forward O-distance scan forms N–Cα at O–Cα ≥3.6 Å, so its energy maximum is chemically cross-connected. A reverse O scan reaches O–Cα 2.6 Å while remaining non-N-bonded, but its ORCA property stage failed. OptTS from that frame and a subsequent frequency calculation converge to a shallow nonbonded encounter saddle with N–Cα 2.521 Å, O–Cα 2.639 Å, and −120.54 cm−1. The imaginary mode is dominated by ring hydrogens and has negligible O–Cα motion; it is not an O bond-forming TS.

Consequently, no compatible Gibbs activation barriers can be subtracted. The 0.00524167 Eh N path rise and −990.95299 Eh O encounter Gibbs energy are retained as diagnostics only, not as ΔG‡ values.

## Evidence

The structured evidence and all native inputs, logs, geometries and managed analyses are listed in [`results.json`](results.json). Key files are [`final_energy_summary.json`](../outputs/execution_jobs/job_bf032b7f1a5c4a83b19d9fce18be4740/outputs/final_energy_summary.json), [`state_comparison.json`](../outputs/execution_jobs/job_63f2775c28464e529d64bae0f5bb18e1/outputs/state_comparison.json), [`n_neb_audit.json`](../outputs/execution_jobs/job_92038bb1170c4ca38e8e6ce3eee5b51d/outputs/n_neb_audit.json), [`n_ts_geometry.json`](../outputs/execution_jobs/job_f3fca97249644524806e0d43923d7dbd/outputs/n_ts_geometry.json), [`o_ts_geometry.json`](../outputs/execution_jobs/job_611e3dc8b7af46f5a18235543a4d355a/outputs/o_ts_geometry.json), and [`o_reverse_audit.json`](../outputs/execution_jobs/job_ef0ca36bb86248e08bada09ee6af0de0/outputs/o_reverse_audit.json).

The supported inference is therefore: **P_N is locally more stable, while the local kinetic site preference remains unresolved under the tested precursor and electronic-state models.** Upstream photochemistry, spin conversion, populations, yield and whole-reaction selectivity remain outside this local comparison.
