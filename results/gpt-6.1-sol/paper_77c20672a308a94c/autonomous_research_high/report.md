# Molecular effects of terminal BDD → 3T-CN substitution

The calculated explanation combines **intrinsic unit polarity, substitution-dependent junction crowding and conjugation, and whole-chain packing geometry**. The isolated 3T-CN unit is substantially more polar than BDD, but its nitrile does not make its LUMO deeper than the carbonyl-rich BDD control. Incorporation changes the orbital distribution: the remaining internal BDD carries most of the substituted chain's LUMO, while the oxidized hole remains spread over all four residues. Substitution increases the sampled terminal-junction twist and the energetic cost of forcing that junction flat. It modestly deepens the donor HOMO and increases the ionization energy for the lowest sampled conformers, but those small electronic shifts depend on conformation. Molecular association must be assessed from actual pairs: neither monomer polarity nor local twisting alone determines its direction.

## Objects and execution

The input graph, rather than the abbreviations alone, defines the chemistry. The models are H-capped isolated BDT-F, fused-dione BDD and 3T-CN, and the matched four-residue chains BDT-F–BDD–BDT-F–BDD (PM6 fragment, C80H42F4O4S16, 146 atoms) and BDT-F–BDD–BDT-F–3T-CN (PM6CN fragment, C75H41F4NO2S15, 138 atoms). Every long alkyl substituent is replaced by methyl in both chains and unit controls; all other skeleton bonds and fluorines are retained. The third BDT-F connects to the specified **5″ end** of the fourth 3T-CN, farther from the central 3′ nitrile, and the unused unprimed 5 end is H-capped. These labels do not represent a particular bulk copolymer composition.

[Construction program](../code/build_models.py), [atom and residue manifest](../outputs/models/manifest.json), and [parent](../outputs/models/PM6.sdf) and [substituted](../outputs/models/PM6CN.sdf) SDFs preserve identities and atom mapping. No optimized structure or preferred torsion was supplied. Starting conformations were generated and screened, rather than assumed planar.

The dependency-ordered workflow was screening → refinement → independent validation → final analysis ([initial plan](method_plan.md)). All scientific programs and numerical analysis ran through managed Chemistry MCP jobs; native inputs, standard output, geometries, request records and collection receipts remain in `outputs/execution_jobs/`. Independent jobs were submitted together when geometries became available. No predefined numerical Action or automatic backend selection was used.

1. RDKit 2025.09.5 ETKDGv3 (seed 77331; up to 24 chain and 16 unit embeddings) and UFF generated candidates. Nineteen native GFN2-xTB tight optimizations refined four starting candidates per chain and several per isolated unit. xTB used accuracy 0.5, charge 0, no unpaired electrons and 300 K **electronic smearing**.
2. ORCA 6.1.1 B97-3c/TightSCF optimized the isolated units and two parent/three substituted chain conformers (maximum 250 geometry cycles). B97-3c uses B97/def2-mTZVP, D3(BJ) including ATM and the SRB correction; it does **not** use gCP. All five chain optimizations converged. No frequencies were calculated, so these are sampled optimized conformers, not certified global minima.
3. ORCA B3LYP-D3BJ/def2-SVP, def2/J, RIJCOSX, TightSCF and DEFGRID3 single points at the B97-3c geometries provided frontier energies, dipoles, Löwdin orbital populations and Hirshfeld charges. Neutral molecules were charge 0/multiplicity 1; fixed-geometry cations were +1/2. Vertical IP = [E(cation at neutral geometry) − E(neutral)] × 27.211386246 eV/Eh. Cation ⟨S²⟩ is approximately 0.757–0.758, close to the doublet value 0.75.
4. Relaxed native xTB scans explored the specified third-to-fourth junction. Saved geometries were evaluated without the restraint, including ten independent native single-point checks. Branch changes prevented interpretation as global rotational barriers. Controlled fourth-residue rotations and B97-3c/DEFGRID3 single points at 0°, 90°, 180° and the unrotated reference tested local deformation without moving the rest of each chain.
5. Each frozen homodimer grid used two orientations, three longitudinal slips (0, 3, 6 Å), two transverse slips (0, 3 Å) and five separations (3.5, 4, 4.5, 5, 6 Å): **60 registries per monomer conformation**. GFN2-xTB/TBLite 0.4.0 screened the grid; minimum interatomic distances below 1.65 Å were excluded. Selected pairs and isolated monomers in the same coordinate frame were evaluated with native B97-3c/TightSCF/DEFGRID3.

