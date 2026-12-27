# Ground-state electronic structure, bonding, and oxidation-state interpretation of the full nickel complex

## Conclusion

The calculations support a **low-spin, effectively closed-shell singlet** for the isolated, neutral, 165-atom `C87H72Cl2N2NiO` molecule with both axial chlorides retained. At the common GFN2-xTB singlet geometry, the B3LYP-D4/def2-SVP triplet, quintet, and septet single-determinant solutions lie **+33.6647, +74.3788, and +120.6849 kcal mol−1** above the RKS singlet. At the subsequently optimized singlet geometry, the triplet remains **+34.6023 kcal mol−1** above RKS. Ordinary UKS, a deliberately frontier-mixed UKS singlet, and a singlet initialized by flipping Ni spin in triplet orbitals all return effectively spin-pure, RKS-like solutions; no lower broken-symmetry solution was found along these paths.

The preferred **formal valence bookkeeping is low-spin Ni(II), approximately d8, with a dianionic carbaporphyrin/macrocyclic ligand and two chloride anions**: `Ni(II) + macrocycle(2−) + 2 Cl− = 0`. This is the simplest self-consistent closed-shell account of the supplied `N2C2` equatorial donor set and axial `Cl2` set. The actual density is strongly metal–ligand shared: Ni–C bonding has the largest two-center IBO sharing and BCP density, Ni–Cl is polar/covalent with Cl-dominated bond orbitals, and Ni–N is more donor-dominated. Fractional charges and gross orbital populations do **not** measure an integer physical oxidation state. Thus Ni(II) is the supported formal model, not a uniquely observed physical oxidation state; ligand-centered covalency and possible multideterminant valence-tautomer descriptions limit any stronger claim.

## 1. Identity, geometry construction, and refinement

The supplied adjacency contains 165 atoms and 185 edges. Ni(1) is bonded to Cl(3), Cl(5), N(7), N(9), C(49), and C(59), so the coordination environment is six-coordinate `Cl2/N2C2`, **not** an `N4` porphyrin donor set. O(75) is bonded to C(91); N(7) and N(9) carry no attached hydrogens. The original atom order is retained throughout.

The input has no coordinates or bond orders. `code/build_complex4.py` therefore constructed a trial geometry by RDKit distance geometry. Ni and Cl were removed only while embedding the organic framework, then restored at their original indices; Ni was placed at the equatorial-donor centroid and two trans chlorides initially at 2.50 Å. Alternating-bond and formal-charge assignments used in this step were construction hypotheses, not electronic results. Composition, connectedness, unique atom IDs, and the complete element sequence were checked (`job_7d209610b6484bea83d9a7db3a46411b`).

GFN2-xTB refinement supplied a common geometry for the state comparisons (`job_63ca37216ede4eb88985f9169e636ab2`). Independently optimized xTB triplet, quintet, and septet models used explicit `--uhf 2`, `--uhf 4`, and `--uhf 6`, respectively (`job_ac7e04476f8441099708ebb7e1401a68`, `job_049962b2b09f479490f0f64a2d74dc39`, `job_7cb97779b7b1458e909b58d2b1135906`).

A full, unconstrained B3LYP-D4/def2-SVP RKS optimization then converged with ORCA TightOpt (`job_e003ce2fda8848e8b3e66d402a5e74b0`), with final electronic energy **−5967.441579442808 Eh**. ORCA explicitly signaled convergence because the gradient criteria were overachieved and displacements reasonable. No Hessian was calculated, so this is not claimed as a frequency-certified minimum.

| Ni–donor distance (Å) | xTB common geometry | DFT optimized singlet |
|---|---:|---:|
| Ni–Cl3 / Ni–Cl5 | 2.16226 / 2.16201 | 2.22414 / 2.22413 |
| Ni–N7 / Ni–N9 | 2.00477 / 2.00414 | 2.00123 / 2.00194 |
| Ni–C49 / Ni–C59 | 1.89446 / 1.89424 | 1.91862 / 1.91921 |
| Cl–Ni–Cl angle | 168.607° | 173.216° |

The equatorial donors lie approximately 86–94° from a chloride axis. The short Ni–C distances, near-trans axial arrangement, and preserved all-atom geometry establish the structural coordination model, but the bonding interpretation below rests on orbital and density evidence rather than distances alone.

## 2. Electronic-state comparison

### Energy definition

All values are vertical single-determinant Kohn–Sham electronic energies including D4 dispersion, with charge 0, B3LYP/def2-SVP, def2/J, RIJCOSX, and TightSCF. Within each table,

