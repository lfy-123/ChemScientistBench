# Computational route

## 1. System and scope

Use the sulfilimine, THF and the five photocatalyst identities in `data/system.json`. Compare thioxanthone, Ir(dFppy)3, Ir[dF(CF3)ppy]2(dtbbpy)PF6, fac-Ir(ppy)3 and Mes-Acr+ClO4− under their supplied screening conditions. Keep the thioxanthone irradiation/loading change explicit. The target is molecular activation compatibility and explanatory reach for the given yields, not a full photocycle or quantitative yield model.

## 2. Candidate routes and hypotheses

Test triplet–triplet energy-transfer compatibility by comparing the intact sulfilimine's relaxed neutral singlet and triplet states with appropriately defined excited-state donor properties for every named photocatalyst. Construct S0 and T1 of the same C19H13NOS, 35-atom graph. Do not substitute a fragmented nitrene for the intact substrate response.

The primary route below obtains the catalyst properties by calculation and does not require Internet access. Build the following chromophore candidates from the already named identities; every S0/T1 pair must preserve the same composition and charge:

| Catalyst | Molecular model | Charge; S0/T1 multiplicities |
|---|---|---|
| Thioxanthone | Full thioxanthen-9-one, retaining the carbonyl and sulfur bridge | 0; 1/3 |
| Ir(dFppy)3 | Octahedral Ir(III) with three monoanionic C,N-chelating dFppy ligands | 0; 1/3 |
| Ir[dF(CF3)ppy]2(dtbbpy)PF6 | Full Ir(III) cation with two monoanionic C,N chelates and one neutral N,N-chelating dtbbpy; PF6− is a common separated spectator | +1; 1/3 |
| fac-Ir(ppy)3 | Full facial tris(C,N-chelate) Ir(III) complex | 0; 1/3 |
| Mes-Acr+ClO4− | Full 9-mesityl-10-methylacridinium cation; ClO4− is a common separated spectator | +1; 1/3 |

Here ppy is cyclometalated 2-phenylpyridine; dFppy has fluorines at phenyl positions 2 and 4, and dF(CF3)ppy additionally has CF3 at pyridine position 5. Each C,N ligand binds through pyridine N and the available ortho aryl carbon after removal of its C–H hydrogen. dtbbpy is 4,4′-di-tert-butyl-2,2′-bipyridine. Retain all substituents. For Ir(dFppy)3, use a facial arrangement as a declared benchmark starting model; the abbreviated input name alone does not establish a measured fac/mer assignment. Check a different coordination arrangement if that ambiguity materially controls the inference. Mirror-related configurations in this achiral molecular model need not be treated as different experimental outcomes.

Treat the proposed lowest triplet as a state to locate and characterize. Try distinct chemically sensible ligand/metal-localized initial electronic guesses when necessary, and compare the converged intact states. A supplied spin multiplicity does not certify the identity or energy order of the resulting root. Counterion cancellation assumes the same separated-spectator model for both states, not absence of experimental ion pairing.

Investigate whether this molecular comparison can account for the observed productive/trace categories and whether it also supports the ordering or magnitude of yields. Favorable energetic compatibility alone does not prove an exclusive mechanism, transfer rate or yield law.

## 3. Methods and conventions

| Stage | Method and conditions | Basis of the specification |
|---|---|---|
| Substrate geometries/frequencies | PBE0/6-311G(d), IEF-PCM(acetonitrile); restricted neutral S0 and unrestricted neutral T1 | Published triplet method; corresponding singlet treatment is a benchmark reconstruction |
| Matched electronic energies | PBE0/def2-TZVP, SMD(acetonitrile), on each state's own geometry | Published method |
| Substrate response | Adiabatic Gibbs difference at 298 K; ideal-gas RRHO terms from each optimization-level Hessian, 1 atm | Published Gibbs/temperature definition with an explicit thermal implementation convention |
| Catalyst S0/T1 geometries and frequencies | PBE0/6-311G(d) on C/H/N/O/F/S; for Ir use def2-SVP and its matching def2 ECP. IEF-PCM(MeCN), restricted S0 and unrestricted T1, each at its own optimized geometry | Benchmark extension of the published substrate protocol; mixed basis/ECP for Ir is an explicit convention |
| Catalyst refined energies | PBE0/def2-TZVP on all atoms with the matching def2 ECP for Ir, SMD(MeCN), at each state's own geometry | Benchmark comparison protocol |
| Catalyst thermochemistry | Each state's own harmonic/RRHO correction at 298 K and 1 atm, assembled in the same way as the substrate response | Benchmark convention for matched calculated gaps |

