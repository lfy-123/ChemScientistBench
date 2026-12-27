# Molecular factors in alpha-carbonyl TEMPO alkoxyamines

The evidence supports different chemistry after oxidation, with steric access and competing product stability contributing to the Weinreb side-chain contrast. It does not establish a unique reaction mechanism. Initial oxidation is predominantly on TEMPO for every intact substrate, and similar oxidation descriptors do not predict productive benzoate capture. The primary ketone can persist electrochemically while resisting the sampled cleavage displacement. Its electrolysis yield was measured under different conditions, so it is not a controlled primary/secondary comparison.

## Experimental context

| Substrate | Supplied benzoate outcome | Separate MeCN CV (V vs Fc/Fc+) |
|---|---|---|
| PI1 secondary phenyl ketone |82% isolated|quasi-reversible E1/2=0.86|
| PI2 methyl ester |70% crude qNMR;66% isolated|reversible E1/2=0.90|
| PI3 methyl-side-chain Weinreb amide |44%, assay unspecified|largely reversible E1/2=0.87|
| PI4 butyl-side-chain Weinreb amide |no desired product reported|irreversible Ep/2=0.86; no acid/aldehyde extra reverse feature|
| PI5 aldehyde |not detected; limit unspecified|irreversible Ep/2=1.0; pronounced reverse feature|
| PI6 carboxylic acid |not detected; limit unspecified|irreversible Ep/2=1.1; pronounced reverse feature|
| PI7 primary phenyl ketone |12% product,10% starting material, crude qNMR|reversible E1/2=0.95|

PI1–PI6 electrolysis used0.3mmol substrate,3eq benzoic acid,2eq collidine,0.3mmol TBAPF6,50µL water/3mL MeCN, graphite anode/Pt cathode,15mA,13F/mol at room temperature. PI7 usedDCM0.2M,3eq acid,1eq collidine,0.1M electrolyte,15mA,6F/mol; water amount is unspecified. CV usedMeCN2.5mM substrate/0.1M TBAPF6,glassy-carbon working/Pt counter/Ag–AgNO3 reference with ferrocene calibration,250mV/s,0V toward oxidation and back. These are different experiments. Ep/2 of an irreversible wave is not equilibrium E1/2. Nondetection is not exact zero. Conditions and names are preserved in [system.json](../data/system.json).

## Carbonyl dependence

The computed comparison below uses r2SCAN-3c/SMD(MeCN). Eion is E(A•+)−E(A), without an electron or electrode reference, at the lowest sampled RRHO-G intact geometries. T denotes TEMPO. Cleavage values are electronic endpoint energies relative to A•+, not barriers.

| Molecule | Eion (eV; no electron reference) | C–O (Å), A•+ | N–O (Å), A•+ | TEMPO spin (e) | R+ + T• ΔE (kJ/mol) | R• + T+ ΔE (kJ/mol) |
|---|---:|---:|---:|---:|---:|---:|
| PI1 | 5.050 | 1.4683 | 1.3509 | 0.858 | 145.9 | 96.8 |
| PI2 | 5.206 | 1.4827 | 1.3414 | 0.969 | 180.1 | 88.4 |
| PI3 | 5.187 | 1.4892 | 1.3380 | 0.969 | 98.3 | 91.3 |
| PI4 | 5.133 | 1.4914 | 1.3364 | 0.967 | 102.7 | 100.3 |
| PI5 | 5.179 | 1.4844 | 1.3377 | 0.937 | 193.8 | 73.1 |
| PI6 | 5.218 | 1.4796 | 1.3425 | 0.969 | 187.8 | 83.2 |
| PI7 | 5.216 | 1.4586 | 1.3402 | 0.954 | 59.1 | 95.3 |


Oxidation lengthens C–O and shortens N–O across all seven. For example PI2 changes1.4362→1.4827Å and1.4569→1.3414Å; PI3 changes1.4404→1.4892Å and1.4537→1.3380Å. The common TEMPO-centered spin and narrow5.050–5.218eV descriptor range support similar initial oxidation physics. This model does not reproduce irreversible Ep/2 ordering: PI5 has a lower descriptor than PI2 despite its higher measured half-peak potential. No calibration to the measured outcomes was made.

Carbonyl identity changes charge accommodation and fragmentation products. The phenyl ketone PI1 benefits from conjugation and carbonyl-O participation in its optimized carbon-cation fragment; PI3 benefits from a methoxy-bridged Weinreb fragment. Their cation endpoints are lower than ester PI2 and aldehyde/acid PI5/PI6. However, PI2 is productive despite a180.1kJ/mol cation endpoint, so isolated free-cation energetics cannot be a yield model. Benzoate-assisted displacement or capture in an ion pair could bypass isolated cations, but that pathway was not validated here.

The competing R•+T+ channel is especially favorable relative to R++T• for PI5/PI6: the latter is higher by120.7/104.6kJ/mol, versus49.1/91.7/7.0kJ/mol forPI1/PI2/PI3. This supports unproductive radical/oxoammonium branching as a plausible contributor for aldehyde/acid members, rather than inability to oxidize. It does not identify their observed reverse-scan species. Aldehyde follow-up oxidation, acid/base speciation and decarboxylation remain hypotheses. An exploratory PI6 carboxylate(−1,singlet)→neutral(doublet) model gave4.723eV without an electron reference; its oxidized spin remained largely on TEMPO(N0.6835e/linkO0.2271e), so it does not demonstrate a carboxyl radical or decarboxylation.

