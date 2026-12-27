# What accounts for the short Ir–Ir contact in the Ir₂(iminoxolene)₄ core?

**Direct answer.** In the complete neutral singlet Hap model (Ir₂(Hap)₄, C24H20Ir2N4O4, gas phase), the short Ir–Ir contact is a **genuine two-center Ir–Ir σ bond between two low-coordinate Ir centers**, and its length is governed jointly by (i) the strongly bound, redox-delocalized N,O-chelating ligand environment and (ii) the **relative azimuthal orientation of the two Ir(N,O)₂ coordination units**. At PBE0-D3BJ/def2-TZVP the stable staggered structure has **Ir–Ir = 2.4879 Å** with a **Mayer bond order of 0.927**; forcing the two units into eclipse lengthens the contact to **2.679 Å**, drops the bond order to **0.625**, and costs **23.3 kJ/mol**. The experimental Egan dimer (2.5584(4) Å, diamagnetic) is therefore qualitatively accounted for as an unsupported Ir–Ir single bond whose shortness is enabled by the chelating iminoxolene environment and a twisted (sterically relieved) arrangement of the two coordination units. The calculated distance is 0.070 Å shorter than experiment; only the qualitative account is transferred.

---

## 1. Model and scope

The supplied identity (`data/Hap_core_identity.json`) defines only composition and connectivity: two Ir atoms, each chelated by two bidentate N,O "Hap" ligands (C6H5NO, the iminoxolene-type unit of the Egan ligand). No coordinates, bond order, or oxidation-state assignment is supplied. Following the task scope I studied the **complete neutral singlet model in the gas phase**; full-Egan calculations, other spin states, explicit SOC, optical spectra, a complete orientation surface, and a unique experimental bond-order determination are out of scope. The experimental Ir–Ir distance of 2.5584(4) Å and the reported diamagnetism are treated as observations to interpret, never as fitting targets.

Because no coordinates were supplied, starting geometries were constructed deterministically (`code/build_hap_dimer.py`): two planar *cis*-bis(Hap) Ir units stacked along *z* (the putative Ir–Ir axis), with the inter-unit dihedral φ = O3–Ir1–Ir2–O27 as the controllable orientation coordinate (built at φ = 0°, 45°, 90°). Kabsch fitting of a planar *o*-iminoquinone-type ligand template onto the target Ir–O/Ir–N donor directions reproduced all 52 identity bonds with ≤0.011 Å error, and no inter-unit contact is shorter than the Ir–Ir distance itself.

## 2. Methods (action sequence, software, parameters)

| Stage | Software | Method / key parameters | Purpose |
|---|---|---|---|
| Build | Python/numpy 2.4.6 (`quantum` runtime) | Kabsch-fit ligand template; Ir–O 2.00 Å, Ir–N 2.01 Å, Ir–Ir 2.60 Å, bite 85.6° | starting geometries |
| Screen | **ORCA 6.1.1** (native jobs) | `! PBE0 D3BJ def2-SVP RIJCOSX Opt TightSCF`, PAL8, maxcore 4000, MaxIter 300 | 3 free optimizations + dihedral-constrained scan |
| Refine | **ORCA 6.1.1** | `! PBE0 D3BJ def2-TZVP RIJCOSX Opt TightSCF`, PAL16 | final structure (2 independent starts) |
| Hessian | **ORCA 6.1.1** | `! PBE0 D3BJ def2-TZVP RIJCOSX AnFreq TightSCF` | stationary-point proof + thermochemistry |
| Export/analyze | `orca_2json` + Python/numpy | MO coefficients, basis, S-matrix → Mulliken compositions, Ir–Ir overlap populations | bonding account |
| Parse | Python | log extraction of energies, geometries, Mayer bond orders | uniform scan table |

All calculations are neutral (charge 0), singlet, gas phase. Thermochemistry is reported at **298.15 K, ideal-gas 1 atm standard state** (ORCA defaults, QRRHO vibrational entropy), separately from electronic energies. Constrained optimizations fixed the O3–Ir1–Ir2–O27 dihedral with `%geom Constraints {D 2 0 1 26 <phi> C}` (zero-based ORCA indices). Every run was a managed native or analysis job; inputs, logs and outputs are preserved under `outputs/execution_jobs/<job_id>/`.

## 3. A stable structure (required result 1)

Two independent def2-TZVP optimizations (from the SVP φ = 72° and φ = 90° minima) converged to the **same staggered minimum**:

