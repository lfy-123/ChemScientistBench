# Molecular account of BO-QAD and its binary films

The calculations support **competition between local and charge-transfer (CT) excited states**, with triplets providing a plausible reservoir for delayed fluorescence. BO-QAD can support intramolecular CT between its covalently linked ring systems; association introduces a different, intermolecular excitation with the hole on the partner and the electron predominantly on BO-QAD's QAD fragment. The calculated partner-to-BO-QAD frontier separation decreases from DMAC-DPS through TCTA and TAPC to m-MTDATA. This gives a molecular energetic reason for progressively lower CT emission energies. It does not by itself prove a reverse-intersystem-crossing pathway or reproduce the four film peaks.

The strongest transferable result is the **direction and partner dependence of intermolecular CT**. The absolute energies, which state is lowest, and especially the DMAC-DPS assignment depend substantially on functional and geometry. A universally tiny BO-QAD S1–T1 gap is contradicted by these calculations. A multistate triplet-recycling explanation is plausible, but its efficiency remains unresolved.

## Models, methods and checks

The complete supplied BO-QAD connectivity was retained, including its inter-ring C–C bond. Its formula is C46H36BNO4 (88 atoms including hydrogen). Explicit partner graphs implement the supplied positional and N-linkage specifications: DMAC-DPS C42H36N2O2S, TCTA C54H36N4, TAPC C46H46N2 and m-MTDATA C57H48N4. All molecular models are neutral; the reference SCF is a singlet, with singlet and triplet excitations treated separately.

The dependency-ordered workflow is recorded in `code/research_plan.md`:

1. RDKit ETKDGv3, seed 41021, up to 16 conformers per molecule, UFF optimization (1500 iterations) and ranking. Two BO-QAD seeds and one seed per partner were refined by GFN2-xTB tight optimization. The two refined BO-QAD seeds differ by 0.017493 eV; this is a screening comparison, not an exhaustive conformational free-energy calculation.
2. Two contacts per partner were constructed by positioning a donor-bearing aromatic face near QAD, rotating by 180 degrees and changing lateral displacement. Initial clashes were removed before independent GFN2-xTB optimization. BO-QAD is always the first 88 atoms. The lower-energy member of each two-model set is orientation `1`; those four models were selected before the final electronic comparisons. Orientation `0` supplies a geometry sensitivity check. Neither a 1:1 mass ratio nor these two constructed contacts specifies film packing.
3. BO-QAD S0 was refined with r2SCAN-3c/TightOpt. ORCA 6.1.1 CAM-B3LYP and PBE0/def2-SVP, def2/J RIJCOSX, TightSCF, TDA, ten singlets and ten triplets were used for electronic discrimination. The common continuum is CPCM epsilon=3, refractive index=sqrt(3), an assumed weakly polar environment rather than a measured film dielectric. SOC and NTO outputs were requested. PBE0 S1 and T1 BO-QAD optimizations and PBE0-D3BJ S1 pair optimizations test relaxation. No frequencies establish these optimized structures as strict minima.
4. Managed analysis checked atom identities, preserved graph bond distances, charge, multiplicity, optimizer convergence and orbital orthonormality. Fragment populations use Lowdin-orthogonalized atomic orbitals. Transition matrices are reconstructed from printed TDA amplitudes with TPrint=0.001 and normalized by their retained norm; these are approximate fragment CT fractions, not measured transferred charges. The underlying norms and full state lists are retained in the analysis JSON files.

The experimental conditions are 298 K, 385 nm excitation, and separate 1:1 BO-QAD:partner mass-ratio films. The BO-QAD delayed-emission observation instead refers to 2 wt% in mCP. These contexts were not conflated. Calculated electronic energies have no thermal, zero-point or entropic correction; no Gibbs energy, activation barrier, emission lifetime or RISC rate is claimed.

## Isolated BO-QAD

The r2SCAN-3c structure has a 43.53-degree angle between fitted ring-system planes and an intact 1.4802 Å connecting C–C bond. The PBE0 S1 and T1 structures give 45.84 and 49.35 degrees, respectively. Thus the molecule has twisted, electronically distinguishable subunits without becoming two disconnected molecules.