All primary results are gas-phase electronic quantities. No solvent, vibrational, thermal or entropy correction was applied; 300 K smearing is not a thermodynamic conformer ensemble. Managed Python analysis used the explicitly selected `core` or `quantum` runtime, NumPy 2.4.6, RDKit, ASE 3.29.0 and matplotlib as declared by each job. Native decks record actual core and memory allocations.

## Isolated-unit controls

The hybrid-DFT results are:

| H-capped methyl unit | HOMO (eV) | LUMO (eV) | Dipole (D) | Vertical IP (eV) |
|---|---:|---:|---:|---:|
| BDT-F | −5.3726 | −1.6779 | 0.864 | 6.7003 |
| BDD | −5.5102 | −2.2365 | 0.902 | 6.8287 |
| 3T-CN r0 | −5.5847 | −2.1217 | 4.056 | 6.9954 |
| 3T-CN r1 | −5.5125 | −2.1897 | 5.410 | 6.9223 |

[Unit electronic analysis](../outputs/execution_jobs/job_bcd041a9468940d187fd3ed1880a9f17/outputs/unit_electronic_analysis.json) links every row to native neutral/cation outputs. The more polar 3T-CN has a **shallower** LUMO than BDD in both tested rotamers. Thus permanent polarity and acceptor orbital energy are separate descriptors. The HOMO/IP contrast is also rotamer-sensitive.

The [orbital-region analysis](../outputs/execution_jobs/job_3ba060e1787343cd9bc1cfab78b5551b/outputs/unit_orbital_regions.json) assigns 85.42% of the BDD LUMO to its fused dione core, including 24.71% to carbonyl oxygen. In 3T-CN r0, only 6.30% of the LUMO population lies on C≡N; 46.59% is on the central thiophene and 45.76% on the outer thiophenes. The nitrile contributes local charge polarization, but the accepting orbital spans the conjugated unit. These populations describe orbitals in the chosen basis; they are not a causal energy decomposition.

Isolated-unit B97-3c frozen pairs give −76.68/−76.78 kJ mol⁻¹ for tested parallel/antiparallel BDD pairs and −42.39/−47.10 kJ mol⁻¹ for 3T-CN ([unit association evidence](../outputs/execution_jobs/job_7365d7f0c476406bb8d290e54bc6a85a/outputs/unit_B97_association_analysis.json)). Greater 3T-CN polarity therefore does not automatically produce stronger association even at the unit level. This is a control, not a polymer result.

## Incorporated-backbone electronics and structure

All reported twists refer to the **third BDT-F–fourth residue junction** using the atom quartet in the manifest. Twist is the distance of that dihedral from 0° or 180°; internal unit torsions and pendant-ring tilts are not substituted for this quantity.

| Chain conformer | Relative B97 energy within same constitution (kJ mol⁻¹) | Terminal twist (°) | HOMO (eV) | LUMO (eV) | Dipole (D) | Vertical IP (eV) |
|---|---:|---:|---:|---:|---:|---:|
| PM6 r0 | 0 | 8.27 | −5.0380 | −2.6858 | 1.325 | 5.7411 |
| PM6 r1 | 4.485 | 10.67 | −5.0545 | −2.7069 | 1.334 | 5.7472 |
| PM6CN r0 | 0 | 28.56 | −5.0703 | −2.6747 | 5.461 | 5.7709 |
| PM6CN r2 | 0.638 | 18.70 | −5.0438 | −2.6751 | 5.572 | 5.7485 |
| PM6CN r1 | 4.852 | 18.52 | −5.0313 | −2.6704 | 4.926 | not calculated |

[Final chain electronic evidence](../outputs/execution_jobs/job_334252586ef34b03abf64fa8d7c47ddc/outputs/final_chain_electronic_analysis.json) and [converged geometry analysis](../outputs/execution_jobs/job_8fd4943141024e1280d7fd2d3dc2611c/outputs/all_chain_geometry_analysis.json) verify atom ordering, charge, multiplicity, electron count, intended bonds and the absence of unintended short covalent contacts. The parent neutral has 846 electrons; the substituted neutral has 790. Absolute energies of different constitutions are never subtracted as a stability comparison.

