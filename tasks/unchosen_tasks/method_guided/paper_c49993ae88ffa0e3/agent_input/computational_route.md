# Computational route

## 1. System and scope

Use the supplied molecular identities for preformed H2PQ and parent pyridine N-oxide (PyO), the experimental context, and the two standardized comparisons in `task.md`. Both reported net Gibbs energies use 298.15 K, SMD(MeCN), 1 M solutes. The dry reference has excited-singlet H2PQ plus ground-state PyO on the reactant side and ground-state quinone (PQ) plus a pyridine/generated-water association on the product side. The hydrated reference adds one water to each of those two fragments on both sides. The generated water is additional to these two waters.

## 2. Candidate routes and hypotheses

Compare proton-transfer (PT) and electron-transfer (ET) state pairs as thermodynamic models for hydrogen transfer. Define each fragment's proton inventory, charge and electronic state explicitly:

| Model | H2PQ-derived fragment | PyO-derived fragment |
|---|---|---|
| Initial reference R | H2PQ, charge 0, lowest excited singlet S1 | PyO, charge 0, ground singlet |
| First PT candidate | HPQ−, charge −1, lowest excited singlet S1 | Protonated PyO (PyOH+), charge +1, ground singlet |
| First ET candidate | H2PQ radical cation, charge +1, ground doublet | PyO radical anion, charge −1, ground doublet |
| After one proton and one electron transfer, I | HPQ radical, charge 0, ground doublet | PyOH radical, charge 0, ground doublet |
| Second PT candidate from I | PQ radical anion, charge −1, ground doublet | PyOH2 radical cation, charge +1, ground doublet |
| Second ET candidate from I | HPQ cation, charge +1, ground singlet | PyOH anion, charge −1, ground singlet |
| Final reference F | PQ, charge 0, ground singlet | Pyridine associated with generated water, combined charge 0, ground singlet |

The labels PyOH and PyOH2 track the N-oxide oxygen and added hydrogen inventory; verify actual optimized connectivity rather than treating a label as a structure. Apply the same ledger to hydrated states, with one additional water on each fragment. Use whichever first/second transfer comparisons are needed to support the requested explanation; this table supplies candidate state definitions, not a new requirement to compute every branch. The primary hypotheses concern light-induced electronic/proton changes and differential hydration of ionic states. Neither these endpoints nor hydrogen bonds establish a unique transfer sequence or rate.

## 3. Methods and conventions

| Stage | Method and conditions | Basis of the specification |
|---|---|---|
| Optimization/frequencies | M06-2X/6-31+G(d,p), SMD(MeCN); TDDFT for the specified S1 fragments, ground-state DFT otherwise | Published method |
| Refined electronic energy | M06-2X/def2-TZVPP, SMD(MeCN), on the corresponding optimized geometry and electronic state | Published method |
| S1 state | Lowest singlet TDDFT state; use its total excited-state energy, including at the refined level | Published state definition |
| Thermal correction | 298.15 K, 1 M; Grimme quasi-harmonic entropy with 100 cm−1 crossover, frequency scale 1.0, external rotational symmetry correction | Published thermochemical convention |
| Conformations | Explore OH orientations and hydrogen-bond arrangements; consistent Boltzmann ensemble treatment | Published conformational approach |

M06-2X here is the named functional; do not infer an extra dispersion correction or range-separation parameter. Record SCF/grid/root-tracking implementation choices. Ground-state radicals require doublets, not an S1 TD root. Use GoodVibes-compatible quasi-harmonic corrections and document the software version and symmetry treatment. Choose a reproducible conformer-equivalence and degeneracy policy before comparing energies; repeated labels are not evidence for physical degeneracy.

## 4. Calculation stages and dependencies

| Stage | Input | Calculation and purpose | Output used next |
|---|---|---|---|
| Molecular ledger | Public graphs and candidate-state table | Build dry and singly hydrated fragment conformers with balanced atoms, protons and electrons | Independent geometries and state assignments |
| Valid minima | Each constructed fragment/state | Optimize and calculate frequencies on the assigned surface | Geometry, modes, state identity and thermal data |
| Refined energies | Each valid optimized geometry | Same-state high-basis single point | Ground-state or TD total energy as appropriate |
| Thermochemistry | Matched low/high calculations | Apply the stated thermal, symmetry and standard-state treatment; assemble conformer ensembles | Comparable fragment Gibbs energies |
| Required comparisons | Balanced R/F fragment energies and selected transfer-state pairs | Calculate both net endpoint energies and dry/hydrated local increments | Quantitative explanation tied to the defined references |

## 5. Validation and troubleshooting

Check convergence, molecular graph, proton location, hydration inventory, charge and multiplicity for each fragment. Minima require appropriate vibrational evidence on their assigned surface. Inspect TD transition character and the identity of the lowest singlet during optimization and at the refined level; where necessary calculate additional roots to diagnose a root change. Do not replace the TD total with the underlying SCF energy. Inspect spin contamination for radical ions and neutral radicals.

A water/proton rearrangement may change the identity of an association; classify the resulting state before combining its energy. Use matching geometries and states for high-level energies and low-level thermal corrections. Apply concentration and symmetry corrections once. Report relevant association/conformer sensitivity rather than selecting an aggregation policy to force a trend. Endpoint thermodynamics does not require TS/IRC calculations and does not establish an activation barrier.

## 6. Analysis and reporting

For conformer i, assemble Gi = Ehigh,i + (Glow,i − Elow,i), with the low-level thermal convention above and the appropriate ground-state or excited-state total energies. Define ensemble weights and degeneracies explicitly; a partition-sum implementation is Gens = −RT ln Σi gi exp(−Gi/RT), evaluated with a common energy offset for numerical stability. Document how conformational entropy enters the reported ensemble.

For each hydration model h, compute ΔGnet(h) = Σ G(F,h) − Σ G(R,h). Define local first-transfer increments relative to R and second-transfer increments relative to I; cumulative heights relative to R are different quantities. For any matched transfer X, define its hydration effect as ΔΔGX = ΔGX(hydrated) − ΔGX(dry), and separately report ΔGnet(hydrated) − ΔGnet(dry). Keep the two additional waters balanced and retain the generated product water.

Report the two required net values, a quantitative ionic-state hydration comparison sufficient for the explanation, and computed electronic/proton evidence for light-driven reduction. Distinguish the model from substituted experimental substrates, catalyst regeneration and bulk water activity. Do not infer rates or exact yields from endpoint energies. Preserve the original reports and recoverable native evidence requirements.
