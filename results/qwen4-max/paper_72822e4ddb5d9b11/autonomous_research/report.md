# Ground-state electronic structure, bonding, and oxidation-state interpretation of complex4 (C87H72Cl2N2NiO)

**Research question.** What ground-state electronic and bonding model is supported for the supplied nickel complex — a neutral fused carbaporphyrin with one Ni, two axial chlorides and a meso carbonyl — and what oxidation-state interpretation follows from that model?

**Answer in brief.** At a chemically sound geometry, complex4 is a **closed-shell singlet** with a six-coordinate Ni center: two symmetric, genuinely **covalent trans Ni–Cl bonds** and an equatorial N2C2 carbaporphyrin core bound through strong covalent Ni–C bonds (two carbanionic carbon donors) and dative-covalent Ni–N bonds (two imine-like nitrogens). The formal valence bookkeeping (macrocycle dianion + 2 Cl⁻ ⇒ formal Ni(IV), d⁶) is self-consistent, but the computed fractional populations describe an **electron-rich, d⁸-like, strongly covalent Ni center with a partially non-innocent macrocycle** — not an ionic d⁶ Ni(IV). The evidence does **not** uniquely fix an integer *physical* oxidation state; that limit is stated explicitly. An earlier broken-symmetry "ligand diradical" interpretation obtained in this same study was **withdrawn as a geometry artifact** (16–18 misplaced C–H hydrogens in the original embedded model) and is documented below with its root cause.

All calculations were run as managed jobs (ORCA 6.1.1, xtb 6.7.1, Multiwfn 2026.7.15, and JobContext-based Python analyses). Native inputs/outputs remain at their original paths under `outputs/execution_jobs/<job_id>/`; the machine-readable record is `report/results.json` (94 artifacts with measured SHA-256 hashes; all internal references verified to resolve by managed job `job_bdcb875221464e5eaa06089a66177f41`).

---

## 1. System, atom mapping, and scope

- Supplied inputs: `data/complex4_identity.json` (atom identity + adjacency only; formula C87H72Cl2N2NiO, charge 0, 165 atoms, 678 electrons) and `data/problem_context.json`. No electronic-state assignment or geometry was supplied.
- Atom mapping: xyz line order = identity `atom_id` order. Key 1-based ids: **Ni1**; axial **Cl3, Cl5**; equatorial donors **N7, N9, C49, C59**; meso carbonyl **C91=O75**. ORCA 0-based indices are `atom_id − 1`.
- Conditions: gas-phase molecule, 0 K electronic energies, no solvent/counterions, no ZPE/thermal corrections.
- Out of scope (per task): water-reactivity pathways/rates, aromaticity quantification, full spectroscopy.

## 2. Model construction and the critical geometry correction

Because only adjacency was supplied, a 3D model had to be built (`code/build_complex4_model.py`): true-ring enumeration on the heavy-atom graph, ILP maximum-cardinality π matching maximizing benzenoid rings (12 of 15 six-rings), RDKit ETKDGv3 embedding, UFF relaxation, and analytic trans-Cl placement along the N2C2 plane normal. Bond orders in the builder are an **embedding hypothesis only**; the electronic structure is determined by the quantum calculations.

Builds v1–v9 failed (ring perception, valence, or embedding assertions; failure diagnostics preserved per job). The v11-lineage model passed connectivity and clash checks and was used for a full first-pass electronic-structure program (GFN2 ladder, BP86/B3LYP/TPSSh single points and optimizations, broken-symmetry analysis, Multiwfn bonding analysis). That program produced an apparent **antiferromagnetic ligand diradical** (BS below RKS by ~41.5 kcal/mol at relaxed geometries; Yamaguchi J ≈ −281 cm⁻¹) with **Cl migration** toward a macrocycle carbon (Cl3–C49 ≈ 1.88 Å).