`ΔE = E(state) − E(RKS singlet at that same geometry)`.

No zero-point, thermal, entropy, solvent, or free-energy correction is included. The tables at different geometries must not be mixed.

### Common xTB singlet geometry

| Description | Mult. | E (Eh) | ΔE (kcal mol−1) | ⟨S²⟩ | Hirshfeld Ni spin |
|---|---:|---:|---:|---:|---:|
| RKS singlet (`job_2cdee9e3044047a6884ac973b323b5a6`) | 1 | −5967.419621461701 | 0 | restricted | 0 |
| ordinary UKS singlet (`job_7a716370101744f6aac78dbb5308fbe1`) | 1 | −5967.419613592957 | +0.00494 | 0.000000 | 0.000000 |
| UKS triplet (`job_bb30969f7a1143e7bcb29fb26b2e5ebb`) | 3 | −5967.365973407487 | +33.66466 | 2.054238 | −0.027517 |
| UKS quintet (`job_e815a4dd77694fbf89c8b383ec62d40e`) | 5 | −5967.301091272248 | +74.37882 | 6.034414 | −0.042162 |
| UKS septet (`job_7834ca8760c749649559ea3d0984ec62`) | 7 | −5967.227297774290 | +120.68494 | 12.046411 | +1.160103 |
| 75° frontier-mixed UKS singlet (`job_5f42cb2ee4c640c5b7524630b2b0dd4f`) | 1 | −5967.419618658027 | +0.00176 | 0.000000 | +0.000116 |
| Ni-spin-flipped, `Ms=0` UKS singlet (`job_b96a129729b2456f9f5a7d7e58a64ac7`) | 1 | −5967.419607847108 | +0.00854 | 0.000000 | +0.000019 |

The tiny positive singlet differences are numerical/SCF-path differences, not distinct electronic states. The two deliberately broken-symmetry initializations are important because a conventional UKS singlet by itself is not a stringent broken-symmetry search.

The open-shell solutions are not clean metal-only spin states. Triplet and quintet Ni spin populations are near zero while substantial spin resides on macrocycle atoms and other ligand centers; the septet has only about one Hirshfeld spin on Ni. These states therefore include strong ligand spin participation. Their high energies exclude them as competitive **single-determinant ground-state solutions in this model**, but energetic ordering alone does not enumerate or exclude every valence-tautomer or multideterminant configuration.

### Optimized singlet geometry check

| Description | E (Eh) | ΔE (kcal mol−1) | ⟨S²⟩ | Hirshfeld Ni spin |
|---|---:|---:|---:|---:|
| RKS singlet (`job_6a85cda2e4944fc0a024b59aa1e19c18`) | −5967.441579639459 | 0 | restricted | 0 |
| UKS triplet (`job_92ab61e1a58745a58bd84f0871f9abdb`) | −5967.386437383646 | +34.60229 | 2.055110 | −0.030597 |
| frontier-mixed UKS singlet (`job_f4a66abdaa1a4239be45a233746f9d7a`) | −5967.441578361707 | +0.00080 | 0.000000 | +0.000189 |

The large singlet–triplet gap survives DFT refinement. This is still a finite set of same-geometry vertical comparisons, not a fully relaxed spin-energy surface.

## 3. Direct bonding evidence

Unless stated otherwise, the following analyses use the converged RKS singlet at the common xTB geometry. They diagnose the electronic structure of the preferred state; they have not been repeated at the DFT-optimized geometry.

### 3.1 Canonical orbitals: ligand frontier and mixed acceptor channels

Native ORCA GBW data were exported with MO coefficients, basis shells, occupations, energies, and the AO overlap matrix (`job_fe1fea9afcce4aae8b732c05a53adfce`). The managed coefficient analysis verified 165 atoms, charge 0, multiplicity 1, 1687 AOs/MOs, and 339 doubly occupied orbitals (`job_6ac4b6644f7542e3b2c7a91276affb15`). Gross AO populations were calculated directly as elementwise `(C S) * C` and summed by atom/shell.

The HOMO (zero-based 338) and LUMO (339) are overwhelmingly ligand-centered: Ni contributes only **0.1049%** and **0.0450%**, respectively. Their KS gap is **0.07527317 Eh = 2.04829 eV**. LUMO+1 also remains ligand-dominated. In contrast, LUMO+2 (341) has **42.412% Ni** (39.192% Ni d), **19.105% Cl3**, and **19.155% Cl5**, with further C49/C59 participation. Orbital 345 has **43.419% Ni** (40.168% Ni d), about **17.03% on each of C49/C59**, and **5.31/5.33% on N7/N9**. Thus the low virtual space contains distinct, strongly mixed axial Ni–Cl/C and equatorial Ni–C/N acceptor channels; the electronic model is not a set of noninteracting ions.