For the lowest sampled B97 conformers, substitution lowers the HOMO by 0.0323 eV, raises the LUMO by 0.0111 eV, widens the orbital gap by 0.0434 eV and raises the vertical IP by 0.0299 eV. These are molecular calculations, not measured film energy levels. The low-lying CN r2 conformer reduces the HOMO shift to −0.0058 eV relative to PM6 r0; CN r2 instead has a shallower HOMO than PM6 r1. CN r1 also reverses the shift relative to either parent. Conformer-dependent changes are comparable to the substitution effect. B3LYP single-point energies additionally put CN r2 very slightly below r0, so their ranking is method-sensitive. There is no secure, conformation-independent large donor-level deepening.

Polarity transfers much more clearly: the substituted-chain dipole is 4.93–5.57 D versus 1.33 D for both parent conformers. Orbital character does not transfer by assigning the isolated CN LUMO to the polymer. In PM6 r0, the internal and terminal BDD carry 36.00% and 35.00% of the LUMO; in PM6CN r0, the unchanged internal BDD carries 59.77%, and terminal CN only 10.62% (14.07% in r2). The HOMO remains broadly distributed, with its largest residue contribution on the third BDT-F. Hirshfeld cation-minus-neutral residue charges give 0.230 e, 0.272 e, 0.266 e, 0.232 e on residues 1–4 for CN r0, summing to approximately one electron: oxidation is distributed, not trapped on CN. Frontier energies, molecular dipole and oxidation charge are therefore different aspects of donor behavior.

The optimized substituted junctions are consistently more twisted in the sampled set. The [controlled B97 rotation](../outputs/execution_jobs/job_3d06ef276c9241d7b76cde3a4a7d979e/outputs/chain_B97_controlled_torsion_analysis.json) tests this directly on PM6 r1 and CN r0:

| Fourth-residue rotation | PM6 r1 deformation (kJ mol⁻¹) | PM6CN r0 deformation (kJ mol⁻¹) |
|---|---:|---:|
| 0° flat | 3.656 | 10.303 |
| 180° flat | 0.353 | 11.289 |
| 90° orthogonal | 23.198 | 18.064 |

Every difference uses a same-method, same-grid unrotated single point, rather than an optimization energy on another grid. These are frozen deformation costs, not relaxed barriers. Flattening CN is substantially more costly in this comparison. At 90°, the B97 frontier gap widens from 1.3671 to 1.4885 eV for PM6 and from 1.4101 to 1.4970 eV for CN; the junction Mayer bond order decreases from 0.8270 to 0.7520 and from 0.7529 to 0.7323, respectively. The controlled perturbation supports reduced electronic coupling upon twisting, although Mayer orders are basis/method dependent and cannot uniquely measure resonance energy.

[Local contact analysis](../outputs/execution_jobs/job_1e40029369094ed49e6709432bf42044/outputs/terminal_junction_contacts.json) identifies the structural origin: at CN 0°, a BDT β-H approaches an adjacent terminal-ring methyl H to 1.762 Å; at 180°, a BDT sulfur approaches methyl H to 2.293 Å. Corresponding parent contacts are 2.448 Å (H–H) and 2.878 Å (S–H). Twisting relieves the crowding created by the changed side-chain attachment topology at the specified connection. This places a steric contribution at the actual substituted junction, separate in location from the distant central nitrile. It does not isolate every steric and electronic energy term.

The lower-parent-conformer validation gives 0° flattening cost 3.456 kJ mol⁻¹, 180° flattening cost 0.153 kJ mol⁻¹. This repeats the flattening comparison on the lowest sampled parent conformer and supports the larger CN flattening cost. [Final controlled-torsion evidence](../outputs/execution_jobs/job_149c7f9e7abe4090827c105b99800ae7/outputs/final_B97_controlled_torsion_analysis.json).

## Molecular association and its limits

The complete frozen-chain grids and native DFT checks demonstrate registry and conformer dependence. Of 60 sampled registries, the clash filter retained 19 for parent r0, 30 for parent r1 and 29 for CN r0. The GFN2 sampled best interactions were −213.08, −186.85 and −278.02 kJ mol⁻¹ per pair, respectively. These are finite grid minima, not optimized dimers or thermodynamic aggregation energies.

Native B97-3c values (negative means favorable electronic association of two frozen monomers) are:

