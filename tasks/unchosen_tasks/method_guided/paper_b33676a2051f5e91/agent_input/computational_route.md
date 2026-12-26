# Computational route

## 1. System and scope

Start from Int-3 in `data/local_cleavage_structures.json` and the associated SDFs: C10H13O, neutral doublet, with an oxygen-centered radical. Preserve the supplied atom maps and construct three-dimensional conformers from the molecular graph. The two supplied product sets are acetophenone plus ethyl radical and propiophenone plus methyl radical. Int-2 and the original substrate are context only. Use the local MeCN, 298.15 K, 1 atm comparison defined in `data/reaction_conditions.json`.

## 2. Candidate routes and hypotheses

Test both C–C beta-scission channels, each coupling cleavage of a bond adjacent to the radical-bearing C–O unit with C=O formation. In the public map namespace the alkoxy carbon is C7, the oxygen is O11, the methyl carbon is C8, and the ethyl attachment carbon is C9 (bonded to C10). The candidate changes are cleavage of C7–C9 or C7–C8, respectively, with conversion of C7–O11 to a carbonyl. Cleavage toward the ethyl group gives the acetophenone/ethyl-radical candidate set; cleavage toward the methyl group gives the propiophenone/methyl-radical set. Compare relevant orientations of the breaking bond and the oxygen-centered radical orbital. The drawings define candidate chemistry; they do not establish accessible paths or their relative barriers.

## 3. Methods and conventions

| Stage | Method and conditions | Basis of the specification |
|---|---|---|
| Geometry, frequencies and paths | Unrestricted BHandHLYP/aug-cc-pVDZ with SMD(MeCN) for Int-3 and both cleavage saddles | Published organic-reaction method |
| States and fragments | Neutral doublet for the complete radical system and departing alkyl radical; neutral singlet ketone | Public molecular inventory and electron accounting |
| Thermochemistry | Harmonic RRHO Gibbs energies at 298.15 K and 1 atm, from the same electronic level | Public comparison convention |

Use BHandHLYP consistently across the local comparison. Do not combine a different functional's reactant energy with these saddles. No additional empirical dispersion or low-frequency entropy modification is specified. Record integration grid, SCF/geometry thresholds and any numerical changes; choose settings adequate for the states and soft modes actually encountered.

## 4. Calculation stages and dependencies

| Stage | Input | Calculation and purpose | Output used next |
|---|---|---|---|
| Precursor | Public Int-3 graph and conformers | Optimize/frequency-check the oxygen-centered radical | Candidate precursor minima and spin analysis |
| Competing saddles | Each cleavage connectivity and its precursor geometry | Search C–C-breaking/C=O-forming transition structures | Independent saddle candidates |
| Connections | Qualified saddles | Follow both directions by IRC or equivalent supported path calculation; relax reactant endpoints | Mapped precursor basins and ketone/radical channel assignments |
| Common reference | Connected precursors and saddles | Establish conformer relationships and consistent thermochemistry | Local barriers and common-reference heights |
| Explanation | Path evidence and relative heights | Analyze bonding, spin relocation and conformational effects | Supported local preference and its limitations |

## 5. Validation and troubleshooting

Require converged minima without genuine imaginary modes and saddles with one imaginary mode matching the intended C–C cleavage/C=O formation. Inspect spin density and spin contamination, and retain the radical coproduct when checking atoms, total charge and multiplicity. A negative frequency alone does not identify a formation channel.

Verify that reactant-side endpoints are chemically Int-3 and determine whether their conformers share a basin or need a consequential conformational connection. If an IRC stalls, inspect the accepted trajectory, adjust step/Hessian settings or use justified displaced-geometry relaxation; do not label an unconverged point an endpoint. A finite-distance ketone/radical endpoint can establish local channel identity without representing infinitely separated product thermochemistry. Do not force a source-independent precursor conformer to serve as a connected zero without evidence.

## 6. Analysis and reporting

For channel j, report ΔG‡local,j = G(TSj) − G(Int-3j), using its connected precursor. With a common physically accessible precursor reference R0, report Hj = G(TSj) − G(R0), together with any required conformational contribution or limitation. Define the signed comparison as ΔΔG‡ = Hmethyl − Hethyl. If multiple reasonable precursor conformers affect the absolute barriers, report that sensitivity without changing the reference separately to favor a channel.

Support the acetophenone pathway and the competing propiophenone pathway with mapped changes, native path evidence and calculated Gibbs quantities. Explain the inferred local preference using computed structure/electronic evidence, and relate it to the supplied observation within the local model. This comparison does not establish an overall oxidation profile, experimental branch ratio or yield. Follow the original submission contract and retain native inputs, outputs, geometries, frequencies and connection analyses.