**Root-cause audit.** A managed X–H audit against the supplied adjacency (`code/h_bond_audit.py`, job `job_702e8fd929b14a62ad8b99b89fc8ad98`; `outputs/complex4_h_bond_audit.json`) found **18 hydrogens at non-bonding distances** in the legacy start — 16 sp² C–H hydrogens at 3.7–10.6 Å from their carbons (plus two milder cases at 1.62/2.90 Å) — persisting (16) through every legacy relaxed structure. Clash audits only catch atoms too *close*; broken (too *long*) bonds were invisible to them. Broken C–H bonds leave unphysical carbon radical centers: the "diradical", the J values, and the Cl migration were **artifacts of the defective geometry**.

**Correction (build v12).** `rebuild_sp2_ch_h` places every sp² C–H at 1.08 Å along the external bisector of the C–C–C angle (methyl H rebuilt tetrahedrally). Managed job `job_7a816fbfc98041419b41f6acc350ed19`: connectivity preserved, zero severe clashes, trans-Cl start (Ni–Cl 2.40/2.40 Å, Cl–Ni–Cl 180°). Audit job `job_54b8a3c8f32f4354b1e62c8e07a14e20` (`outputs/complex4_h_bond_audit_v12.json`): **0 misplaced H; all 72 X–H bonds 1.080–1.090 Å** (mean 1.088). The entire electronic-structure program was then repeated on this corrected lineage. All pre-v12 electronic results are retained in `outputs/complex4_summary.json` / `complex4_state_ladder.csv` **only as a withdrawn-artifact record**.

## 3. Ground state: closed-shell singlet, with quantitative state evidence

### 3.1 Geometries used

| Structure | Ni–Cl (Å) | Cl–Ni–Cl (°) | Ni–N (Å) | Ni–C (Å) | Ni out of N2C2 plane (Å) |
|---|---|---|---|---|---|
| v12 start | 2.400 / 2.400 | 180.0 | 1.738 / 1.745 | 1.774 / 1.813 | 0.113 |
| GFN2 singlet (`outputs/complex4_gfn2_v12_singlet.xyz`) | 2.1618 / 2.1621 | 168.6 | 2.0048 / 2.0044 | 1.8938 / 1.8940 | 0.0004 |
| GFN2 triplet | 2.1572 / 2.1586 | 167.4 | 1.9965 / 1.9964 | 1.9069 / 1.9079 | 0.0022 |
| GFN2 quintet | 2.2178 / 2.2232 | 139.4 | 1.9847 / 1.9841 | 2.0051 / 2.0033 | 0.0029 |
| **BP86/SVP converged minimum** (`outputs/complex4_v12_bp86_svp_opt.xyz`) | **2.2298 / 2.2285** | **172.4** | **1.9966 / 1.9971** | **1.9268 / 1.9268** | **0.0003** |

Geometry tables: `outputs/complex4_geometry_v12.json` (job `job_cd24f0c812264a4d910ce4700bdc7d20`) and `outputs/complex4_geometry_v12_opt.json` (job `job_f93ad437c2a74a92aeff3e45a2681d54`). No Cl migration occurs anywhere in the corrected lineage.

### 3.2 State ladder (all charge 0; multiplicities explicit; all SCFs converged)

Energies in Eh; gaps in kcal/mol (1 Eh = 627.5094740631 kcal/mol). Full table: `outputs/complex4_state_ladder_v12.csv`; compiled summary: `outputs/complex4_summary_v12.json` (managed job `job_ddc4592bae994bb4bdb0bb733fc604b0`).