The occupied Ni-d gross Mulliken sum is **8.31321**. It is compatible in broad terms with a filled, low-spin d-dominated manifold but is partition-dependent and is **not** a formal d-electron count.

### 3.2 IAO/IBO localized occupied orbitals

All 339 occupied RKS orbitals were localized by IAO/IBO (`job_5f65b06bafb44f62acedca44b2d77eb4`). The localization converged after iteration 5 and reported 118 strongly local MOs, 191 two-center bond MOs, and 30 delocalized MOs. Direct analysis of the exported localized coefficients gave a maximum normalization deviation of `3.80×10−13` (`job_e49d08b2ab104dd09e2e9e537adabd74`).

| LMO (zero-based) | Principal contact | Ni gross | Ni d gross | Donor gross |
|---:|---|---:|---:|---:|
| 118 | Ni–Cl3 | 0.30560 | 0.14621 | Cl3 0.68232 |
| 120 | Ni–Cl5 | 0.30584 | 0.14684 | Cl5 0.68182 |
| 121 | Ni–N7 | 0.17102 | 0.04011 | N7 0.81797 |
| 123 | Ni–N9 | 0.17105 | 0.04020 | N9 0.81795 |
| 163 | Ni–C49 | 0.55307 | 0.39251 | C49 0.48093 |
| 179 | Ni–C59 | 0.55278 | 0.39213 | C59 0.48141 |

These are direct occupied-orbital observations. **Ni–C** bonds have the strongest two-center sharing of these contacts. **Ni–Cl** bonds are genuine two-center orbitals but strongly Cl-dominated, consistent with polar/covalent axial bonds rather than either pure ionic contacts or equal covalent sharing. **Ni–N** bonds are predominantly N-based donor orbitals with smaller Ni participation. Three additional predominantly Ni-d valence LMOs (9, 10, 11) have Ni gross populations 0.98478, 0.98298, and 0.97045.

The values are Mulliken gross populations of localized orbitals, not IAO atomic charges or integer electron assignments. Off-diagonal overlap terms are included, so pair sums can locally exceed one. Localized-orbital energy labels are not canonical KS eigenvalues and were not used as excitation energies.

### 3.3 QTAIM bond paths

A WFX density was exported from the same RKS wavefunction (`job_d9fd23e16e5c4127987854c58b9ce6df`). A Ni-centered, clipped Critic2 search used a 2.7 Å sphere, native WFX interpolation, density cutoff 0.05 a.u., and gradient tolerance `10−5`. Explicit gradient-path tracing (`job_78e9751fa7884ac7bc623ccae817afd1`) connects Ni to all six donors, not merely to geometrically nearby points:

| Verified bond path | CP | ρ (e bohr−3) | ∇²ρ (e bohr−5) |
|---|---:|---:|---:|
| Ni–C49 | 176 | 0.13068298 | +0.15841214 |
| Ni–C59 | 175 | 0.13074548 | +0.15867304 |
| Ni–Cl3 | 178 | 0.08476925 | +0.28208477 |
| Ni–Cl5 | 177 | 0.08482502 | +0.28194638 |
| Ni–N7 | 180 | 0.08253865 | +0.44150709 |
| Ni–N9 | 179 | 0.08266367 | +0.44229593 |

The largest candidate gradient norm is about `2.49×10−6 a.u.`. Ni–C has appreciably greater BCP density than Ni–Cl or Ni–N, reinforcing the IBO result. Positive Laplacians do not imply absence of bonding; conversely, a BCP by itself does not determine formal valence. The orbital and topology evidence is therefore used together.

A preceding whole-molecule Critic2 run found 2811 critical points but an alternating sum of −2481 rather than 1. It is **not accepted as validated global topology**. The reported paths are explicitly scoped to the local clipped search, for which a complete-molecule Morse sum is not applicable.

### 3.4 Population analyses: useful descriptors, not oxidation states

Mayer bond orders at the common geometry are Ni–Cl3/Cl5 **0.8793/0.8798**, Ni–N7/N9 **0.5359/0.5359**, and Ni–C49/C59 **0.9622/0.9624**. They support the contact ordering but do not replace the direct orbital and density evidence above.

Ni partial charges vary sharply with the partition:

| Partition | Ni charge |
|---|---:|
| Mulliken | −0.162443 |
| Löwdin | −0.070525 |
| Hirshfeld | +0.057274 |
| MBIS | +0.920542 |
| IAO | +1.142726 |
| Mayer | −0.1624 |