| quantity | value (TZVP) |
|---|---|
| E(el) | −1654.337560 Eh |
| Ir–Ir | **2.4879 Å** (2.4887 Å for the second start) |
| Mayer BO(Ir–Ir) | **0.927** |
| Ir–O (4×) | 1.997 Å (BO 0.657) |
| Ir–N (4×) | 1.922 Å (BO 0.934) |
| dihedral O3–Ir1–Ir2–O27 | 89.9° / 90.0° |
| C–O / C–N (ligand) | 1.3066 Å (BO 1.254) / 1.3532 Å (BO 1.308) |
| HOMO–LUMO gap | 2.566 eV |

The analytical Hessian gives **zero imaginary frequencies** (lowest genuine mode 9.9 cm⁻¹ — the soft torsion about the Ir–Ir axis), so this is a true minimum, not a saddle. Each Ir is five-coordinate: four donors in a distorted square plane with the metal displaced ≈0.19 Å toward the other Ir, and the Ir–Ir bond along the normal — a compressed square-pyramidal environment. Thermochemistry (298.15 K): ZPE 0.406897 Eh, H = −1653.901437 Eh, G = −1653.985438 Eh (G − E(el) = +0.352115 Eh).

Because the search is finite, this is reported as **the lowest minimum found**, not a proven global minimum.

## 4. Net metal–metal bonding account (required result 2)

From the actual wavefunction of the refined minimum (orca_2json export: 1192 basis functions, MO coefficients + overlap matrix; `outputs/analysis/mo_analysis_minA.json`):

- **σ(Ir–Ir) bond orbital** — occupied MO 105 (E = −0.3679 Eh): **89.3 % Ir** (44.6 % Ir1 + 44.7 % Ir2; 32.5 % Ir 5d on each) and 10.7 % ligand; Ir–Ir overlap population **+0.0959 per electron** (bonding). Both metals participate equally.
- **Occupied d set (MO 120–127)** — 23–76 % Ir, mostly 5d, slightly **Ir–Ir antibonding** (−0.008 to −0.018 per electron): these orbitals oppose the net bond weakly.
- **HOMO (MO 128)** — **94.5 % ligand** / 5.5 % Ir, slightly bonding (+0.022/e): the frontier occupied orbital is the redox-delocalized ligand π system.
- **Unoccupied contributions** — LUMO/LUMO+1 (67 % ligand, 33 % Ir, −0.038/e) and, just above them, **MO 131 = the Ir–Ir σ\*** (61.0 % Ir, 39.0 % ligand, **−0.0525/e**). The σ/σ* pair is split low in energy, a direct signature of the strong, short bond.
- **Net**: summed occupied Ir–Ir Mulliken bond population **+0.205**; Mayer BO 0.927. The bond is real but its descriptors are basis-dependent, so no unique integer bond order is claimed.
- **Ligand role**: the C–O (1.3066 Å, BO 1.254), C–N (1.3532 Å, BO 1.308) and ring alternation (1.375–1.418 Å) sit **between the aminophenolate and iminoquinone limits**, i.e. the ligands are redox-delocalized. Mulliken charges (Ir +0.54, O −0.44, N −0.25) are far from any integer ionic partition. The ligands therefore stabilize the low-coordinate Ir centers, mediate the covalent Ir–Ir interaction, and make formal oxidation-state labels (Ir(II)₂ vs Ir(0)₂) non-unique.

**Which interactions support or oppose the bond:** the axial dσ–dσ (with s/p) combination on the two Ir atoms builds the bond; ligand N/O donation stabilizes the low-coordinate centers and the ligand π system shares the frontier orbitals; against it act the weakly antibonding occupied d set, the low-lying σ* orbital, and — decisively for the geometry — the donor–donor and ring–ring repulsion across the axis when the units are eclipsed.

## 5. Finite orientation test (required result 3)

Relaxed dihedral scan at one consistent level (PBE0-D3BJ/def2-SVP), plus unconstrained optimizations from three starts:

| φ (deg) | type | ΔE (kJ/mol) | Ir–Ir (Å) | Mayer BO |
|---|---|---|---|---|
| 0 (eclipsed) | constrained opt | **+23.3** | 2.679 | 0.625 |
| 30 | constrained opt | +12.2 | 2.585 | 0.664 |
| 45 → 72 | free opt | **0.0** | 2.517 | 0.770 |
| 90 | free opt | +0.2 | 2.508 | 0.791 |
| 150 (≡30) | constrained opt | +12.3 | 2.586 | 0.663 |
| 60, 90, 120 (crude starts) | constrained opt | **failed** — collapsed to ligand-fragmented structures | — | — |

The trend is monotonic and mechanistically clear: **twisting the two coordination units shortens and strengthens the Ir–Ir bond** (2.679 → 2.508 Å; BO 0.625 → 0.791) and lowers the energy by 23.3 kJ/mol, because eclipsing places the facing O/N donors and aromatic rings of the two units directly against each other. The symmetry relation E(φ) = E(180° − φ) is reproduced (12.2 vs 12.3 kJ/mol at 30°/150°). Both def2-TZVP refinements of the twisted minima converged to the same staggered structure, confirming the preference at the higher level.

