# C_A hydrogenation of phenyl(trimethylsilyl)methanone

## Direct answer

C_A is a neutral S,S cyclopentadienone–iron tricarbonyl precatalyst. Under the stated C_A conditions (2 mol %, trimethylamine N-oxide 4 mol %, toluene 0.3 mL, H2 30 atm, 80 °C, 12 h), PI4 reports 87% alcohol yield and 86:14 er. The calculations support a conditional singlet cycle in which N-oxide can remove CO, H2 binds at the open Fe site, and metal–ligand cooperation produces an Fe–H/ligand–OH pair. Hydride transfer to the acylsilane carbonyl carbon and proton transfer to oxygen then give the silyl alcohol, after which product release and H2 re-entry regenerate the donor.

The explicit product structures are **(S)-phenyl(trimethylsilyl)methanol**, `C[Si](C)(C)[C@H](O)c1ccccc1`, and **(R)-phenyl(trimethylsilyl)methanol**, `C[Si](C)(C)[C@@H](O)c1ccccc1`. RDKit CIP assigns these structures S and R, respectively. A favored absolute configuration is **not established by the completed calculations**: no pair of enantiodetermining transition structures with validated frequencies and connectivity was obtained. The measured 86:14 er remains the experimental observation.

## Computational evidence

The full C_A graph was generated from PI3, including the directly bonded acylsilane C(O)–SiMe3 substrate, fused six-membered cyclopentadienone ring, two S pyrrolidine centers, and 4-phenylphenyl sulfonyl groups. Eight neutral singlet GFN2-xTB/ALPB(toluene) models were screened; the three lowest had relative energies 0.000, 0.051 and 0.986 kcal mol−1. Evidence is in `outputs/execution_jobs/job_860c0373bade41fbb282108f5e9a8f9a/outputs/screen_summary.json` and `outputs/execution_jobs/job_282d35b4d6ea4d1caaf28564e008ea0d/outputs/model_manifest.json`.

ORCA 6.1.1 r2SCAN-3c/TightSCF/SMD(toluene), charge 0, multiplicity 1 or 3, was used for refinements. The lowest two optimized precatalyst faces were −4471.763732 and −4471.761993 Eh, a 1.091 kcal mol−1 single-conformer electronic difference. The singlet dicarbonyl was −4358.390933 Eh. A separate Fe–H/ligand–OH model was −4359.598978 Eh; Fe–H = 1.494 Å, ligand O–H = 0.981 Å and ligand C–O = 1.348 Å. The intact H2 adduct was −4359.591496 Eh with H–H = 0.837 Å and Fe–H distances 1.641 and 1.642 Å. The H2 adduct has no parsed imaginary frequency. The hydride frequency job has one very small −3.91 cm−1 mode, so its thermochemistry is provisional; it is not a transition-state assignment.

The constrained H2-cleavage optimization converged normally at −4359.539911 Eh with H–H fixed at 1.050 Å, Fe–H = 1.652 and 2.038 Å, and O–H = 1.400 Å. This is a constrained intermediate-like geometry, not a saddle point. The free transfer optimizations were stopped after very long runtimes; one earlier crowded approach failed in ORCA LEANSCF. No transfer transition structure has a validated one-imaginary-frequency/connectivity record.

Balanced component arithmetic from independently optimized small molecules gives:

`ΔEhyd = E(alcohol_S) − E(substrate) − E(H2) = −22.36 kcal mol−1`.

At 353.15 K, the frequency calculations give `ΔG(1 atm) = −5.20 kcal mol−1`; a formal all-solute 1 M correction gives −7.56 kcal mol−1. The formal H2 chemical-potential change from 1 to 30 atm is `RT ln(30) = 2.39 kcal mol−1` at 353.15 K; this does not model dissolved H2 fugacity in toluene. Full arithmetic is in `outputs/execution_jobs/job_b901fc18cbad4e32a5572ef97174a6e5/outputs/reference_comparisons.json`.

Free reference components give CO + NMO → CO2 + trimethylamine as −78.99 kcal mol−1 electronic and the balanced NMO-assisted activation expression as −26.55 kcal mol−1. Unassisted dicarbonyl CO dissociation is +52.44 kcal mol−1 electronic. Hydride formation from dicarbonyl + H2 is −24.54 kcal mol−1 electronic; intact H2-adduct formation is −19.84 kcal mol−1. These comparisons support NMO-enabled activation and a favorable singlet hydride/proton donor, but **they do not identify a kinetic bottleneck**. Without local barriers and rate data, turnover could be controlled by CO loss, substrate binding/transfer, product release, or another step.

A triplet dicarbonyl optimization gives ⟨S²⟩ = 2.0288 and −4358.379800 Eh, but the frequency job reports −10.97 cm−1 and the optimization was not converged. Therefore the triplet result is evidence only that a triplet calculation was attempted and had near-triplet spin character; it is not a spin population, crossing rate or thermochemical population comparison.

## Catalyst organization and stereochemical interpretation

The S,S pyrrolidine/sulfonamide arms organize a chiral pocket around the open Fe site. The fused ring constrains both arms, and the biphenyl groups provide a bulky π/dispersion boundary. This organization can make one acylsilane orientation align C=O with Fe–H and O with the ligand proton while placing phenyl and SiMe3 into different steric environments. That is a chemically reasonable origin for the observed finite er. The calculations do not determine which orientation has the lower enantiodetermining barrier, so assigning S as favored would be speculation.

## Limits and reproducibility

Substrate, (S)-alcohol, H2, CO, NMO, trimethylamine and CO2 were optimized/frequency checked normally; product structures and CIP assignments are in `outputs/execution_jobs/job_ef908220c88a48a49e32d479f9198304/outputs/product_structures.json`. Native job logs and collections are retained under `outputs/execution_jobs/`. The dependency plan is `research/plan.md`; recovery and cancelled-job records are in `research/progress.md`. Software versions were ORCA 6.1.1, xTB 6.7.1, RDKit 2025.09.5 and NumPy 2.4.6.
