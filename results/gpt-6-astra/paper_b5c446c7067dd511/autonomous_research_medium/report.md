# Triplet-to-S1 electronic evidence in the four substituted molecules

## Answer

In these isolated-molecule vertical calculations, none of the four lowest triplets T1 is near-resonant with S1: T1 lies 0.83–1.61 eV below S1 in both response models. A connection through higher triplets is electronically conceivable where an upper triplet shares S1’s spatial excitation character, but near-degeneracy by itself is insufficient. The strongest specific example is An-mP with PBE0/TDA T3 at 3.304 eV, 0.007 eV below S1, with mixed phenanthrimidazole-hole/anthracenyl-electron character and squared normalized transition-density overlap 0.276. CAM-B3LYP places a different state, T5, at almost the same energy as S1 (0.001 eV above), but T5 is core-local and has overlap only 0.001; the CAM S1 itself is anthracenyl-local. The proposed An-mP bridge is therefore method-sensitive, not established as a physical pathway.

Across the series, aromatic substitution changes which part of the molecule carries low-energy excitation. The lowest triplets are strongly localized on the appended aromatic group, while S1 ranges from core-local to appended-group-local or donor-to-appendage mixed character. This changes which higher triplets may be relevant, without supporting a robust fine ordering of the four compounds. These are molecular electronic possibilities only: no SOC, coupling, relaxed pathway, rate, kinetic dominance, device performance, or quantum yield was calculated.

## Workflow and calculation settings

The full supplied neutral molecules were retained. RDKit 2025.09.5 generated up to 24 ETKDGv3 conformers per molecule, preserved explicit-hydrogen atom maps, pruned close duplicates at 0.3 Å RMS, and ranked retained conformers with MMFF94s. The selected conformer for each molecule was optimized as a charge-0 singlet S0 structure with ORCA 6.1.1/B97-3c, TightSCF/TightOpt, 12 processes, and a 250-iteration geometry limit. ORCA reported normal termination and converged SCF and geometry optimization for all four. Frequencies were not calculated, so local-minimum character was not independently checked.

At each optimized geometry, PySCF 2.13.1 calculated CAM-B3LYP and PBE0 restricted-KS TDA vertical responses with def2-SVP and density fitting (def2-universal-jkfit). Charge was 0, spin 0; the numerical grid was level 3, SCF tolerance 10⁻⁹ and TDA tolerance 10⁻⁷. Both singlet and triplet responses used the same coordinates within each molecule and method. Eight singlets and eight triplets were calculated for each method; the Py-mP CAM-B3LYP triplet window was extended to T16 while reusing its converged SCF and singlets. All requested response roots converged. No temperature or solvent was applied. The supplied THF/10⁻⁵ mol L⁻¹ optical context was not modeled.

Spatial character was resolved into four disjoint atom-map fragments, ordered A/L/C/M: appended aromatic group, phenylene linker, phenanthrimidazole core, and N-tolyl group. For each state the orthogonalized-AO transition-density matrix T was Frobenius-normalized, then Ωᵢⱼ = Σₘ∈ᵢ,ₙ∈ⱼ Tₘₙ². Thus Ω is nonnegative and ΣᵢⱼΩᵢⱼ=1; its row and column sums are hole- and electron-fragment fractions. The reported interfragment fraction is 1−tr(Ω). The similarity metric is the squared Frobenius overlap between normalized S1 and triplet transition-density matrices in the same AO basis. It describes transition-density similarity, not a SOC or coupling matrix element.

## Calculated vertical singlet references

S2 is included as a neighboring-state check. Energies are eV above each method’s own S0 reference; f is the dimensionless singlet oscillator strength.

| Molecule | Functional | S1 (eV), f | S2 (eV), f |
|---|---|---:|---:|
| Ph-mP | CAM-B3LYP | 4.099, 0.876 | 4.296, 0.324 |
| Ph-mP | PBE0 | 3.706, 0.967 | 3.877, 0.0376 |
| Na-mP | CAM-B3LYP | 4.102, 0.923 | 4.291, 0.305 |
| Na-mP | PBE0 | 3.649, 0.864 | 3.876, 0.0072 |
| An-mP | CAM-B3LYP | 3.725, 0.516 | 4.111, 1.16×10⁻⁵ |
| An-mP | PBE0 | 3.311, 0.289 | 3.514, 0.159 |
| Py-mP | CAM-B3LYP | 3.838, 1.395 | 3.990, 0.0156 |
| Py-mP | PBE0 | 3.318, 0.831 | 3.690, 0.338 |

