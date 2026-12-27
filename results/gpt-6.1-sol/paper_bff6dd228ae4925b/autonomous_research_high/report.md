# Internal charge separation in the corrected C_P and C_T cages

Both intact cis cages are structurally accommodated in the optimized GFN2-xTB/ALPB(acetonitrile) models. Both F-dominated and Pd-associated electron destinations give negative conditional photoinduced-transfer energies after donor excitation. T*→F is more downhill in the supplied mixed-data model; a unique physical Pd-channel ordering is not established by these calculations. Thermodynamic plausibility and structural accommodation are separate results, and neither determines kinetics.

All quoted energies are eV per one-electron transfer event. The final models use the exact **2,7-substituted F** graph. Earlier calculations on an incorrectly encoded 3,6-F isomer were withdrawn and excluded, including their old reports and figures.

## Physical inputs and the common definition

These are supplied independent experimental/digitized inputs from `data/system.json`, not calculated cage charge-separated energies. No experimental temperature, bibliographic source or extra solvent correction was supplied.

| Cage | Eox / V vs Fc | F Ered / V vs Fc | CV/optical solvent | Donor E00 / eV | E00 input envelope / eV |
|---|---:|---:|---|---:|---|
| C_P | +0.47 | -1.60 | acetonitrile | 2.737 | [2.681, 2.855] |
| C_T | +0.34 | -1.49 | DMSO | 2.880 | [2.869, 2.890] |

P crossing is about 453.0 nm in ACN and T about 430.5 nm in DMSO. P electrochemistry and optics describe the N-hexyl analogue, whereas computed P is N-methyl; T identity matches. Crossings are free-donor absorption/emission intersections, transferred to cage excitation as a model approximation. The optical envelopes quantify digitization/peak normalization sensitivity only. Fc/Fc+ is common, but molecular and solvent differences remain.

The shared balance is **ΔG = Eox − Ered − E00 − EC**, with potentials numerically in V and energies in eV. **EC=+0.04 eV is a positive stabilization and is subtracted**. It is the supplied common approximation for approximately 10 Å separation in ACN, not a result derived from centroid distances. No alternative Coulomb convention is used. Setting EC to zero would raise every channel by 0.04 eV and preserve relative order under a common correction.

## Structural accommodation

Each neutral ditopic ligand bridges both Pd(II) nodes through terminal pyridyl N atoms; like donor ligands occupy adjacent sites and the two F ligands occupy adjacent sites at each PdN4 node. Combined interfragment MMFF packing was followed by unconstrained +4/UHF0 GFN2-xTB/ALPB ACN tight optimization. Every original covalent bond and all eight mapped Pd–N links were checked.

| Cage | Pd···Pd / Å | Pd–N range / Å | donor cis angles / ° | F cis angles / ° |
|---|---:|---|---|---|
| C_P | 14.454 | [1.999, 2.074] | [99.026, 100.966] | [86.640, 85.158] |
| C_T | 15.075 | [2.021, 2.068] | [99.994, 100.344] | [88.990, 85.636] |

P combines a folded phenothiazine core with ethynyl-connected pyridyl arms; its two benzene-plane fold angles are 34.979°, 27.706°. T uses aryl rotation around the triarylamine center and direct fluorene–pyridyl bonds, without ethynyl linkers. Its amine N displacements from the three ipso-carbon plane are 0.059 Å, 0.017 Å. The six amine-linked aryl twists span [33.656, 50.174]°. Rigid fluorenone cores also adjust pyridyl torsions and packing. Full per-ligand twists, N···N spans and contacts are in the structural analysis.

The shortest donor/F heavy-atom contacts are 2.759 Å in C_P and 2.705 Å in C_T. These are spatial evidence of the modeled intramolecular environment, not charge-center separations, couplings or rates. PdN4 geometries are distorted rather than ideal square planes.

![Corrected intact cage geometries](images/cage_structures.png)

This supports accommodation of the specified topology in sampled intact conformations. It does not prove the global cage minimum, a DFT stationary point for C_T, assembly thermodynamics or solution conformational populations. The C_P r2SCAN-3c refinement converged intact; the C_T r2SCAN path developed original C–H distances 3.996 and 1.913 Å and was canceled and excluded. That numerical/model path is not evidence for physical cage decomposition.

## Ground-state donation, acceptance and reduced destinations

Same-medium hybrid single points were run on the validated GFN2 geometries. Lowdin atom populations were summed over donor cores, terminal pyridyl rings, F cores and Pd; both electron-attached-state Lowdin and Hirshfeld spin populations were checked. Printed MO populations are rounded/truncated diagnostics.