For context, IAO gives Cl3/Cl5 −0.43934/−0.43794, N7/N9 −0.31322/−0.31330, and C49/C59 −0.15729/−0.15715. Hirshfeld integrates 338.999989565 alpha and beta electrons in the RKS common-geometry state. Mayer Ni total valence is 4.9471; that quantity is not an oxidation state.

## 4. Formal valence and physical oxidation-state interpretation

The closed-shell state, filled low-spin d-dominated channels, two axial chloride donors, and an equatorial ligand with two anionic N-type donors and two strongly interacting carbon donors are consistently bookkept as **Ni(II)/macrocycle(2−)/2Cl−**. This assignment also explains the overall neutral composition without introducing ligand radicals. “Approximately d8” refers to the formal low-spin Ni(II) starting description, while the calculated density contains substantial metal–ligand mixing.

This account should not be replaced by rounding any one atomic charge to an integer. Nor should IBO electrons be assigned by a simple maximum-atom rule: such an exploratory diagnostic applied valence counting to core as well as valence orbitals and produced nonsensical values; it is withdrawn and excluded from the conclusions. The valid LMO orbital populations remain evidence for bonding polarity and sharing.

The computations therefore support Ni(II) as the **preferred formal oxidation-state model**, while not establishing a unique experimentally observable physical Ni oxidation state. The strong ligand participation in occupied/virtual orbitals and ligand-dominated spin in competing states demonstrate why formal metal valence and the delocalized quantum state must be distinguished. A definitive physical oxidation-state measurement would require suitable observables and/or a broader multireference ligand-redox treatment beyond this study.

## 5. Corrections and withdrawn exploratory hypotheses

- Early Action-batch items labelled as open-shell xTB states were actually submitted with shared multiplicity 1. Those open-shell-labelled results are withdrawn. The native xTB jobs with explicit `--uhf` settings supersede them.
- Initial RDKit alternating-bond/valence construction attempts failed and were revised. The successful organic-framework embedding with explicit Ni/Cl restoration is the retained model; its trial Lewis charges are not final assignments.
- Early population parsers mixed shell-resolved rows with charge tables or truncated tables. Those population summaries are superseded by the exact-column compact analysis `job_ec66f1e688664bb68d6bd0a1ca5d9e0b`.
- The invalid maximum-atom/core-inclusive formal oxidation-state diagnostic in `complex4_lmo_summary.json` is withdrawn. Only its direct LMO population fields are used.
- The full-molecule QTAIM topology is withdrawn as a global analysis because its completeness sum failed; the six explicitly traced local Ni bond paths are retained.
- No failed construction, parsing, or QTAIM attempt was silently converted into a successful scientific result.

## 6. Limitations and scope

1. Ground-state ordering is established for the tested single-determinant B3LYP-D4/def2-SVP descriptions in the isolated molecule. It is not an exhaustive conformational, broken-symmetry, valence-tautomer, or multireference search.
2. The comprehensive state table and all detailed IBO/QTAIM/canonical-orbital bonding analyses use the common xTB singlet geometry. RKS/triplet/frontier-mixed singlet checks were repeated at the optimized DFT singlet geometry, but state-specific DFT relaxation and higher-spin checks there were not performed.
3. No vibrational Hessian was computed; the optimized structure is not frequency-certified. Energies are electronic, not free energies.
4. No systematic functional, basis-set, relativistic, solvation, or multireference sensitivity study was completed. Quantitative gaps carry no claimed error bars.
5. QTAIM connectivity is local and clipped, with the stated density cutoff; it is not a validated complete-molecule topology.
6. Atomic/orbital populations and Mayer indices are partition-dependent descriptors. Positive Laplacians are not interpreted as “no bond,” and bond paths are not equated with integer valence.
7. Water-reactivity pathways, aromaticity, complete spectroscopy, kinetics, and rates were outside scope and were not calculated.

## Evidence index

The compact validated sources are:

- `outputs/execution_jobs/job_6f1fbe7333c04af0b46fe37163fba303/outputs/complex4_final_evidence.json` — identity, geometry, state energies/populations, canonical orbitals, IBOs, IAO charges, and QTAIM data.
- `outputs/execution_jobs/job_b778f6f4db6841f99050c0fab1dba000/outputs/complex4_final_state_addendum.json` — terminal Ni-spin-flip result and optimized-geometry RKS/triplet/frontier-mixed checks.
- Native logs and final structures are linked by stable artifact IDs in `report/results.json`; the large logs and wavefunctions remain at their original execution paths.