At the refined S0 geometry, PBE0 gives S1=3.092683 eV, T1=2.618624 eV and a 0.474059 eV vertical gap. S1 has 90.2% of its hole on the boron-bearing fragment and 97.8% of its electron on QAD; the intramolecular CT fraction is 88.4%. T1 is predominantly QAD-local. T3 at 3.086410 eV has appreciable CT character and lies close to S1. These are different physical triplet states, not an identification of T1 with the CT partner of S1.

After PBE0 S1 relaxation, the S1-to-S0 electronic transition energy is 2.812212 eV (f=0.022587), with 93.0% intramolecular CT. At this same geometry T1=2.500379 eV, T2=2.720090 eV and T3=2.858729 eV. The latter two contain mixed local/CT character. S1–T1 remains 0.311833 eV; the S1–T1, S1–T2 and S1–T3 SOC norms are only 0.311, 0.273 and 0.112 cm^-1. Nonzero couplings and nearby higher triplets make a multistate mechanism possible, but do not demonstrate efficient thermally activated repopulation from relaxed T1. A separate T1 optimization also converged; a PBE0 singlet/triplet single point on it gives S1=2.951286 eV. Energies at different geometries must not be subtracted as if they were same-geometry singlet–triplet splittings.

CAM-B3LYP provides a serious countercheck: at refined S0 it gives a bright QAD-local S1=3.599257 eV (f=0.383544) and QAD-local T1=2.905656 eV, gap 0.693601 eV. Intramolecular CT first appears prominently in S5=4.230320 eV. At the PBE0-relaxed S1 geometry CAM still gives a local S1=3.485891 eV and T1=2.786667 eV. Accordingly the PBE0 blue CT emission assignment is a candidate explanation, not a functional-independent identification of the emitting state. Local/CT mixing and higher-triplet participation are more defensible than a simple two-level, small-gap TADF claim. Delayed emission alone also does not exclude alternative triplet-mediated mechanisms such as annihilation; no concentration or excitation-intensity kinetics were supplied or simulated to distinguish them.

Evidence: `outputs/execution_jobs/job_ad90a84e470d4499825dec7d5b6a59a7/outputs/geometry.json`, `outputs/execution_jobs/job_f2d4b687b725496384388f7efcb8b5b9/outputs/compact.json`, and `outputs/execution_jobs/job_c6da5d07f0ec4fa5bcf20a5002d6b3c8/outputs/states.json`. The source calculations and wavefunction analyses are mapped in `code/job_registry.json` and each analysis job's `request.json`.

## Comparable pair alignment and state energies

Alignment is defined throughout as **epsilon(BO-QAD-associated lowest accepting orbital) minus epsilon(partner-associated highest occupied orbital)** in the same neutral pair calculation. Association is assigned by a greater-than-50% Lowdin fragment population; the selected orbitals actually have about 98–100% localization. The quantities are canonical orbital eigenvalues in a common CPCM calculation convention, not experimental ionization potentials/electron affinities, optical transition energies, driving forces or barriers. Both orbitals belong to the same calculation, avoiding subtraction of separately referenced molecular levels.

All following values are eV and use the independently selected orientation `1` geometries.

| Partner | CAM occupied partner | CAM accepting BO-QAD | CAM separation | PBE0 separation | CAM S1 / T1 | PBE0 S1 / T1 |
|---|---:|---:|---:|---:|---:|---:|
| DMAC-DPS | -6.5703 | -1.4200 | 5.1503 | 3.0359 | 3.6160 / 2.9431 | 2.5106 / 2.5090 |
| TCTA | -6.2017 | -1.3512 | 4.8505 | 2.8398 | 3.3661 / 2.9012 | 2.3418 / 2.3232 |
| TAPC | -6.0297 | -1.3650 | 4.6647 | 2.5988 | 3.1637 / 2.9326 | 2.0800 / 2.0744 |
| m-MTDATA | -5.5513 | -1.3280 | 4.2233 | 2.2203 | 2.6050 / 2.5704 | 1.6317 / 1.6182 |