| Cage | Functional | donor HOMO / eV | donor fraction in HOMO | LUMO / eV | LUMO F-core fraction | LUMO Pd fraction |
|---|---|---:|---:|---:|---:|---:|
| C_P | PBE0 | -5.7153 | 0.973 | -3.1507 | 0.034 | 0.392 |
| C_P | CAM | -6.6549 | 0.973 | -1.9539 | 0.072 | 0.369 |
| C_T | PBE0 | -5.2916 | 0.992 | -3.0155 | 0.871 | 0.025 |
| C_T | CAM | -6.2130 | 0.991 | -1.8801 | 0.889 | 0.013 |

T has a higher occupied donor orbital with both functionals (T−P HOMO shifts PBE0: 0.424 eV, CAM: 0.442 eV). This is consistent with electron donation from the methoxy-substituted triarylamine/fluorene framework and its lower supplied oxidation potential. P oxidation instead involves the N/S-containing phenothiazine core; folding changes its conjugation and packing. These are chemical interpretations of the localization and same-medium electronic trends; orbital eigenvalues are not calibrated redox potentials.

F provides conjugated carbonyl π acceptance. The low virtuals also contain metal and coordinated-pyridyl character; in C_P mixing is substantial, while C_T has two strongly F-dominated lowest virtuals followed by Pd-associated candidates. Replacing P with T therefore changes both donation and the relative accepting manifolds. The 0.11 V more positive supplied F reduction in C_T is a mixed-medium observation and cannot be assigned entirely to an intrinsic scaffold effect.

The corresponding internal charge-separation pictures are a donor-centered P•+ or T•+ hole paired with either an F-centered radical-anion electron or a reduced Pd–pyridyl accepting region. The latter has a nominal Pd(II)→Pd(I) description, with substantial ligand admixture in the computed states. These are destination assignments; the auxiliary electron-attachment calculations below do not include the donor hole.

Four low attachment candidates per cage/functional were attempted at fixed parent nuclei as **+3 doublets**. A state is called F-dominated when both Lowdin and Hirshfeld F-core spin exceed 0.5 and Pd spin is below 0.4; Pd-associated requires Pd spin above 0.4 and F-core below 0.2. Full populations are retained: these labels permit covalent admixture and do not assert exact atomic oxidation states. **All eight CAM-B3LYP candidates converged**, giving two F-dominated and two Pd-associated states in each cage; this is the complete primary comparison. PBE0 also resolved both C_T destinations and C_P Pd states, but matched C_P F states did not converge despite PMOM seeds, SOSCF without MOM and freeze-and-release attempts. GMF aborted during electronic Hessian initialization, unchanged after increasing MaxCore and total memory. These failures are preserved and excluded; no matched PBE0 C_P F-state energy is fabricated.

| Cage | Functional | selected state | E(+3) / Eh | S² | Pd spin (Lowdin/Hirshfeld) | F-core spin (Lowdin/Hirshfeld) | Pd0/Pd1 spin (Lowdin) |
|---|---|---|---:|---:|---|---|---|
| C_P | CAM | F: CAM_V1 | -5591.469980813 | 0.76557 | 0.001/0.001 | 0.970/0.964 | 0.000/0.001 |
| C_P | CAM | Pd: CAM_V0 | -5591.484519720 | 0.76133 | 0.606/0.595 | 0.003/0.003 | 0.000/0.606 |
| C_T | CAM | F: CAM_V0 | -6494.713879878 | 0.76614 | 0.000/0.000 | 0.978/0.968 | 0.000/0.000 |
| C_T | CAM | Pd: CAM_V2 | -6494.716396006 | 0.76150 | 0.584/0.575 | 0.003/0.003 | 0.000/0.584 |

## Effective Pd reference and four energy balances

For each cage and functional, select the lowest verified F-dominated and Pd-associated candidates and define δA = [E(+3,Pd)−E(+3,F)]×27.211386245988 eV/Eh. Then **Ered,eff(Pd)=Ered,exp(F)−δA** numerically in V, and **ΔG(Pd)=ΔG(F)+δA**. A negative δA means Pd attachment is easier than F attachment in this reference model. The experimental F reduction is never silently reused as a Pd reduction.

This F anchor avoids inventing an absolute electrode potential from a virtual orbital. Differential states share cage, geometry, charge, spin, basis and solvent treatment. It includes electronic relaxation but uses fixed nuclei and separately equilibrated CPCM. It is an effective reduction reference, not an adiabatic reduction free energy or a nonequilibrium vertical spectrum. Actual internal PET creates a donor hole and accepting electron within a **+4 cage**; the auxiliary +3 states do not directly calculate that simultaneous charge-separated state. The supplied Eox, E00 and common EC complete the declared approximate balance.

The supplied experimental reduction is retained as F-associated by definition. Where the calculation puts a Pd-associated fixed-nuclei state below F, this does not reassign the observed CV wave or validate an absolute Pd potential. It exposes model dependence on electronic relaxation, geometry, solvation and redox-state description. Compatibility is conditional on using the differential model as an effective destination comparison.