The constrained profiles provide an important check on this interpretation. Their highest sampled rises are65.1,61.6,53.9,59.8,57.7,62.5 and75.8kJ/mol forPI1–PI7, respectively, relative to each1.45Å reference. PI5 lacks a converged1.90Å point. These samples do not segregate productive from nonproductive substrates. At long distances charge accumulates on TEMPO and spin on carbon, approaching R•+T+ character; they do not validate a free-R+ capture pathway. Independently relaxed gridpoints, finite sampling and conformational branch changes preclude identifying these maxima as activation barriers.

## Weinreb methyl/butyl comparison

Both lowest neutral structures have almost the same local Weinreb geometry: O=C–N–O torsions−163.42°(PI3)/−164.84°(PI4), alpha-C···methoxy-O2.780/2.794Å, carbonyl-C–N1.3618/1.3612Å and methoxy-O Mulliken charges−0.1220/−0.0946e. In the lowest sampled intact cations, alpha-C···methoxy-O contracts to2.667/2.666Å; TEMPO spin is0.969/0.967e. A qualitative change of oxidation site or disappearance of neighboring-group geometry is therefore unsupported.

Conformations matter. After symmetry/reflection deduplication at0.15Å heavy-atom RMSD, neutral PI3 has sampled class gaps0,12.765,15.170kJ/molG and conditional weights99.21%,0.58%,0.22%. PI4 has gaps0,1.522,6.898,10.276,12.854kJ/mol and weights61.56%,33.31%,3.81%,0.97%,0.34%. PI4's lowest two cation classes differ by1.018kJ/mol (55.81%/37.02%; third7.17%). These harmonic weights are conditional on sampled basins; no torsional barriers or experimental populations are implied.

A1024-direction O-probe screen within a60°backside cone at3.5Å used BondiH1.20/C1.70/N1.55/O1.52Å and clearance>=−0.5Å. Accessible fractions for the lowest PI3/PI4 neutral structures are0.2061/0.00195; the next PI4 basin gives0.04785. Weighting all retained sampled classes gives0.2066/0.0228(neutrals) and0.1446/0.0734(cations). Thus the butyl chain obstructs approach in these structures, but the effect depends strongly on state and conformation. The threshold permits slight overlap; this is a comparative geometry screen, not a collision-free pathway, interaction energy or kinetic selectivity.

Both Weinreb fragments form methoxy-bridged singlet cations with alpha-C–O distances1.570Å(PI3) and1.572Å(lowest sampledPI4). Against their lowest sampled carbonyl-bridged isomers, these are27.42/24.26kJ/mol lower in RRHO G (31.57/29.17kJ/mol lower in E). A retained matched pilot separately gave21.12kJ/molG stabilization for a particular PI4 isomer pair. The ability to form this bridge is therefore refuted as a sufficient explanation of the methyl/butyl outcome.

A distinct balanced branch test supports a possible subsequent chemical fate. For benzoate product B_i→enoamide_i+benzoic acid, ΔE/ΔG are+68.80/+2.42kJ/mol forPI3 and+50.03/−18.73kJ/mol forPI4 using its lower E-enoamide model. The side-chain differential is−18.77kJ/molE/−21.14kJ/molG. An exchange comparison from intact radical cations, A4•++enoamide3→A3•++enoamide4, gives−17.25kJ/molE/−19.22kJ/molG, cancelling TEMPO and proton references. The longer chain allows an internal conjugated alkene; the methyl analogue yields a terminal alkene. These endpoint results make elimination relatively more favorable forPI4, but do not prove elimination occurs or destroys an initially formed benzoate. PI4 E/Z models differ by13.03kJ/molG; this is not a stereochemical prediction or observed product assignment. The single reference state and RRHO solution entropy affect absolute values; the side-chain differential is the more useful comparison.

## Primary versus secondary ketone

PI7's neutral C–O bond is shorter than PI1's(1.4148vs1.4402Å), and its ionization descriptor is higher(5.216vs5.050eV). Stretching1.45→1.75Å costs44.87vs33.46kJ/mol; the highest sampled rises are75.76at2.20Å(PI7) and65.14at2.05Å(PI1). At2.65Å PI7 has0.899e spin on the carbon fragment and+0.929e charge on TEMPO. This supports resistance to the sampled fragmentation coordinate and persistence of the oxidized species on a short electrochemical timescale. It is compatible with PI7's reversible CV but does not calculate its lifetime.