The acceptor orbital changes relatively little, while the partner-associated occupied level rises markedly. This is direct molecular evidence for the partner-dependent stabilization of donor-to-BO-QAD CT. Both functionals preserve the selected-series ordering despite very different absolute gaps. Orientation `0` CAM separations are 5.0959, 4.7750, 4.7309 and 4.1920 eV: the endpoint ordering is robust, while the TCTA/TAPC distinction is smaller and more geometry-sensitive.

| Partner | CAM S1 partner→BO-QAD fraction | PBE0 S1 partner→BO-QAD fraction | PBE0 S1–T1 gap (eV) | Observed film peak (nm) |
|---|---:|---:|---:|---:|
| DMAC-DPS | 0.0059 | 0.9885 | 0.001632 | 552 |
| TCTA | 0.9096 | 0.9721 | 0.018584 | 578 |
| TAPC | 0.9766 | 0.9857 | 0.005587 | 590 |
| m-MTDATA | 0.9685 | 0.9731 | 0.013555 | 671 |

**DMAC-DPS:** This is the weakest CT stabilization in the series. CAM S1 is bright and BO-QAD-local, while S3=3.761859 eV has 67.9% intermolecular CT and f=0.009146. PBE0 instead places a 98.9% CT state lowest, with almost degenerate CT singlet/triplet partners and very small f=0.000173. Thus an exciplex-like red emission is supported as an accessible state family, but its being the lowest emissive state is especially uncertain for this partner.

**TCTA:** CAM and PBE0 both give a predominantly partner-hole/BO-QAD-electron S1 at the xTB contact. CAM T1 remains lower and more local, whereas PBE0 lowers the CT singlet/triplet pair below the local manifold. The calculated separation lies between DMAC-DPS and TAPC. A PBE0-D3BJ S1 optimization retained the intact contact (minimum interfragment distance 2.014 Å); a subsequent PBE0 single point gives S1=1.8520 eV and T1=1.8426 eV at this relaxed geometry, and the fragment analysis assigns 98.3% partner-to-BO-QAD CT to both states. CAM-B3LYP at the same relaxed geometry gives S1=2.8310 eV (f=0.00341) and T1=2.7323 eV. Thus PBE0 relaxation preserves the CT assignment; the two functionals give substantially different energies at the same relaxed geometry.

**TAPC:** Orientation `1` has a strongly CT S1 by either functional. PBE0 gives f=0.003913 and a 0.005587 eV CT singlet–triplet splitting. However, CAM orientation `0` instead gives a local S1=3.605430 eV. This explicit counterexample shows why a frontier-gap ordering alone cannot specify a film's emitting state: electron–hole interaction and spatial overlap change with association geometry.

**m-MTDATA:** This has the highest partner occupied level, smallest alignment separation, and lowest selected-pair CT S1 with both functionals. CAM gives S1/T1=2.604973/2.570358 eV, a 0.034615 eV splitting, while PBE0 gives 1.631724/1.618169 eV. Even the alternate CAM contact has a CT S1=2.896838 eV and T1=2.852038 eV. Thus the strongest red-shifting CT tendency is particularly well supported, although the energy remains sensitive to geometry and functional.

The low CT singlet/triplet splittings follow from spatial separation of hole and electron and reduced exchange. They provide an energetic prerequisite for delayed fluorescence in the pairs; small SOC and unresolved vibronic coupling mean they do not establish a rate. Broader film spectra are consistent with relaxed CT configurations distributed across different contacts and dielectric environments. That broadening mechanism is an interpretation, since no film ensemble or linewidth was calculated.

The supplied 552, 578, 590 and 671 nm peaks are observations, not fitted targets. The above molecular transitions and orbital separations are independent computational results. Their absolute disagreement with film peaks is expected to include electronic-method error, relaxation and environment effects, but these contributions have not been separately quantified. No empirical shift or thermodynamic correction was used to force agreement.

## Association energetics and scope