| State / method | Geometry | E (Eh) | ⟨S²⟩ | Job |
|---|---|---|---|---|
| GFN2 singlet (uhf=0) | own min | −247.243322425089 | — | `job_536ec45fa7c8471396c60417314cb2ed` |
| GFN2 triplet (uhf=2) | own min | −247.199622063014 | — | `job_778901dd55f94c2697869d74e9ccf70a` |
| GFN2 quintet (uhf=4) | own min | −247.163276504310 | — | `job_8f3d89b0345549d3840df3e30f860af1` |
| BP86-D3BJ/SVP RKS (mult 1) | GFN2 singlet | −5970.211967340761 | 0 | `job_d582a211603145b98aa1fce8755ca189` |
| BP86/SVP UKS Ms=0 (mult 1) | GFN2 singlet | −5970.211967149458 | **0.000000** | `job_9412102a12484d72be189a62ee2ffabe` |
| BP86/SVP UKS triplet (mult 3) | GFN2 triplet | −5970.167966856729 | 2.013623 | `job_43865708530e4135be779a1535e17fd8` |
| BP86/SVP UKS triplet | GFN2 **singlet** (vertical) | −5970.166008952892 | 2.013261 | `job_e2e2f5d47f3b433c8d1ba38574081ec1` |
| BP86/SVP UKS quintet (mult 5) | GFN2 quintet | −5970.097472559882 | 6.016518 | `job_108d791554744a71b518a02fc9b45f81` |
| B3LYP-D3BJ/SVP RKS | GFN2 singlet | −5967.415779053278 | 0 | `job_2ed887341f074135895139071b2101e1` |
| B3LYP/SVP UKS Ms=0 | GFN2 singlet | −5967.415806817822 | **0.000000** | `job_36ef28427c5244ffbe4947ec873c501a` |
| B3LYP/SVP UKS triplet | GFN2 triplet | −5967.363155260306 | 2.056478 | `job_8d54206c519c407cbdd521f5a1e51dcd` |
| TPSSh-D3BJ/SVP RKS | GFN2 singlet | −5970.180413953432 | 0 | `job_ea7db2280e2b4a9a887899db7eba29b5` |
| TPSSh/SVP UKS Ms=0 | GFN2 singlet | −5970.180409753677 | **0.000000** | `job_1912463115084a81878275fb5abd3784` |
| BP86/TZVP RKS | GFN2 singlet | −5974.487492106338 | 0 | `job_aa7ac2cd60a94dd5b8f53c039f85da2f` |
| BP86/TZVP UKS Ms=0 | GFN2 singlet | −5974.487491122291 | **0.000000** | `job_e56eb4679d144704a9071c4ce4510ae0` |
| **BP86/SVP RKS Opt (converged)** | own min | **−5970.261938211998** | 0 | `job_d6166b9569124b969171afc22d51f8ba` |
| BP86/SVP UKS Ms=0 | DFT minimum | −5970.261938395287 | **0.000000** | `job_3b15a8eb78d0428b8dd66a7144e100a8` |
| BP86/SVP UKS triplet | DFT minimum (vertical) | −5970.216832129717 | 2.014678 | `job_453bc8fa2b3e48a8a5504178f471d87a` |
| BP86/TZVP RKS | DFT minimum | −5974.499272130243 | 0 | `job_5d1ee0f372c84899ac7e0197f0035f2d` |

**Energy definitions and references.** Each gap is E(higher state) − E(singlet) within the same method/basis. "Vertical" = both states at one fixed geometry (GFN2 singlet geometry or the converged DFT minimum); GFN2 gaps are adiabatic within GFN2 (each state at its own relaxed geometry). The B3LYP and quintet comparisons use each state at its own GFN2 geometry (mixed-geometry, stated as such).

**Key gaps:**

| Gap | Value (kcal/mol) |
|---|---|
| GFN2 adiabatic T−S | 27.42 |
| BP86/SVP vertical T−S (GFN2 singlet geometry) | 28.84 (1.2506 eV) |
| BP86/SVP vertical T−S (DFT minimum) | 28.30 (1.2274 eV) |
| B3LYP/SVP T−S | 33.02 |
| GFN2 adiabatic Q−S | 50.23 |
| BP86/SVP Q−S | 71.85 |
| UKS Ms=0 − RKS (all five tests) | ≤ 0.02 (numerically identical) |
| DFT relaxation from GFN2 geometry | −31.36 |

