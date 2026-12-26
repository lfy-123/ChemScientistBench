# Computational route

## 1. System and scope

Use the complete neutral singlet SNaft and SAntr identities and physical conventions in `data/systems.json` and `data/problem_facts.json`. Compare vacuum and methanol. The question concerns conformational preference, finite torsional accessibility and local interactions, not charged species, biological effects or an exhaustive equilibrium ensemble.

## 2. Candidate routes and hypotheses

Identify the mapped C-S-N-C torsion connecting the aromatic and sulfonamide regions. Generate positive-gauche, negative-gauche and anti-like starting families without assuming their optimized angles, existence or energy order. Test whether the local contacts that occur in the computed conformers imply conformational locking or remain compatible with a finite torsional route.

Obtain family comparisons in both media. For the finite torsional question in the shared task, choose and state the sampled medium and domain. Restrict transfer of that path inference to another medium to what the calculated evidence supports; a second independent full path is not compulsory.

## 3. Scientific methods

Use relaxed C–S–N–C torsional scans, optimized conformers and density/topological analysis to examine preference, accessibility and local contacts. Compare conformational families in vacuum and methanol, and obtain finite torsional evidence in a declared medium and domain. Relate local-contact descriptors to the actual torsional energy profile.

## 4. Calculation stages and dependencies

| Stage | Input | Calculation and purpose | Output used next |
|---|---|---|---|
| Family generation | Original graphs and mapped torsion | Build distinct torsional starts and deduplicate by mapped geometry | Candidate conformational families |
| Two-medium preference | Family starts in vacuum/methanol | Optimize and characterize comparable structures, keeping electronic/Gibbs definitions explicit | Family energy differences and medium response |
| Finite access | Computed conformers in the declared sampled medium | Examine energies along the mapped torsional coordinate or connected configurations, with constraints and relaxation status stated | A finite accessibility comparison and its scope |
| Local interactions | Relevant computed conformers | Calculate density/topological quantities and map actual contacts | Evidence about local stabilization |
| Integration | Family energies, path and local evidence | Test the relation between contacts, stability and accessibility | Original bounded conformational explanation |

## 5. Validation and troubleshooting

Check identities and protonation, meaningful vibrational instabilities, and consistency of the medium and geometry. When starting families converge together, identify the duplicate rather than treating it as an independently established conformer. If a constrained scan jumps between branches, refine or restart locally and report any unresolved connection.

Inspect critical points and participating atoms before interpreting a local interaction. The magnitude `|V(BCP)|/2` is an empirical local interaction estimate with a specified density definition, not the total conformational energy difference. A scan maximum is not automatically a saddle or kinetic barrier; stationary-point and rate claims require their own evidence.

## 6. Analysis

For each molecule/medium, define a computed reference and report matched electronic and, where used, Gibbs family differences. Compare the medium response through the same observable. Report path energies relative to a specified endpoint, sampled torsion domain and constraints.

Connect local contacts to the computed preference and accessibility without assuming a locking conclusion or a family ordering. Retain unresolved fine splittings, finite-path limits and any unsupported transfer between media.