| Cage | Functional for Pd | δA / eV | effective Pd Ered / V vs Fc |
|---|---|---:|---:|
| C_P | CAM | -0.3956 | -1.2044 |
| C_T | CAM | -0.0685 | -1.4215 |

Within each cage, nominal C_P CAM favors Pd over the other destination by 0.396 eV; C_T CAM favors Pd over the other destination by 0.068 eV. Donor E00, Eox and the common EC cancel in these within-cage differences, so the supplied optical ranges cannot reverse them. A destination-specific omitted correction equal and opposite to δA would erase each preference; these accepting-state corrections are not bounded here. The node-specific variants below can have a different ranking.


| Channel | reduction reference | nominal ΔG / eV | supplied optical envelope / eV |
|---|---|---:|---|
| P*→F | experimental F | -0.707 | [-0.825, -0.651] |
| P*→Pd | CAM effective Pd | -1.103 | [-1.221, -1.047] |
| T*→F | experimental F | -1.090 | [-1.100, -1.079] |
| T*→Pd | CAM effective Pd | -1.158 | [-1.168, -1.147] |

The explicit ligand arithmetic is P*→F: 0.47−(−1.60)−2.737−0.04=−0.707 eV; T*→F: 0.34−(−1.49)−2.880−0.04=−1.090 eV. For every Pd row, add the corresponding δA above to that cage’s ligand value. All nominal and optical-endpoint channels are negative within these references, so both ligand and metal destinations are energetically plausible conditionally.

![Conditional channel energies; optical input envelopes only](images/channel_driving_models.png)

## Relative tendencies and concrete sensitivity

For F, T−P = −0.383 eV, with independent optical endpoint envelope [−0.449, −0.254] eV. Its nominal contributions are oxidation: −0.130 eV, minus reduction: −0.110 eV, minus excitation: −0.143 eV, common Coulomb term: 0.000 eV. The T→F tendency is more downhill throughout the supplied optical ranges. An omitted differential correction ηT−ηP of +0.383 eV cancels the nominal ordering; equality at the optical endpoints requires +0.254 to +0.449 eV. No supplied data bound the solvent/cage/substituent correction below those thresholds.

For Pd, **ΔG(T→Pd)−ΔG(P→Pd)=−0.383+δA,T−δA,P**. The donor advantage can therefore be offset by changes in the metal-versus-ligand reference. Actual calculated comparisons are:

| Functional | T−P Pd ΔG / eV | optical endpoint envelope / eV | additive differential correction to nominal equality / eV |
|---|---:|---|---:|
| CAM | -0.056 | [-0.122, 0.073] | 0.056 |

Nominally, CAM favors T*→Pd by 0.056 eV. CAM permits both orderings over the supplied optical endpoints.


The functional and state/node calculations are discrete tests, not a fitted uncertainty distribution. Different Pd-node destinations are physically distinct channels within the cage; higher candidate energies do not become an error bar on the lowest state. Candidate Pd variants relative to the same selected F state give:

| Cage | functional | Pd target | δA / eV | ΔG(Pd) / eV |
|---|---|---|---:|---:|
| C_P | CAM | CP_CAM_V0 | -0.396 | -1.103 |
| C_P | CAM | CP_CAM_V3 | -0.149 | -0.856 |
| C_T | CAM | CT_CAM_V2 | -0.068 | -1.158 |
| C_T | CAM | CT_CAM_V3 | 0.097 | -0.993 |

Changing C_P nuclei from GFN2 to its valid optimized r2SCAN-3c geometry changes CAM ΔG(Pd) by -0.032 eV. On that r2SCAN geometry, PBE0 resolves F and Pd states and gives -1.003 eV, compared with CAM -1.134 eV. C_T has no accepted DFT geometry analogue, so this is a one-cage sensitivity, not a validated correction for C_T or a matched two-cage PBE0 state comparison.

A separate **PBE0 frozen-orbital reference** uses δA=ε(Pd–pyridyl)−ε(F-core), then the same Ered,eff=Ered,F−δA and shared PET balance. Its F-core representative is a majority-F virtual, and its metal representative has substantial Pd character with little F core, both selected among the four lowest virtuals. This is a Koopmans-like differential attachment approximation before state relaxation, not an absolute redox potential or a converged +3 state energy. It changes both functional and reference convention relative to primary CAM, so it cannot isolate a functional error.

| Cage | F/Pd MO indices (zero based) | F-core fraction in F MO | Pd/F-core fractions in metal MO | frozen δA / eV | effective Pd Ered / V | ΔG(Pd) / eV | optical envelope / eV |
|---|---|---:|---|---:|---:|---:|---|
| C_P | 409/406 | 0.746 | 0.392/0.034 | -0.2805 | -1.3195 | -0.9875 | [-1.1055, -0.9315] |
| C_T | 541/543 | 0.894 | 0.451/0.012 | 0.3405 | -1.8305 | -0.7495 | [-0.7595, -0.7385] |