**Interpretation.** (i) Every unrestricted Ms=0 attempt collapses to the closed-shell solution — there is **no broken-symmetry diradical** at the corrected geometry, for any of the three functionals or either basis, at either geometry. (ii) The singlet–triplet separation (27–33 kcal/mol ≈ 1.2–1.4 eV) is far outside thermal accessibility; the quintet is higher still. (iii) The BP86/SVP HOMO–LUMO gap is 1.09 eV (a Kohn–Sham gap, not an excitation energy). (iv) The lowest triplet is **ligand-centered**: Ni Mulliken spin ≈ −0.031 while the two unpaired electrons spread over macrocycle carbons (largest C17 +0.229; the Ni-bonded C49/C59 +0.160/+0.146), Cl (+0.085/+0.097) and N (+0.063/+0.062). Only the high-energy quintet puts substantial spin on Ni (+0.679). This pattern — filled, covalently stabilized metal d manifold; redox-active ligand π system — is central to the oxidation-state discussion.

**Finite scope of the state evidence.** Single-determinant DFT (no multireference calculation); UKS stability is strong evidence for a closed-shell ground state but not a proof of single-reference character; no v12 triplet DFT optimization (DFT gaps are vertical; the adiabatic estimate is GFN2's 27.4 kcal/mol); no frequencies/ZPE; gas phase. The legacy work also demonstrated SCF solution multiplicity (fresh guesses vs MORead converge to different solutions), which is why every v12 comparison uses consistent geometries and independent UKS verification rather than assumed state identity.

## 4. Coordination environments and physical bonding character

Three independent partitioning schemes (ORCA Mayer; Multiwfn fuzzy bond orders/delocalization indices from exported `.wfx`; Hirshfeld charges) plus the geometry agree on the following picture at the corrected geometry.

### 4.1 Axial chlorides — covalent, symmetric, trans

- Distances: 2.162 Å (GFN2) → 2.230/2.229 Å (DFT minimum); Cl–Ni–Cl 168.6° → 172.4°. No Cl–C bond anywhere (legacy Cl migration withdrawn).
- Mayer bond orders Ni–Cl: **0.893/0.892** (BP86/SVP, GFN2 geo), 0.854/0.857 (SVP, DFT min), 0.880/0.879 (B3LYP), 0.867/0.865 (TPSSh), **1.041/1.036** (TZVP, GFN2 geo), 0.953/0.966 (TZVP, DFT min).
- Multiwfn fuzzy bond orders Ni–Cl: **1.170/1.168** (SVP) and **1.192/1.190** (TZVP) — essentially basis-independent (AOM integration error 0.00036; fixed grid 75×434, radcut 10).
- Hirshfeld q(Cl): **−0.202/−0.202** (SVP), −0.212/−0.211 (TZVP) — far from the −1 of free chloride.

⇒ The axial bonds are **genuinely covalent single bonds with substantial electron sharing**, not weak ionic contacts. (Absolute bond-order values differ between Mayer and fuzzy schemes — Mayer ~0.9, fuzzy ~1.2 — but both agree on strong, symmetric covalent bonding; the legacy "weak/ionic Ni–Cl" values ~0.1–0.24 belonged to the artifact geometry.)

### 4.2 Equatorial N2C2 core — covalent Ni–C, dative-covalent Ni–N

- Ni–C49/C59: 1.894 Å (GFN2) → 1.927 Å (DFT min), exactly symmetric. Mayer **0.978/0.978** (BP86/SVP), 0.964/0.964 (SVP min), 0.962/0.963 (B3LYP), 0.968/0.968 (TPSSh), 0.802/0.803 (TZVP min). Fuzzy BO **0.904/0.903** (SVP), 0.904/0.904 (TZVP). Short, strong, symmetric covalent bonds to the two carbanionic donors.
- Ni–N7/N9: ~2.00 Å. Mayer **0.575/0.575** (BP86/SVP), 0.584/0.583 (SVP min), 0.536/0.536 (B3LYP), 0.537/0.537 (TPSSh), 0.647/0.647 (TZVP min). Fuzzy BO **0.809/0.810** (SVP), 0.815/0.816 (TZVP). Dative-covalent bonds, weaker than Ni–C but clearly bonding and symmetric.
- Ni lies in the N2C2 plane (0.0003–0.0004 Å out-of-plane); N–Ni–N 92.4°, C–Ni–C 85.6° at the DFT minimum — a slightly compressed equatorial bite imposed by the fused macrocycle, with the two Cl completing a distorted octahedron.
- The meso carbonyl remains a near-double bond: fuzzy BO C91–O75 = **1.939** (SVP) / 1.934 (TZVP); Hirshfeld q(O75) ≈ −0.22.

Evidence files: `outputs/complex4_fbo_v12_svp_bndmat.txt`, `outputs/complex4_fbo_v12_tzvp_bndmat.txt` (jobs `job_5c634cfa058b4b8d89dcb32ff5cc9c74`, `job_9e989cc952a8428488f1bc807da82c0b`); `outputs/complex4_hirshfeld_v12_svp.chg`, `outputs/complex4_hirshfeld_v12_tzvp.chg` (jobs `job_5855f231973244369a69b251b08c7045`, `job_e7dd071f377d4826964fe20ccf0e88de`); wavefunctions `outputs/complex4_v12_singlet_svp.wfx`, `outputs/complex4_v12_singlet_tzvp.wfx` (ORCA `! AIM` exports, jobs `job_c78b2b7396574ae88c3c21cfb528d29b`, `job_9d3ff556a315450ba8ca66e35d61c6a5`). Mayer values are in the ORCA stdout logs cited in §3.2.

**Scheme dependence (stated, not hidden):** TZVP Mayer Ni–C drops to ~0.80 while fuzzy Ni–C stays ~0.90; fuzzy ranks Ni–Cl > Ni–C > Ni–N whereas Mayer ranks Ni–C ≈ Ni–Cl > Ni–N. The robust conclusions are the *ordering of bond strengths, the symmetry, and the covalent character*, not absolute bond-order numbers.

## 5. Formal valence account vs fractional orbital populations

### 5.1 Self-consistent formal bookkeeping (managed job `job_6cff57a656244e5fa1bbd369bd21ece9`, `outputs/complex4_valence_bookkeeping.json`)

From the supplied adjacency: Cl3/Cl5 are bonded only to Ni (terminal anionic ligands, Cl⁻). N7/N9 each have two C neighbors and one embedding C=N double bond — neutral imine-like donors contributing a lone pair. C49/C59 each have two C neighbors, one embedding C=C double bond, and **no H** — carbanionic donors with 3 covalent bonds + a lone pair donated to Ni (each C⁻). The macrocycle is therefore a **dianion** in the ionic counting; with 2 Cl⁻ and overall neutrality, the formal metal assignment is **Ni(IV), d⁶**. All bonds are paired in the closed-shell singlet, so the bookkeeping is internally consistent (the builder's valence check passes with zero defects; the RDKit `n_radicals=4` flag is a sanitization artifact of the dative-bond representation, not a physical claim).

### 5.2 What the computed density actually says

| Quantity (singlet) | BP86/SVP | B3LYP/SVP | TPSSh/SVP | BP86/TZVP |
|---|---|---|---|---|
| Ni d population, Mulliken | 8.323 | 8.313 | 8.283 | 8.625 (8.615 at DFT min) |
| Ni d population, Löwdin | 8.498 | 8.478 | 8.462 | 9.475 (9.433 at DFT min) |
| q(Ni) Mulliken | −0.244 | −0.163 | −0.038 | −0.959 |
| q(Ni) Löwdin | −0.105 | −0.071 | −0.064 | −0.625 |
| q(Ni) Hirshfeld | **+0.044** | — | — | **+0.065** |

The d shell holds **~8.3–8.6 electrons (Mulliken)** across functionals and bases — d⁸-like, nowhere near ionic d⁶. Hirshfeld puts almost no positive charge on Ni. The formal Ni(IV) label is thus **electron bookkeeping under the ionic convention**, while the physical density reflects massive ligand→metal covalent donation (Ni–C ~single bonds, Ni–Cl ~single bonds, Ni–N dative-covalent). Equivalently, under a covalent (neutral-ligand) counting convention the same density would be labeled differently — oxidation-state labels are convention-dependent, and the fractional populations are the convention-independent computed facts.

The ligand-centered triplet (§3.2) reinforces this: the redox-active orbitals are the macrocycle π system, so the ligand is **partially non-innocent**, and any metal-only integer oxidation-state label is an oversimplification of the computed electronic structure.

## 6. How far the evidence identifies a physical Ni oxidation state — and its limits

**Supported:** a closed-shell singlet; a d⁸-like, electron-rich Ni center (fractional d populations ~8.3–8.6 Mulliken / 8.5–9.5 Löwdin); strongly covalent, symmetric Ni–Cl/N/C bonding; formal Ni(IV) bookkeeping that is self-consistent but not a physical charge statement; a ligand-centered lowest triplet indicating macrocycle non-innocence.

**Not resolved:** a *unique integer physical oxidation state*. Population analyses are partitioning- and basis-dependent (q(Ni) ranges from −0.96 (Mulliken/TZVP) to +0.07 (Hirshfeld); Löwdin d approaches 9.5 in TZVP), and none of them is an observable. Distinguishing "physical Ni(IV) with extreme covalency" from "effective Ni(II)-like with an oxidized, non-innocent ligand" requires oxidation-state-sensitive calibration — XAS edge energies, magnetic data, redox potentials, or calibrated multireference/spectroscopic modeling — none of which is available or in scope here. The honest conclusion is therefore: **formal Ni(IV) by ionic bookkeeping; physically d⁸-like and strongly covalent; the integer physical oxidation state is not uniquely determined by the available evidence.** This is a genuine evidence limit, not an unfinished calculation.

## 7. Withdrawn legacy interpretation (kept distinguishable from final assertions)

The pre-v12 program (legacy files `outputs/complex4_summary.json`, `complex4_state_ladder.csv`, `complex4_geometry_table.json`, `complex4_start.xyz`) reported: BS Ms=0 below RKS by ~41.5 kcal/mol at relaxed geometries; ⟨S²⟩≈1.75; Yamaguchi J ≈ −42 cm⁻¹ (GFN2 geometries) to −281 cm⁻¹ (relaxed); radical spins ±1 on C12/C60; Cl3 migration to C49 (1.88 Å); weak Ni–Cl (Mayer ~0.1–0.24). **All of these are withdrawn** as consequences of the 16 broken sp² C–H bonds (§2): at the corrected geometry no BS solution exists, Cl stays trans-bound, and the bonding is symmetric and covalent. The legacy record also contains honestly reported failures: triplet optimization hit MaxIter 200 (energy an upper bound only); TPSSh UKS Ms=0 SCF never converged (1682 cycles) at the defective geometry — it converges cleanly at the corrected one; fresh-guess vs MORead SCF solution multiplicity; Multiwfn segfaults (.gbw/.molden loading; Mayer-from-wfx; 75×590/radcut-0 grid); an independent pyscf Mayer cross-check invalidated by molden AO-ordering incompatibility (MO norms 0.72–2.97, electron count 299 vs 339 — numbers withdrawn, `outputs/complex4_molden_norm_diag.json`); a host-migration interruption and an OOM-killed analytic-Hessian continuation. These are recorded as failed/inconclusive calculation records in `report/results.json`, not as results.

## 8. Methods, reproducibility, and resources

- **ORCA 6.1.1**: BP86-D3BJ, B3LYP-D3BJ, TPSSh-D3BJ; def2-SVP (defgrid2) and def2-TZVP (defgrid3); RIJCOSX with def2/J; TightSCF, SlowConv, %scf MaxIter 500; %pal nprocs = requested cores; explicit charge 0 and multiplicity in every deck; `! AIM` for wavefunction export; Print[P_Mulliken/P_Loewdin/P_Mayer] 1. Decks: `code/orca_v12_*.inp` (18 files, all hashed in results.json).
- **xtb 6.7.1** GFN2 via the `optimize_geometry` action (backend xtb; charge 0, unpaired_electrons 0/2/4; normal level; 500 iterations; all converged).
- **Multiwfn 2026.7.15 noGUI**: fuzzy bond orders (menu 9→7) and Hirshfeld charges (7→1→1) on `.wfx`; settings `iautointgrid=0, radpot=75, sphpot=434, radcut=10, bndordthres=0.02` (the higher-accuracy grid segfaulted; the fixed mid grid gives AOM error 0.00036).
- **Managed analyses** (JobContext): geometry audits, X–H audits, valence bookkeeping, summary compilation (`code/compile_summary_v12.py` + curated `code/summary_inputs_v12.json`), artifact hashing, resource accounting, results finalization. All quantitative arithmetic ran in managed jobs, never in the shell.
- **Resources** (`outputs/complex4_resource_accounting.json`, job `job_29141379f1cc4d699b9b573f9bcee1fc`): 111 engine starts (ORCA 43, xtb 12, Multiwfn 17, managed analysis 39); summed job wall time 595,636 s; allocated 2,521.4 core-hours within the 48-core/200 GiB concurrent budget. The interrupted legacy job's wall time is an upper bound; the final bookkeeping jobs are excluded from the snapshot.
- **Provenance**: every artifact in `report/results.json` carries its measured SHA-256 (managed hashing job `job_fb71486873e241e1a7b3ee021e8c8b84`); native files remain at `outputs/execution_jobs/<job_id>/`; all object/method/record/quantity/claim/artifact references were machine-checked to resolve.

## 9. Conclusions

1. **Ground state**: closed-shell singlet (⟨S²⟩=0.000 in every UKS Ms=0 test across BP86/B3LYP/TPSSh, SVP/TZVP, GFN2 and DFT-minimum geometries); triplet 27–33 kcal/mol higher and ligand-centered; quintet 50–72 kcal/mol higher; HOMO–LUMO gap 1.09 eV (BP86/SVP).
2. **Bonding**: distorted-octahedral Ni with symmetric covalent trans Ni–Cl (2.16–2.23 Å; Mayer 0.85–1.04; FBO 1.17–1.19; q(Cl)≈−0.20), covalent Ni–C to two carbanionic donors (1.89–1.93 Å; Mayer 0.80–0.98; FBO 0.90), dative-covalent Ni–N (~2.00 Å; Mayer 0.54–0.65; FBO 0.81), Ni in the N2C2 plane, meso C=O intact (FBO 1.93).
3. **Valence account**: formal Ni(IV)/d⁶ bookkeeping (macrocycle dianion + 2 Cl⁻) is self-consistent, but fractional populations (d ~8.3–8.6 Mulliken; Hirshfeld q(Ni) +0.04…+0.07) show an electron-rich, d⁸-like, strongly covalent center with a partially non-innocent macrocycle.
4. **Oxidation-state limits**: the evidence supports "formal Ni(IV), physical d⁸-like covalent" and does not uniquely determine an integer physical oxidation state; spectroscopic/redox calibration would be required.
5. **Correction record**: the earlier diradical/Cl-migration interpretation is withdrawn as a misplaced-hydrogen geometry artifact, with the root cause, the fix, and the complete corrected rerun documented.

Remaining questions: multireference character beyond UKS stability; vibrational/ZPE characterization; adiabatic DFT triplet minimum; solvent/counterion effects; experimental oxidation-state calibration. Water reactivity, aromaticity and full spectroscopy remain out of scope.