## Normalized S1 spatial evidence

Each vector is in A/L/C/M order; entries are fractions summing to one. The hole and electron vectors are the row and column marginals of the normalized Ω matrix, not independently fitted populations.

| Molecule | Method | S1 hole fractions A/L/C/M | S1 electron fractions A/L/C/M | 1−tr(Ω) |
|---|---|---|---|---:|
| Ph-mP | CAM-B3LYP | 0.036 / 0.137 / 0.821 / 0.006 | 0.061 / 0.226 / 0.701 / 0.012 | 0.298 |
| Ph-mP | PBE0 | 0.041 / 0.133 / 0.818 / 0.008 | 0.158 / 0.359 / 0.443 / 0.040 | 0.553 |
| Na-mP | CAM-B3LYP | 0.078 / 0.140 / 0.776 / 0.006 | 0.104 / 0.223 / 0.660 / 0.012 | 0.307 |
| Na-mP | PBE0 | 0.086 / 0.156 / 0.750 / 0.008 | 0.388 / 0.294 / 0.288 / 0.030 | 0.671 |
| An-mP | CAM-B3LYP | 0.891 / 0.061 / 0.048 / 0.001 | 0.911 / 0.055 / 0.032 / 0.002 | 0.106 |
| An-mP | PBE0 | 0.269 / 0.168 / 0.557 / 0.005 | 0.906 / 0.060 / 0.031 / 0.003 | 0.719 |
| Py-mP | CAM-B3LYP | 0.585 / 0.162 / 0.249 / 0.004 | 0.628 / 0.202 / 0.163 / 0.007 | 0.338 |
| Py-mP | PBE0 | 0.182 / 0.173 / 0.638 / 0.007 | 0.719 / 0.175 / 0.099 / 0.008 | 0.763 |

Ph-mP and Na-mP retain core-dominated S1 hole density under both functionals, but PBE0 transfers substantially more electron density toward the appendage/linker and increases the interfragment contribution. An-mP changes most: CAM-B3LYP gives an anthracenyl-local S1, whereas PBE0 gives a core/linker-to-anthracenyl excitation. Py-mP is appendage-weighted with CAM-B3LYP but strongly core-hole-to-pyrene-electron mixed under PBE0. Cross-method AO transition-density tracking maps the CAM S1 most strongly to PBE0 S1 in Ph, Na, and Py (overlap² 0.853, 0.714, and 0.643); for An the best match is PBE0 S2 (0.510), only modestly above the match to PBE0 S1 (0.453). This is evidence of method-sensitive state mixing rather than a stable root-number correspondence.

## Triplets and candidate upper-state connections

ΔE is E(Tn)−E(S1), so negative values are below S1. “Nearest” is the triplet of smallest absolute vertical energy difference in the sampled window. “Best upper overlap” is the Tn (n>1) with largest squared S1 transition-density overlap; it need not be the closest in energy.

| Molecule | Method | T1 (eV), ΔE(T1−S1) | Nearest Tn (eV), ΔE, overlap² | Best upper-overlap Tn (eV), ΔE, overlap² |
|---|---|---:|---:|---:|
| Ph-mP | CAM-B3LYP | 3.029, −1.070 | T6 4.022, −0.077, 0.002 | T3 3.712, −0.387, 0.186 |
| Ph-mP | PBE0 | 2.850, −0.856 | T5 3.796, +0.090, 0.031 | T2 3.265, −0.441, 0.061 |
| Na-mP | CAM-B3LYP | 2.962, −1.140 | T7 4.058, −0.044, 0.025 | T2 3.094, −1.008, 0.219 |
| Na-mP | PBE0 | 2.823, −0.826 | T5 3.657, +0.008, 0.003 | T3 3.325, −0.325, 0.113 |
| An-mP | CAM-B3LYP | 2.111, −1.614 | T5 3.726, +0.001, 0.001 | T2 3.086, −0.639, 0.031 |
| An-mP | PBE0 | 2.018, −1.292 | T3 3.304, −0.007, 0.276 | T3 3.304, −0.007, 0.276 |
| Py-mP | CAM-B3LYP | 2.397, −1.442 | T8 3.846, +0.007, 0.0004 | T2 3.064, −0.775, 0.183 |
| Py-mP | PBE0 | 2.287, −1.031 | T3 3.261, −0.057, 0.151 | T2 2.874, −0.444, 0.320 |