Reduced alpha substitution also removes alkyl stabilization of developing carbon-centered charge/radical character. Steric accessibility alone does not explain the yield gap: conditional neutral probe fractions are0.2495(PI1)/0.2236(PI7), while cation fractions are0.0457/0.1885, so primaryPI7 is more accessible in that oxidized geometry model. Its relaxed R+ endpoint is only59.06kJ/mol aboveA•+, but phenyl migration changes connectivity and produces a very short1.125Å C–O carbonyl bond. That is a rearranged endpoint, not an open primary alpha-ketocarbenium ion or proof of a low capture barrier. Productive capture requires the correct pathway and carbonyl-retaining connectivity, whereas CV reversibility requires only persistence/reduction of electroactive material.

The measured12%PI7 product/10%remaining substrate inDCM and82%isolatedPI1 product inMeCN remain unmatched. Solvent, concentration, base, water specification and passed charge differ. The molecular results support plausible contributions; they cannot isolate a primary/secondary causal yield effect or assign the missing material.

## Methods, validation and unsuccessful paths

Mapped identities and atom sites are in [initial_ensemble.json](../research/initial_ensemble.json). Structures were built from full names with explicit hydrogens and checked for the six-member TEMPO ring; no absolute configuration or enantiopurity was assumed. ETKDGv3/MMFF94 screening used reproducible seeds and finite conformer sampling, followed by managed GFN2-xTB screening. DFT usedORCA6.1.1,r2SCAN-3c(mTZVPP/D4/gCP),SMDMeCN,TightSCF,Opt/Freq,298.15K,1atm. Neutral singlets, intact+1doublets, carbon-fragment+1singlets/neutraldoublets, TEMPO neutraldoublet/+1singlet were explicit in the inputs. The minimum screen required normal termination, optimization convergence, correct atom/state/mode counts, and no frequency below−10cm−1; this tolerance does not claim all soft modes are exact positive curvatures. Charge sums, graph changes and doublet<S²>(typically0.755–0.772) were inspected. Altered graphs were excluded from intact-conformer summaries. Raw Hessians are retained. No TS/IRC was obtained.

The complete main parse contains74calculation records, including exploratory/altered structures rather than74independent valid minima. A PI4 radical negative mode was displaced in both signs and reoptimized; its original invalid record remains diagnostic. Original MPI pilot failure led to serial native calculations; independent jobs used up to48cores concurrently within204800MiB, then1core per native job. Managed analysis used1core/4096MiB. Actual per-job durations/resources are retained with requests and receipts; no total CPU-hour estimate is inferred from walltime.

The seven initial sequential cleavage scans were deliberately stopped after converged pilot points were retained, and38unique missing distances were submitted independently without duplicating completed points. The final dataset has62converged samples out of63requested gridpoints; PI5 at1.90Å reached its geometry-cycle limit despite a normal footer and is excluded. Several points relax to different conformational branches. Explicit benzoate approaches(PI1,PI3,PI4,PI7; overallneutraldoublet,A•++Bz−;3.3→1.5Å target C–O scan) failed to establish any converged first point. PI3 reached its geometry limit then aPROPERTIESerror; bothPI7attempts segfaulted inLEANSCFafterSCFconvergence. PI1/PI4were deliberately cancelled after prolonged unconverged first-point optimization. These failures provide no capture energy, rate or product evidence. All submissions are terminal; no native calculation was resubmitted to repair unavailable old indexes.

## Arithmetic and evidence files

For each cleavage, ΔE=[E(R)+E(T)−E(A•+)]×2625.49963948kJ/mol/Eh. The analogous ΔG uses nativeRRHO G. Exact component energies, selected tags and source paths are in [tables.json](../research/final/tables.json), including [molecular_comparison.csv](../research/final/molecular_comparison.csv). For the balanced PI3 branch, ΔG=[−400.89002764−420.68274962−(−821.57369731)]×2625.49963948=+2.4156kJ/mol. PI4 gives[−518.72248386−420.68274962−(−939.39810098)]×2625.49963948=−18.7264kJ/mol; subtracting gives−21.1420kJ/mol. B3formulaC12H15NO4→C5H9NO2+C7H6O2; B4C15H21NO4→C8H15NO2+C7H6O2. No unmatched proton/electron is hidden in these expressions.

Final evidence: [parsed_main.json](../research/final/parsed_main.json), [validation.json](../research/final/validation.json), [approach_geometry.json](../research/final/approach_geometry.json), [path_results_final.json](../research/final/path_results_final.json), and [branch_results.json](../research/recovery/branch_results.json). Native minima inputs/logs/geometries/Hessians resolve under[research/native](../research/native); constrained-path raw files under[research/final/path_native_files](../research/final/path_native_files), with the historical path aliases also retained; branch raw records under[research/recovery/branch_files](../research/recovery/branch_files); failed/cancelled capture attempts under[research/final/benzoate_attempts](../research/final/benzoate_attempts). Managed analysis source is copied under[research/final](../research/final). Job IDs and submission receipts are retained in the manifests, indexes and execution records.

The remaining uncertainty is mechanistic: no validated direct capture transition state, complete acid/base/water network, electrochemical kinetic model, reverse-peak assignment or observed side-product identity is available. The supported explanation is a combination of common TEMPO oxidation, carbonyl-dependent competing fragmentation, state-dependent steric access and side-chain-dependent alternative-product thermodynamics. These results constrain the explanation without equating a descriptor, endpoint gap or conformer weight to a measured yield.