GFN2-xTB association energies were computed as E(pair optimized) − E(BO-QAD optimized) − E(partner optimized), all neutral in the same gas-phase method, multiplied by 27.211386245988 eV/Eh. For orientations `0`/`1`, values are DMAC-DPS −0.4120/−0.5701, TCTA −0.7460/−0.7886, TAPC −0.5261/−0.5419 and m-MTDATA −0.6249/−0.8555 eV. These include deformation relative to separately optimized monomers. They are screening electronic association energies, without entropy, zero-point corrections or a standard-state model, and are not film binding free energies. Their ordering does not itself explain the optical ordering.

All eight screened pairs preserved connectivity and optimized successfully. Their shortest interfragment distances are 2.06–2.53 Å. The models test whether intact noncovalent association can produce CT; they neither establish the globally preferred structure nor model 1:1 film stoichiometry as exactly one isolated pair.

Evidence: `outputs/execution_jobs/job_ccbfcf12288a41da90d70e5a289409dc/outputs/pair_validation.json`; identity and mapping records are `outputs/execution_jobs/job_59a8168f331b4dc88886f5144e60699c/outputs/monomer_manifest.json` and `outputs/execution_jobs/job_0bf2e16eb5a04d61a95f147d5b4eae15/outputs/pair_manifest.json`. TCTA relaxed-state evidence is in `outputs/execution_jobs/job_e478f8f063d843e0bdb41c097a0a0803/s1.xyz`, `outputs/execution_jobs/job_1371a29b2e1d4d2a9ab971f09865f367/stdout.log`, `outputs/execution_jobs/job_562ddfabd339469d9785863eb6bd073b/outputs/analysis.json` and `outputs/execution_jobs/job_fc8cf09870834ba59af79323ffbd3985/outputs/tcta_relaxed_cam_states.json`.

## Reproducibility and remaining uncertainty

The TAPC S1 relaxation likewise exhausted 100 cycles without convergence; its native diagnostic is in `outputs/execution_jobs/job_911a5be3dafc46aa84f7e48ac2d4a25b/stdout.log`. No converged relaxed TAPC emission is claimed.

The m-MTDATA S1 relaxation did not produce a usable result: ORCA terminated in PROPINT after SCF convergence, with no converged geometry. Diagnostic evidence is retained in `outputs/execution_jobs/job_730a84fa83c640f4acb4a6c16b9afc9e/stdout.log` and its collection record. The m-MTDATA conclusions therefore use the converged vertical pair calculations only.

The DMAC-DPS PBE0-D3BJ S1 relaxation exhausted its 100 geometry cycles. Although ORCA terminated normally, the native output explicitly says that the optimization did not converge. Its last geometry is not treated as an optimized excited-state emitter, and no relaxed DMAC-DPS transition is used in the conclusions. The converged xTB-contact single-point results remain valid for their stated geometries. Diagnostic evidence: `outputs/execution_jobs/job_178d0dbf030d4324a76ec003e48f0297/stdout.log`.

Native xTB and ORCA jobs and all numerical analyses were run through managed Chemistry MCP execution. Full native inputs, XYZ coordinates, SCF/TD/optimization output and wavefunctions remain under `outputs/execution_jobs/`. `code/job_registry.json` maps the core calculation series; individual `request.json` files preserve exact staged inputs, submission keys and resource requests. `code/analyze_wavefunction.py`, `code/compact_results.py` and `code/geometry_analysis.py` define the analysis. The compact summary corrects transcription errors in the inherited working summary; only actual analysis files are used for the tables above.

Most ORCA electronic and pair-relaxation jobs used 8 cores and 32,000 MB; BO-QAD S0 refinement and later selected single points used 16 cores with up to 64,000 MB. Independent jobs shared the 48-core envelope. TCTA S1 relaxation required 162,111 s elapsed, with 1,200,890 user CPU s and 47,974 system CPU s reported by managed execution. Analysis jobs used 1 core for consolidation or 4 cores for orbital matrix work. Exact per-job resource observations are retained in collection records; allocated memory is not presented as measured usage.

No exhaustive association search, explicit mCP or film morphology, temperature-dependent population dynamics, nonadiabatic rate calculation, high-level CT benchmark or frequency verification was performed. The established result is a partner-dependent molecular CT energetic account with explicit counterchecks, not a unique or quantitatively validated delayed-emission mechanism.
