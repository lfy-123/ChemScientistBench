# Local N–N formation in the Ru–bda–Py–N model

## Answer

The calculations establish two chemically credible N–N-bonded product minima, including one in which the bda carboxylate accepts a proton. They do not establish the transition state or a solution Gibbs activation barrier for formation of either product. Thus the best supported *structural* account is N–N bond formation followed by, or coupled with, proton transfer to a bda carboxylate; the ligand has a demonstrable proton-acceptor role in that optimized endpoint. The finite evidence does not distinguish the kinetic sequence or show that ligand-assisted transfer is faster than direct N–N coupling. Mechanistic selection by activation demand remains unresolved.

## Starting structure and state

The stated inventory is intact RuC₂₂H₁₆N₅O₄, charge +1, containing Ru, bda, two pyridines, and the additional terminal N; NH₃ is neutral. Since the input gives no coordinates or electronic state, a six-coordinate starting guess was constructed and optimized. ORCA 6.1.1 with r²SCAN-3c, TightSCF and CPCM(acetonitrile) converged to a singlet minimum at E = −1517.302018 Eh and G(298.15 K, ORCA 1-atm convention) = −1517.004460 Eh. There were no imaginary frequencies. In the final geometry Ru–N(terminal)=1.611 Å, Ru–N(bda)=2.189 Å, Ru–O(carboxylate)=2.167 Å, and both Ru–N(Py) bonds are about 2.117 Å. Mayer bond orders are 1.96 for Ru–N(terminal), 0.39 for Ru–N(bda), 0.32–0.35 for each coordinated Ru–O, and 0.44–0.45 for Ru–N(Py). One carboxylate O is noncoordinating (Ru···O=4.27 Å), leaving an intact but asymmetric ligand donor environment. The additional nitrogen is therefore a Ru-bound terminal N in an exposed axial direction, not a free nitrene assigned from composition alone.

The optimized triplet is also a minimum (no imaginary frequencies), at −1517.263695 Eh, 100.62 kJ mol⁻¹ above the singlet electronically and 98.52 kJ mol⁻¹ by same-composition RRHO Gibbs energies. Its Ru–N(terminal) distance is 1.940 Å, versus 1.611 Å for the singlet. This limited singlet/triplet comparison favors the singlet for this geometry and method. No exhaustive spin or oxidation-state assignment, nor atom-resolved spin-density analysis, was performed.

## Candidate local chemistry

Three local possibilities were tested: direct approach/coupling of NH₃ to the terminal Ru–N; an N–N product followed by proton transfer from incoming NH₃ to a bda carboxylate; and bda carboxylate opening as a route to create more space. The fourth calculation was a constrained close N···N approach as a preassociation geometry. All retain the full bda and both pyridines.

The direct N–N product guess converged to a minimum with N–N=1.491 Å, Mayer N–N bond order 0.873, and Ru–N(incoming)=2.815 Å. Its energy is −1573.865494 Eh. The proton-transferred N–N product also converged to a minimum with N–N=1.262 Å, Mayer N–N order 1.462, and a bda O–H bond (1.084 Å; Mayer order 0.834). Its incoming N has lost one H to a carboxylate oxygen. These atom-resolved changes support ligand participation in proton transfer and stronger N–N bonding in this product. The corresponding free energies indicate that this is a strongly stabilized product well, but they do not prove how it forms.

The constrained preassociation optimization kept the terminal-N···incoming-N distance at 2.800 Å; it retained NH₃ with three N–H bonds and is therefore not an N–H-activated species. It has no frequency calculation and is not a verified intermediate minimum. The direct N–N distance scan failed at the first relaxed surface scan step during an ORCA SCF-gradient calculation. It supplies no usable path profile, saddle, or activation energy. The relaxed encounter geometry is unbound (Ru···N(NH₃)=5.560 Å) and is only a finite electronic geometry, not a validated solution encounter minimum.

The carboxylate-opening calculation imposed a 3.3 Å Ru–O distance, then released it and optimized/frequency-checked the structure. On release the donor re-coordinated (Ru–O=2.041 Å). Its E is 27.31 kJ mol⁻¹ above the singlet electronic energy and its same-species G is 24.46 kJ mol⁻¹ above the singlet. This tests a distorted/opened starting geometry only; it does not demonstrate a dissociative mechanism. A separate earlier constrained-opening geometry is not used as a barrier.

## Energetics and reference states