Character of the points: the scan minima are true relaxed minima (the staggered one verified by frequencies); the eclipsed point is a **stationary structure whose Hessian was not analyzed** — it is a high-lying point of the finite comparison, **not claimed to be a stable conformer**. Three constrained runs (60°, 90°, 120°) collapsed to ligand-fragmented structures from the crude built geometries (e.g. Ir1–O3 3.33 Å, ring C–N 2.99 Å at 60°, +319 kJ/mol) and were discarded/cancelled; they are documented as failed attempts, not evidence.

## 6. Relation to the experimental observation (required result 4)

The model reproduces the qualitative experimental facts from actual calculations: an **unsupported, short Ir–Ir contact** (2.4879 Å vs 2.5584(4) Å experimentally) carried by an Ir–Ir σ bond, in a **closed-shell singlet** state (2.57 eV gap) consistent with the reported diamagnetism. The calculations also show *why* the contact can be so short without bridging ligands: the two Ir centers are locked by four strongly bound, redox-delocalized N,O chelates that stabilize the low-coordinate metal centers and share the frontier orbitals, while a twisted arrangement of the two coordination units removes the intersphere repulsion that would otherwise lengthen the bond (the eclipsed limit is 0.19 Å longer and 23 kJ/mol higher).

**What the model does not support:** a quantitative bond-order or oxidation-state assignment for the experimental compound, or any claim about straps, substituents, packing, or spin–orbit effects. The residual 0.070 Å difference is consistent with the truncated ligand shell, the gas phase, and the PBE0 approximation.

## 7. Failed attempts and discarded evidence

- First geometry build used an inconsistent donor handedness → mirrored ligand placement; regenerated.
- First deck batch used invalid constraint syntax (`{D … C value}` instead of `{D … value C}`) → ORCA rejected; regenerated.
- Constrained optimizations at φ = 60°, 90°, 120° from the crude built geometries collapsed to fragmented structures / stalled and were discarded or cancelled (job_689438262ce046bfb97cf123eae20ebf, job_9f9f84fde0ba4047a2b47e52112e3f7c, job_5812e2b256b44b6da091b09e3420e3c3). The scan conclusions rest on the clean points and the unconstrained/TZVP results.

## 8. Key artifacts

| artifact | path |
|---|---|
| Built starting geometries | `outputs/execution_jobs/job_d5e8e933c11e46f4bb08dcb81b298b92/outputs/structures/hap_dimer_phi{000,045,090}.xyz` |
| ORCA decks | `outputs/execution_jobs/job_2f987a5d88384287bb3e4fd5ec714055/outputs/orca_decks/`, `outputs/execution_jobs/job_5770767233ba4df887a6d6bb2c8a0687/outputs/orca_decks/`, `outputs/orca_decks/freq_tzvp_minA.inp` |
| ORCA logs (screen/refine/freq) | `outputs/execution_jobs/job_540c3b94…`, `job_df9d4732…`, `job_35025ff1…`, `job_50e0b0e2…`, `job_2569d82d…`, `job_ed1e547c…` (SVP); `job_c06a974c…`, `job_d852fb4a…` (TZVP); `job_58dfa2ed…` (freq) — `stdout.log` in each |
| Final structures | `outputs/execution_jobs/job_c06a974cad434ca2bc172abc78c5f766/input.xyz` (staggered min), `…/job_d852fb4a1c1c4853a6118e8bff024547/input.xyz`, `…/job_50e0b0e291474c2bb88fc08ab98e40a7/input.xyz` (eclipsed) |
| Analysis summaries | `outputs/execution_jobs/job_d2ced9eff6134ca4816592524e085531/outputs/analysis/orca_log_summary_scan.json`, `outputs/execution_jobs/job_584115bcb9e944e6b48a60ac99ef596e/outputs/analysis/orca_log_summary_tzvp.json`, `outputs/execution_jobs/job_74bf564e3a0043ecbe6fe3dcbde0935a/outputs/analysis/mo_analysis_minA.json` |
| Code | `code/build_hap_dimer.py`, `code/make_orca_decks.py`, `code/make_tzvp_decks.py`, `code/analyze_orca_logs.py`, `code/analyze_mo_json.py` |

Structured records with hashes: `report/results.json`. No reaction energies are derived in this task, so no stoichiometric reaction expression applies; all thermal quantities are stated separately from electronic energies at 298.15 K, ideal-gas 1 atm standard state.