This actual frozen-reference calculation gives T−P Pd ΔG = 0.238 eV, optical envelope [0.172, 0.367] eV, favoring P. By comparison, converged PBE0 **C_T state energies** give ΔG(T→Pd) = −1.111 eV and δA = −0.021 eV, showing how electronic relaxation changes the frozen orbital comparison. The close primary Pd comparison, optical sign change, node/state variants, geometry response and explicit reference dependence support no unique physical Pd ordering in solution.

For absolute feasibility, adverse omitted additive corrections needed to reach zero are C_P→F 0.707 eV, C_T→F 1.090 eV; the Pd margins are C_P CAM 1.103 eV, C_T CAM 1.158 eV. These are calculated reversal thresholds, not estimates of missing corrections. Negative values survive the supplied optical sensitivity, while compatibility with exact ACN cage excitation/redox free energies remains conditional. No total error bar is invented.

## Reproducibility, exclusions and scope

The dependency-ordered workflow was identity/conformer screening → packed cis preparation → native GFN2 optimization and graph validation → native hybrid parent single points → targeted electron attachments and spin validation → managed reference arithmetic and endpoint sensitivity. Independent native calculations ran concurrently within 48 cores/204800 MiB, usually 12 cores/48000 MiB per final hybrid job. Difficult SCF refinement attempts used 24 cores/96000 MiB; the last failed GMF retry used 16 cores/192000 MiB. r2SCAN refinements used 24 cores/96000 MiB. Native decks, logs, geometries, wavefunctions and analysis programs remain at their original paths in the artifact index.

ORCA 6.1.1: PBE0 and CAM-B3LYP/def2-SVP, def2/J RIJCOSX, Pd 28-electron def2 ECP, TightSCF, DefGrid2, CPCM ACN ε = 36.763. Parents +4 singlets; accepting states +3 doublets. Initial maximum 150 SCF cycles in the matched search; PBE0 seeded refinement maximum 120, PMOM initial reference, DeltaSCFFromGS false and step 0.05. Valid C_P DFT geometry: r2SCAN-3c (def2-mTZVPP/D4/gCP), Opt, TightSCF, CPCM ACN. No vibrational/thermal redox corrections or frequency certification were performed. xTB reported ALPB temperature 298.15 K and electronic smearing 300 K; these do not turn the hybrid electronic differences into 298 K Gibbs energies. Supplied CV/optical temperatures are unknown. All scientific parsing, arithmetic and plots ran as managed programs in the core runtime, using RDKit 2025.09.5, NumPy 2.4.6 and Matplotlib 3.10.9.

Additional unsuccessful PBE0 C_P F-state searches used SOSCF NoDIIS NoTRAH/DoMOM false and freeze-and-release (100 iterations, step 0.1); GMF electronic-Hessian searches used 80 then 60 iterations with increased memory. None supplies a final energy. Managed execution status can be success when the native program reports SCF failure; scientific acceptance here requires normal termination, convergence and verified destination.

The archived terminal-job audit covers 154 jobs including 64 native jobs and excluded/failed attempts. Summed native wall time is 163.04 h (overlapping jobs counted separately), reserved native allocation 3134.2 core·h, and recorded sampled process CPU 2903.2 h. These sums are not elapsed research time. The audit excludes its own run and later reporting jobs.

Key evidence paths (workspace relative):

- Final channel calculation: `outputs/execution_jobs/job_58e7eb95dfa5457da5447861fd492f39/outputs/final_correct_channel_models.json`
- Combined corrected evidence: `outputs/execution_jobs/job_5f2895a89ce14549b58fde101a2ecc9b/outputs/correct_scientific_summary.json`
- C_P geometry sensitivity: `outputs/execution_jobs/job_9ce258e07f354baebbf22c3c40754c44/outputs/CP_r2scan_channels.json`
- Execution resource audit: `outputs/execution_jobs/job_abafe2d9e8664939ae6a1cf21469b42d/outputs/execution_resource_audit.json`
- Full native/analysis artifact list: `report/results.json` → `reproducibility.artifact_index`; job mapping: `code/matched_job_ledger.json`.

Residual limitations are explicit: solvent transfer (DMSO→ACN for C_T), free donor→cage optical transfer, P N-hexyl→N-methyl transfer, finite geometry/electronic searches, fixed-nuclei redox references, basis/functional and solvation approximations, missing donor-hole-dependent relaxation and thermal terms. No solution-wide error bound is available. The computed energy signs and finite-model tendencies do not establish rates, branching fractions, recombination lifetimes or assembly kinetics.