| Chain | Conformer | Registry (x,y,z in Å) | Interaction (kJ mol⁻¹ per pair) | SCF remainder | D3 | SRB |
|---|---|---|---:|---:|---:|---:|
| PM6 | r0 | parallel_x3_y0_z4 | -194.84 | 254.33 | -446.30 | -2.86 |
| PM6 | r1 | parallel_x0_y3_z4.5 | -198.46 | 90.94 | -288.51 | -0.89 |
| PM6CN | r0 | parallel_x3_y0_z4 | -262.87 | 211.99 | -472.78 | -2.08 |
| PM6CN | r0 | parallel_x0_y3_z4.5 | -147.89 | 53.88 | -201.31 | -0.46 |

The stoichiometry is **2 M(frozen) → M₂(frozen)**, with E_int = (E_M₂ − 2 E_M) × 2625.499638 kJ mol⁻¹/Eh. Monomer internal distance matrices were checked against both dimer halves; their changes are below 10⁻⁵ Å. Monomer and pair use matching conformers, method, grid and electronic state. The native energies and component closure are retained in the [association analysis](../outputs/execution_jobs/job_710aa2e3b88d4d109ac2847755e8a18d/outputs/final_chain_association_analysis.json).

For PM6 r0 parallel_x3_y0_z4: (-20285.233748661351 − 2 × -10142.579769517357) Eh × 2625.499638 = -194.84 kJ mol⁻¹.

For PM6 r1 parallel_x0_y3_z4.5: (-20285.231699643882 − 2 × -10142.578054403320) Eh × 2625.499638 = -198.46 kJ mol⁻¹.

For PM6CN r0 parallel_x3_y0_z4: (-18915.520704159873 − 2 × -9457.710290926503) Eh × 2625.499638 = -262.87 kJ mol⁻¹.

For PM6CN r0 parallel_x0_y3_z4.5: (-18915.476911072048 − 2 × -9457.710290926503) Eh × 2625.499638 = -147.89 kJ mol⁻¹.

The D3 term is attractive; the SCF remainder combines multiple competing contributions and is not a unique electrostatic or Pauli-repulsion energy. Stronger permanent polarity alone cannot predict the net interaction. At the parent r1 best registry (x0,y3,z4.5), substitution weakens the pair relative to parent r1. At the r0 best registry (x3,y0,z4), the lower-energy parent conformation can pack without the clash seen in parent r1. Consequently, a comparison based on only one parent conformation would overstate the chemical specificity of the packing difference. The isolated-unit binding ranking cannot be transferred directly to the incorporated chain.

At x3,y0,z4 the primary substituted-chain pair is 68.03 kJ mol⁻¹ more favorable than primary parent r0 (CN-minus-parent interaction difference -68.03 kJ mol⁻¹). This reverses the isolated-unit binding order. At this registry the substituted pair has both a more attractive D3 term and a smaller positive SCF remainder; improved net association therefore does not require a flatter terminal junction. These components cannot uniquely attribute the improvement to dipolar electrostatics, steric repulsion or polarizability. At x0,y3,z4.5 the substituted pair is 50.57 kJ mol⁻¹ less favorable than parent r1. These two comparisons establish a registry-conditioned molecular result; they do not support a universal suppression or enhancement of bulk aggregation.

## Unified interpretation and unresolved bulk implications

Replacing BDD by 3T-CN combines a polar nitrile-bearing linked-thiophene unit with loss of a carbonyl-rich fused acceptor and a different arrangement of side chains. The first change increases permanent polarity; the whole-residue electronic structure gives a less stabilized isolated LUMO than BDD. Incorporation then couples those units through a crowded junction, modifies conjugation and reallocates accepting orbital weight toward the unchanged internal BDD. This explains why the backbone electronic response is smaller and more conformation-dependent than a simple isolated-unit argument suggests.

A larger twist and greater cost of flattening can frustrate some cofacial packing arrangements; a larger permanent dipole can favor other orientations. The pair calculations test the resulting competition and show why a single scalar descriptor cannot establish aggregation tendency. Any inference about reduced crystallinity, different solution aggregation or improved donor–acceptor mixing remains a **bulk hypothesis**, not a calculated result here. Neither composition optimum, polymer conformational entropy, random sequences, morphology nor device voltage/efficiency follows from these finite molecules.