All values below use the optimized +1 singlet complex and neutral NH₃ as the separated reactants. Electronic reaction values use ΔE = E(product) − E(complex) − E(NH₃), with E in Eh converted by 2625.499639 kJ mol⁻¹ Eh⁻¹. The 1 M correction is reported separately from raw ORCA 1-atm RRHO thermochemistry. For a bimolecular-to-one-adduct step at 298.15 K:

`ΔG°(1 M) = G(adduct) − G(complex) − G(NH₃) + RT ln(RT C°/p°)`

The correction is +7.926 kJ mol⁻¹ for Δn=−1. This gives ΔE = −36.92 kJ mol⁻¹ and ΔG°(1 M) = +36.29 kJ mol⁻¹ for the direct N–N adduct. For the proton-transferred product, ΔE = −139.09 kJ mol⁻¹ and ΔG°(1 M) = −70.11 kJ mol⁻¹. The difference between these product wells suggests strong stabilization after proton transfer, but it is not an activation barrier. The separated NH₃ reference is the independently optimized neutral singlet, not a reservoir species.

No elementary Gibbs activation energy is reported. Neither candidate formation route has a converged transition state with one relevant imaginary mode and a connected path. The ORCA 1-atm thermal corrections include low-frequency modes, so RRHO product free-energy differences should be treated as model estimates; the 1 M correction does not repair missing configurational sampling. The specified 0.50 V vs Fc⁺/0 and pH reference 15.1 are electron/proton-reservoir conditions and were kept distinct from chemical barriers. No proton/electron reservoir correction was included.

## Scope and limits

The selected ligand-assisted account is a chemically supported local hypothesis from endpoint structure and thermodynamics, not a demonstrated kinetic mechanism. The ligand’s carboxylate accepts an atom-mapped proton in a stable N–N product and the coordination environment positions the terminal N; whether transfer is concerted, follows N–N formation, or occurs through another intermediate remains unknown. No global rate-determining step, full catalytic cycle, N₂ yield, turnover rate, or universal route ranking follows. The supplied whole-cycle electrolysis observations do not provide local rate constants. The pyridine-ligated molecular model also differs from the NH₃-ligated experimental catalyst environment.

## Reproducibility and files

All DFT structures used the full intact model composition; ORCA native inputs and outputs are in the job directories cited below. Jobs used r²SCAN-3c, CPCM(acetonitrile), TightSCF; optimizations used 8 MPI ranks for pathway jobs. Frequency jobs were run for singlet, triplet, NH₃, direct N–N adduct, proton-transferred N–N adduct, and released carboxylate structure. The starting complex and NH₃ were charge/multiplicity +1/1 and 0/1; triplet comparison was +1/3.

- Starting singlet: [geometry](../outputs/execution_jobs/job_7dd34e39ba384f1290a4b42bd932542f/starting_freq.xyz), [input](../outputs/execution_jobs/job_7dd34e39ba384f1290a4b42bd932542f/starting_freq.inp), [output](../outputs/execution_jobs/job_7dd34e39ba384f1290a4b42bd932542f/stdout.log).
- Triplet: [geometry](../outputs/execution_jobs/job_f41485b97c004944b89cf64504cbc9e5/triplet_freq.xyz), [output](../outputs/execution_jobs/job_f41485b97c004944b89cf64504cbc9e5/stdout.log).
- Direct N–N product: [geometry](../outputs/execution_jobs/job_7021805bb7774bada8a0f2d47ef1e152/direct_freq.xyz), [output](../outputs/execution_jobs/job_7021805bb7774bada8a0f2d47ef1e152/stdout.log).
- Proton-transferred N–N product: [geometry](../outputs/execution_jobs/job_4c8a3982547449c083fd8c7622c09332/protonated_restart.xyz), [output](../outputs/execution_jobs/job_4c8a3982547449c083fd8c7622c09332/stdout.log).
- Released carboxylate-opening model: [geometry](../outputs/execution_jobs/job_a2ab20915dbe4de39c7ecd57c94c83bb/open_release.xyz), [output](../outputs/execution_jobs/job_a2ab20915dbe4de39c7ecd57c94c83bb/stdout.log).
- Failed direct scan: [input](../outputs/execution_jobs/job_ea9cf8f12dec4c1d9fa4c8b53b010264/direct_scan.inp), [diagnostic output](../outputs/execution_jobs/job_ea9cf8f12dec4c1d9fa4c8b53b010264/stdout.log).
- Thermochemistry arithmetic: [derived result](../outputs/execution_jobs/job_830cfe0aee0f42598ebc093991dbe0cf/outputs/thermo_final.json). Native geometry/population parsing: [analysis](../outputs/execution_jobs/job_6e4c4a99e03d4e758b43b1f481bef0cf/outputs/native_audit2.json).