Gaussian 16 implements the substrate protocol. The stated thermal wording does not fully specify a separate gas-phase Hessian; the primary convention uses the IEF-PCM Hessian and documents that interpretation. Acetonitrile is a model solvent distinct from experimental THF. Record convergence/grid choices and distinguish a vertical excitation, spectroscopic triplet energy, relaxed electronic difference and Gibbs difference.

Use this calculated-property route when independent catalyst data are unavailable under the actual run's access policy. It supplies a way to obtain the five comparisons already required by the task; it does not add five photocatalytic cycles, transfer barriers or yield calculations. Consistent, traceable independent properties already permitted and accessible in the original task may replace the corresponding catalyst calculations. Verify exact identity, charge, state, solvent and physical definition before making such a substitution. A permission to cite references does not imply a working literature-search tool. Do not assume a network connection, use uncited remembered numerical values, or retrieve the unprovided source-paper answer. The calculated route remains available without those references.

The catalyst calculations are a benchmark extension, not author-reported catalyst results. For Ir complexes the scalar-relativistic ECP and spin-pure DFT labels do not include a full spin–orbit treatment or establish the emitting state's lifetime. Report that limitation, especially near energetic matching. If a selected state cannot be established, report the unresolved comparison and its actual failed evidence rather than inserting a reference-like number. Additional state/coordination or method checks should address a material ambiguity, not reproduce an entire catalyst photophysics study.

## 4. Calculation stages and dependencies

| Stage | Input from this task or this run | Calculation and purpose | Output used next |
|---|---|---|---|
| Substrate models | Public sulfilimine connectivity | Build independent S0/T1 geometries and optimize on the appropriate surfaces | Intact stationary structures |
| State validation | Computed geometries/wavefunctions | Frequencies, convergence and triplet spin checks | State-specific thermal terms and qualified identities |
| Energies | Each valid geometry | Matching high-level SMD single point and Gibbs assembly | Calculated substrate response |
| Catalyst models | The five public identities and the explicit chromophore definitions above | Construct full S0/T1 candidates, preserve coordination/charge, optimize and check frequencies/state character | Qualified catalyst-state geometries and thermal terms |
| Donor gaps | Each valid catalyst geometry | Compute the specified refined single points and assemble matched S0/T1 gaps; document any permitted independent-data substitution | Numerical comparisons obtained without assuming reference access |
| Interpretation | Substrate response, donor data and public conditions | Compare every catalyst; examine matched yield comparisons | Bounded compatibility and explanatory-reach conclusions |

## 5. Validation and troubleshooting

Confirm identical atomic inventory and connectivity for S0/T1, their charges/multiplicities, convergence and absence of meaningful imaginary frequencies. Inspect triplet spin contamination and state character; dissociation or a different electronic solution must be reported rather than relabeled as the intact T1. Reoptimize a problematic structure or wavefunction before combining energies.

Pair each single point with its own frequency geometry and avoid double-counting continuum terms already in the electronic energy. Keep source catalyst properties distinct from calculations performed in this run. Compare like physical quantities where possible and discuss uncertainty when their definitions or conditions differ; do not impose an exact universal threshold on mismatched descriptors.

For catalyst calculations, check the ligand substitution pattern, cyclometalated C,N bonds, retained N,N chelate, overall charge, ECP assignment, stationary-point frequencies and actual triplet spin/localization. A ligand-loss or chemically transformed triplet is not the intact chromophore T1. Use the same coordination identity for paired states; state any calculated isomerization rather than silently changing the catalyst. No previously optimized catalyst structure or target gap is supplied.

## 6. Analysis and reporting

For each substrate or catalyst state s, assemble `G_s = E_SMD,s + (G_RRHO,s − E_opt,s)` and calculate `ΔG_ST = G_T1 − G_S0`. The primary calculated donor margin is `M_i^G = ΔG_ST,catalyst_i − ΔG_ST,substrate`, using the same temperature and thermochemical definition. Also inspect the matched adiabatic electronic difference `ΔE_ST = E_SMD,T1(R_T1) − E_SMD,S0(R_S0)` from the same computed states; this requires no new target or prefilled number and distinguishes electronic from thermal sensitivity.

If an allowed independent donor value is spectroscopic rather than Gibbs, label `E_triplet,catalyst_i − ΔG_ST,substrate` as an approximate compatibility descriptor and discuss the mismatch; do not silently call it a matched Gibbs driving force. Report the provenance, uncertainty and definition of every term. Infer signs and categories from the actual values without assuming which catalyst will lie on either side of the substrate response. An energetically compatible pair alone does not establish transfer kinetics or a yield.

Compare all five catalysts to the measured yields while separating the changed thioxanthone illumination/loading from matched entries. Determine what the computed model explains and what additional photophysics or chemistry remains untested. Preserve qualitative trace labels and the original submission requirements; no downstream nitrene, H-abstraction or rebound calculation is added.