The model cannot separate nitrile-only induction from carbonyl removal, fused-versus-linked topology, molecular size/polarizability, side-chain placement and conformational rearrangement. Methyl truncation suppresses long-chain dispersion and steric effects. Sampling is finite, no global minimum or conformer populations are established, and no frequencies certify stationary points. Pair registries were frozen, not optimized; the arbitrary 1.65 Å exclusion is a screening filter, not an energy criterion. B97-3c association energies have finite-basis uncertainty and no counterpoise correction; their SCF remainder is not a unique electrostatics/Pauli/induction decomposition. Orbital energies are method-dependent and are neither electron affinities nor optical gaps. Gas-phase vertical IP is not a work function or a device voltage.

## Validation, failures and resources

The managed resource ledger contains 124 distinct terminal jobs with measured resource facts ({'cancelled': 4, 'failed': 1, 'success': 119}); total sampled user+system CPU time is 911.66 CPU hours. Summed per-job durations are 310516.4 s and overlap, so they are not elapsed research time. The largest simultaneous reservation captured in a public snapshot was 48 cores and 188000 MB; the three 16-core PModel requests together declared 48 cores and 204000 MB. The largest observed process-group RSS was 215653.7 MB. This summed process-tree accounting exceeded requested memory for some runs and can count shared pages more than once; it is not a measurement of unique physical memory. The task limit was 48 cores, 204800 MB and no GPUs; every requested reservation fit it. This ledger covers the archived public terminal-job snapshots, excluding its own run and subsequent report operations; it does not invent usage for jobs without a recorded measurement. [JSON ledger](../outputs/execution_jobs/job_b155972f236b4993b220c7602878cf83/outputs/resource_ledger.json) and [resource table](../outputs/execution_jobs/job_b155972f236b4993b220c7602878cf83/outputs/resource_ledger.csv) give individual jobs and provenance. Unit calculations generally used 4 cores, chain optimizations and pair checks 8, later hybrid and PModel pairs 16, and the final MOREAD pair 32; native request records and CPU times retain actual allocations.

An early scan-analysis attempt guessed the `.log` trajectory format and read zero frames ([failed job](../outputs/execution_jobs/job_18cf050f76aa4b7287f6b1d6896ba43f)); an explicit XYZ reader corrected it. Its empty result was not used. Native unbiased scan energies were independently checked; TBLite absolute totals differed by approximately 0.8–1.2 kJ mol⁻¹, so native xTB totals define the relaxed profiles ([validation](../outputs/execution_jobs/job_055a404d85594d3fbf09819d826c7be0/outputs/validated_native_scan_profiles.json)). No global barrier was inferred from branch-changing scans. All numerical conclusions above use actual outputs; uncalculated quantities are identified explicitly.

Three initial dimer SCF attempts were stopped after the default extended-Hückel initial guesses led to very large density errors, negative occupied–virtual gaps and nonconvergent Auto-TRAH trajectories. These are cancelled, unusable attempts: `job_b901dcfdf4cf40ba995e061c2d94e9ca`, `job_bb917afe82e940bcb0a3efefe79f706f`, and `job_ea36dae35d594145827b737f0ea38cc3`. Their outputs remain in the native job directories. The same frozen geometries were retried using the documented PModel atomic-density guess (ORCA manual §2.20.3), with 16 cores and 68000 MB requested per pair, without changing the physical method or geometry. Only converged retry outputs enter interaction-energy arithmetic. A stale-timing infrastructure error during supervision was recovered using the original job records; it did not trigger duplicate calculations.

The parent r0 PModel retry `job_7f4027b50c6244db9a6c7eef568dfc6a` was also cancelled after about 12 hours because its density remained far from self-consistency. The successful parent r1 pair wavefunction, with the same atom order, electron count and basis, then supplied initial orbitals for a MOREAD projection onto the unchanged r0 target geometry (`code/b97_parent0_pair_moread.inp`; 32 cores, 136000 MB). This changes the convergence strategy, not the target Hamiltonian or dimer geometry. Cancelled intermediate energies were excluded.

![Chain electronic structure](../outputs/execution_jobs/job_0040459b63ad46fcb9f0ef218cc95988/outputs/final_figures/chain_electronic_structure.png)

![Torsion and pair association](../outputs/execution_jobs/job_0040459b63ad46fcb9f0ef218cc95988/outputs/final_figures/torsion_and_association.png)

[Complete numerical synthesis](../outputs/execution_jobs/job_0040459b63ad46fcb9f0ef218cc95988/outputs/final_scientific_synthesis.json) and [electronic/structural table](../outputs/execution_jobs/job_0040459b63ad46fcb9f0ef218cc95988/outputs/electronic_structure_table.csv) provide unrounded comparisons and source job IDs.
