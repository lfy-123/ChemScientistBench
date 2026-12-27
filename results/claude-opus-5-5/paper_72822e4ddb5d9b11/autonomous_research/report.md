# Ground-State Electronic and Bonding Model for the Nickel Complex C87H72Cl2N2NiO ("complex4")

## Direct answer

The isolated neutral molecule is a **closed-shell singlet ground state (S = 0, multiplicity 1)**. At r2SCAN-3c/def2-mTZVPP the optimized triplet lies **27.1 kcal/mol (113.2 kJ/mol, 1.17 eV)** above the closed-shell singlet, and a broken-symmetry (FlipSpin, Ms = 0) unrestricted calculation relaxes back to the identical closed-shell solution (ΔE ≈ 0.000 kcal/mol, ⟨S²⟩ = 0.000). GFN2-xTB independently reproduces the ordering (singlet lower by 27.4 kcal/mol).

The **formal oxidation-state bookkeeping gives Ni(IV)**: the carbaporphyrin-type macrocycle acts as a dianionic ligand ([C87H72N2O]²⁻, its two anionic donor centers being the metal-bound carbons C49/C59 as carbanion lone-pair donors in the Kekulé-consistent assignment, with N7/N9 neutral imine-type donors) and the two axial ligands are chloride anions, so Ni + (−2) + 2 × (−1) = 0 requires Ni(IV). The **calculated electronic structure does not support a physical Ni(IV) charge**: the Loewdin charge on Ni is only +0.34 (Mulliken −1.04), and the Ni d-shell population is ≈ 8.50 e (Loewdin; 8.44 e Mulliken), i.e. a near-d⁸ count rather than d⁶. The molecule is therefore best described as a **closed-shell, strongly covalent Ni–carbaporphyrin organometallic in which the formal Ni(IV) label reflects a non-innocent dianionic macrocycle, while the metal-centered electron count is Ni(II)-like**.

## Workflow, software, and parameters

| Stage | Software | Method | Key settings |
|---|---|---|---|
| 3D model from adjacency | RDKit (managed `core` runtime), NumPy | Blossom maximum matching (Kekulé) + ETKDGv3 embedding + UFF | 24 conformers, seed 20261213; conformer chosen for planar regular N2C2 cavity; Ni placed at donor centroid, two Cl on the cavity normal at ±2.25 Å |
| Spin-state prescreen + starting geometries | xTB 6.7.1 | GFN2-xTB tight optimization | charge 0; uhf = 0 (singlet) and uhf = 2 (triplet); 8 cores |
| DFT geometry optimization (both states) | ORCA 6.1.1 | r2SCAN-3c composite (meta-GGA + D4 + gCP), RKS (S0) / UKS (T1) | Opt TightSCF SlowConv DefGrid2; %maxcore 6000/5500 MB; 16 cores |
| Broken-symmetry singlet test | ORCA 6.1.1 | UKS r2SCAN-3c single point at the S0 geometry | FlipSpin over the ligand π atoms, FinalMs 0, 12 cores |
| Evidence extraction | managed `core` Python runtime | Parsing/arithmetic only | Reads all native logs/geometries; writes consolidated JSON |

All calculations: gas phase, isolated molecule, charge 0, no solvation, no ZPE/thermal terms — state ordering is a 0 K electronic-energy comparison. No temperature applies to these energy differences.

## Required result 1 — Ground-state spin/electronic description

Energies are ORCA `FINAL SINGLE POINT ENERGY` values at each state's own converged stationary point (electronic energy, r2SCAN-3c, def2-mTZVPP composite basis; reference: the S0 electronic energy).

| State | Energy (Eh) | ΔE vs S0 |
|---|---|---|
| Closed-shell singlet (RKS) | −5971.642261 | 0 |
| Broken-symmetry singlet (UKS, Ms 0) | −5971.642261 | +0.000 kcal/mol (1.1e-7 Eh) |
| Triplet (UKS) | −5971.599133 | +27.06 kcal/mol (+113.2 kJ/mol; +1.17 eV) |

Quantitative state evidence distinguishing the credible alternatives:

- **Triplet alternative:** 27.06 kcal/mol higher at DFT (27.39 kcal/mol at GFN2-xTB); ⟨S²⟩ = 2.062 (clean triplet, contamination 0.06); its unpaired-electron density is **delocalized over the ligand π framework** (largest Loewdin spin populations at ORCA atom indices 68, 60, 82, 17, 74 = atom_ids 69, 61, 83, 18, 75, including the meso carbonyl oxygen), while Ni itself carries −0.03 (Loewdin; Mulliken −0.067). The triplet is therefore a ligand-π triplet, not a Ni-centered d–d triplet — consistent with a filled, paired Ni d shell in the ground state.
- **Open-shell (diradical/broken-symmetry) singlet alternative:** the FlipSpin/Ms = 0 calculation collapses to ⟨S²⟩ = 0.000 and an energy equal to the restricted closed-shell solution, so no antiferromagnetically-coupled ligand diradical singlet exists below it at this level.
- **Single-reference character:** both the closed-shell convergence and the BS collapse indicate single-reference character. A quantitative CCSD(T) T1 diagnostic could not be obtained (see limitations).

Scope of the conclusion: finite molecule, fixed composition/connectivity, gas phase, 0 K electronic energies, r2SCAN-3c level. It assigns the lowest state among the spin manifolds actually computed (singlet, triplet, broken-symmetry singlet); higher spin multiplicities (quintet, etc.) are not separately computed but are implausible given the closed-shell gap and filled d shell.

## Required result 2 — Coordination environments and bonding character

The macrocycle supplies an N2C2 equatorial donor set: two nitrogens (N7, N9; three-coordinate, no attached H — pyrrolic-type/imine-type N within the conjugated macrocycle) and two carbons (C49, C59; bonded to two ring carbons plus Ni, no H — organometallic C donors). Two chlorides (Cl3, Cl5) occupy the axial sites. The meso carbonyl (C91=O75, 1.230 Å in S0; C91 also bonded to C40 and C42) is part of the conjugated framework, not a metal donor.

Optimized geometry (r2SCAN-3c, S0; triplet values in parentheses differ only slightly):

- Ni–N7/N9 = 1.989 Å (1.977); Ni–C49/C59 = 1.920 Å (1.915); Ni–Cl3/Cl5 = 2.232/2.233 Å (2.236/2.237); Cl–Ni–Cl = 172.9° (170.0°); Ni displacement from the N2C2 plane = 0.001 Å. The four equatorial donors sit at 1.91–2.00 Å from the cavity centroid. Overall: a pseudo-octahedral C2-symmetric six-coordinate environment with a nearly planar equatorial macrocycle and near-linear axial Cl–Ni–Cl.

Electronic representation used for the bonding analysis: converged Kohn–Sham density, analyzed through (i) Loewdin/Mulliken atomic and reduced-orbital populations, (ii) Mayer bond orders in the Ni coordination sphere, cross-checked with (iii) GFN2-xTB Wiberg bond orders. These indices are read together with bond lengths and spin/charge distributions, not as bond orders per se.

Bonding character by environment (S0 values):

| Bond | Mayer BO (ORCA) | WBO (xTB) | Length (Å) | Interpretation |
|---|---|---|---|---|
| Ni–Cl3 / Ni–Cl5 | 0.977 / 0.962 | 0.716 | 2.232 / 2.233 | anionic chloride σ-donation to Ni with appreciable covalent admixture; Cl Loewdin charge ≈ −0.12 (Mulliken −0.32) confirms largely halide-like charge retained on Cl |
| Ni–N7 / Ni–N9 | 0.647 / 0.647 | 0.520 | 1.989 | weaker donor bond than either Ni–C or Ni–Cl; N retains negative Loewdin population (−0.67), consistent with neutral imine-type lone-pair donation within a conjugated macrocycle |
| Ni–C49 / Ni–C59 | 1.005 / 0.999 | 0.810 | 1.920 | near-single-bond covalent organometallic Ni–C σ bonds — the strongest equatorial interactions, shortest bonds, and the signature of carbanion-type carbon donors engaging in genuine two-electron C→Ni σ bonds with metal→ligand π back-donation |

Supporting orbital-resolved evidence: the Ni d-shell reduced populations (Loewdin, S0) are dz² = 1.652, dxz = 1.765, dyz = 1.688, dx²−y² = 1.809, dxy = 1.581 (total 8.496). All five d orbitals are heavily occupied and paired — there is no low-occupancy d hole pattern of a genuine Ni(IV) (d⁶) center, and the equatorially-directed dx²−y² (1.81) and axially-directed dz² (1.65) participate in the σ framework with the C and Cl/N donors. Ni Mayer total valence = 5.18, compatible with six occupied coordination interactions of partial order.