The spatial evidence explains which pairings are plausible. Ph-mP’s upper T3/T2 states are predominantly core-local, sharing part of S1’s core character, whereas the closest-energy states are weakly similar and T6 is mainly N-tolyl-local. Na-mP has core-local T2/T3 states, but its almost resonant PBE0 T5 is also core-local while its S1 electron distribution is substantially more appendage/linker mixed; its transition-density overlap is only 0.003. In An-mP, CAM-B3LYP T1 and S1 both reside on anthracenyl (overlap² 0.808) but are separated by 1.614 eV. Near-degenerate CAM T5 is core-local and dissimilar; T6 is appendage-local but has essentially zero transition-density overlap. PBE0 T3 instead lies within 0.007 eV of S1 and combines a core-heavy hole with electron density on anthracenyl (overlap² 0.276). In Py-mP, the near-degenerate CAM T8 mixes pyrene and core density but is essentially orthogonal to S1 in transition-density space; the extended T9–T16 window revealed no more similar high triplet. PBE0 T2/T3 have more related core/appendage character, but one is 0.444 eV below and the other is a core-local state 0.057 eV below S1.

Thus, all four have low triplets strongly localized on the aromatic appendage under at least one functional, but the minimum triplet is generally much lower than S1. Higher triplets could provide state-manifold routes, especially the An-mP PBE0 T3 case and core-shared states in Ph/Na, yet these candidate connections are not uniformly retained across functionals. No particular route can be called dominant from these calculations.

## Aromatic substitution effect and interpretation limits

Changing phenyl to naphthyl, anthracenyl, or pyrenyl alters the low-energy state manifold rather than simply shifting a fixed state down in energy. Appended-group-local S1/T1 contributions are visible for An-mP and Py-mP in CAM-B3LYP; Na-mP also has an appended-group-local CAM-B3LYP T1, while Ph-mP’s lowest triplet is core-dominated. In contrast, Na-mP S1 is core-hole-dominated in both methods, with PBE0 adding pronounced transfer toward the naphthyl/linker region. For Ph-mP and Py-mP, PBE0 increases core-to-appendage mixing relative to CAM-B3LYP. The same substitution can therefore change both energy placement and whether a candidate triplet is local, core-local, or interfragment. CAM-B3LYP/PBE0 differences, especially for An-mP, prevent a justified strict ordering or one universal pathway explanation.

The squared transition-density overlap is a structural similarity diagnostic only. A nonzero value does not establish SOC, nonadiabatic coupling, a transition rate, or actual population transfer. The calculation contains no solvent, relaxed excited-state geometry, vibronic/temperature treatment, trajectories, or kinetics. The experimental THF context is not evidence for these isolated-molecule vertical assignments.

One analysis issue was corrected before interpretation: the first Ph-mP fragment partition used map IDs 1–6 for the appended group, while the supplied phenyl group is map IDs 31–36. The first spatial assignment was withdrawn and recalculated from the atom-mapped identity. This changes spatial contributions, not energies or oscillator strengths. A first key-summary program also failed on a missing mapping key and yielded no scientific values; its corrected run is distinguished in the structured records.

## Traceable files

- Structured output: `report/results.json`.
- Full per-state energies, oscillator strengths, normalized Ω matrices, marginals, transition-overlap tracking, and atom-map groups: `outputs/execution_jobs/job_57337da211054653a08f08110601bfaa/outputs/final_evidence.json`.
- Compact key-state table: `outputs/execution_jobs/job_57337da211054653a08f08110601bfaa/outputs/key_states.csv`.
- Per-molecule corrected comparison records: `outputs/execution_jobs/job_4f5744b7115243db88a1b073728f9f56/outputs/comparison.json` (Ph), `outputs/execution_jobs/job_79dba4b5c65e4ecea64ec707715f8b87/outputs/comparison.json` (Na), `outputs/execution_jobs/job_7a088989e5c94e4a80536f988e25394c/outputs/comparison.json` (An), and `outputs/execution_jobs/job_4b01f068bb484867a25d525ce88d828d/outputs/comparison.json` (Py).
- Raw optimized geometries, ORCA outputs, PySCF response records, transition matrices, and analysis code are linked with SHA-256 hashes in `report/results.json`.