The triplet state's spin density (top sites C69, C61, C83, C18, O75 atom_ids) confirms that the frontier π system, including the meso carbonyl, is the magnetically active manifold — not the metal. This identifies the equatorial macrocycle, through its carbon donors and conjugated π system, as the electronically non-innocent participant in metal bonding.

## Required result 3 — Formal valence account vs fractional populations

Formal bookkeeping (integer charges, fixed connectivity, neutral total charge):

- Two axial chlorides: 2 × Cl⁻ → −2.
- Macrocycle [C87H72N2O]: a dianion → −2. In the Kekulé-consistent valence assignment produced during model construction (perfect matching, no radical sites), the two anionic donor centers of the macrocycle are the metal-bound carbons C49 and C59, each carrying a lone pair formally treated as a carbanion; the nitrogens N7/N9 are neutral imine-type donors. (Equivalently, one may distribute the macrocycle's −2 over other donor centers; the sum, and hence the metal oxidation number, is unchanged.)
- Charge balance: Ni + (−2) + (−2) = 0 → **formal nickel oxidation state +IV** (d⁶ in the ionic picture).

Calculated electronic structure vs that bookkeeping:

- Ni Loewdin atomic charge = +0.337 (Mulliken −1.043): the actual metal charge is ~0.3e positive, not +4.
- Ni d-shell population = 8.496 e (Loewdin) / 8.438 e (Mulliken): near d⁸, i.e. an electron count associated with Ni(II), not the d⁶ of ionic Ni(IV).
- The two Ni–C bonds carry Mayer orders ≈ 1.0 with short 1.92 Å distances: true covalent organometallic bonds. The formal "C⁻ → Ni(IV)" ionic picture is instead realized as strongly shared electron density between C49/C59 and Ni, with the macrocycle π system (including the C91=O75 carbonyl) accepting back-donation — precisely the behavior of a non-innocent ligand.

Thus formal charge counting and fractional orbital populations deliberately disagree: the +IV label is a connectivity-based convention, while the density partition shows the ligand shares nearly two full electron pairs with the metal, leaving Ni with a Ni(II)-like d count.

## Required result 4 — Physical nickel oxidation state and its limits

The electronic evidence supports the following bounded statement:

1. The ground state is diamagnetic and closed-shell with a filled Ni d shell (≈ 8.5 e); any physical oxidation-state description must be compatible with zero Ni-centered spin.
2. The metal charge is small and positive in Loewdin partitioning (+0.34) — far from +4 — and the d count is Ni(II)-like. The formal Ni(IV) assignment is therefore an artifact of treating the macrocycle as a closed-shell dianion with localized integer charges.
3. The two covalent Ni–C(49/59) bonds and the conjugated, carbonyl-containing π framework make the ligand non-innocent: the electrons that the ionic model removes from Ni are in fact shared in C→Ni σ donation and Ni→π back-donation. The evidence therefore identifies the physical oxidation state as **between +II and +IV, closer to Ni(II)-like metal-centered electron count, with the formal +IV retained only as bookkeeping**.

Supported limitations of this determination:

- Atomic-charge partitioning is scheme-dependent (Loewdin +0.34 vs Mulliken −1.04 for Ni); the d-shell populations from both schemes agree (8.44–8.50 e), so the d-count conclusion is the robust part, the exact metal charge is not.
- No NBO/NPA or redox-active-space (CASSCF/NEVPT2) analysis was run; a quantitative multireference/ligand-radical diagnostic (DLPNO-CCSD(T) T1) was attempted three times at two basis levels and each run was killed at the 48 GB job memory ceiling (peak process-group RSS ≈ 200–238 GB) — the diagnostic remains unobtained rather than approximated.
- Gas phase, 0 K, no solvation/counterion/packing effects; no relativistic scalar corrections (small at this level for Ni 3d); no ZPE/thermal terms.
- The model geometry was constructed from identity/adjacency (ETKDG + UFF), then fully relaxed at GFN2-xTB and r2SCAN-3c; the final states are stationary points of those potentials, not crystal-derived structures.

## Action sequence and important intermediate results

1. Adjacency analysis: Ni (atom_id 1) has six neighbors — Cl3, Cl5, N7, N9, C49, C59; C91 carries the only O (meso carbonyl). Heavy-atom valences are consistent with a fused dicarbaporphyrinoid macrocycle with four meso-aryl groups (building-block atoms with 3 heavy neighbors + CH3 caps).
2. Managed model build: maximum matching assigned 34 formal double bonds with zero unmatched π candidates; both C49/C59 flagged as lone-pair (formally anionic) donors → ligand treated as dianion; best of 24 ETKDG conformers has donor-plane singular value 6e-5 Å and donor–centroid radii 1.96–1.99 Å; Ni placed in-plane at the centroid and both Cl along the cavity normal at 2.25 Å with no clashes.
3. GFN2-xTB tight optimizations converged (56 cycles singlet, 68 cycles triplet): E(S0) = −247.243386 Eh (gap 1.022 eV), E(T1) = −247.199730 Eh (gap 0.219 eV) → singlet favored by 27.39 kcal/mol; Ni coordination metrics nearly identical in both states.
4. ORCA r2SCAN-3c optimizations converged for both states (HURRAY; normal termination; SCF converged): E(S0) = −5971.642261 Eh; E(T1) = −5971.599133 Eh, ⟨S²⟩ = 2.062 → ΔE(T1−S0) = +27.06 kcal/mol.
5. ORCA broken-symmetry singlet (FlipSpin ligand π, FinalMs 0) at the S0 geometry converged to ⟨S²⟩ = 0.000 with E = −5971.642261 Eh, identical to the closed-shell solution → no diradical singlet.
6. Three DLPNO-CCSD(T) attempts (S0 def2-SVP/def2-TZVP-mixed, S0 and T1 with def2-TZVP on Ni/Cl over def2-SVP light atoms) all failed by memory-limit kill; recorded as failed attempts, not evidence.
7. Managed extraction program consolidated all energies, populations, bond orders, and geometries into `complex4_evidence_v2.json`.

## Output files

- Report: `report/report.md`; structured results: `report/results.json`
- Starting structure: `outputs/execution_jobs/job_355341d3626e4b7b8e786507094893ba/outputs/complex4_start.xyz`
- Build summary: `outputs/execution_jobs/job_355341d3626e4b7b8e786507094893ba/outputs/complex4_build_summary.json`
- xTB singlet/triplet logs: `outputs/execution_jobs/job_6e5d49d14c31450591297e55538c4051/stdout.log`, `outputs/execution_jobs/job_c5e8becff7f74dd6aa096c39f1f8d312/stdout.log` (with `wbo` bond-order files in the same directories)
- r2SCAN-3c S0 log/geometry: `outputs/execution_jobs/job_85baa6a5dfc74386be85c50e1c19d60b/stdout.log`, `.../input.xyz`
- r2SCAN-3c T1 log/geometry: `outputs/execution_jobs/job_878e9b1aa57b457fbe3eb7fe259a4e82/stdout.log`, `.../input.xyz`
- Broken-symmetry singlet log: `outputs/execution_jobs/job_ea76fd3344ac4422b4a2574a8e7cc468/stdout.log`
- Consolidated evidence: `outputs/execution_jobs/job_eafded6ed912487881f11ae3de58221c/outputs/complex4_evidence_v2.json`
- Authored inputs/programs: `code/build_model.py`, `code/extract_evidence.py`, `code/c4_r2scan3c_opt_S0.inp`, `code/c4_r2scan3c_opt_T1.inp`, `code/c4_r2scan3c_bs_singlet.inp`

Withdrawn exploratory hypothesis (distinct from final assertions): the initial bond-pattern survey considered treating all four equatorial donors as anionic (2 N⁻ + 2 C⁻), which would imply Ni(VI) by charge balance; that accounting is withdrawn as chemically indefensible and inconsistent with the constrained macrocycle charge (−2) that the neutral composition and Kekulé-consistent matching support. Similarly, a ligand-diradical/broken-symmetry singlet description was proposed and then rejected by the FlipSpin calculation. The final assertions are those in the Direct answer, Required results 1–4, and the identical conclusions recorded in `report/results.json`.
