# Triplet–S1 electronic connection in Ph/Na/An/Py-mP and the effect of aromatic substitution

**Paper:** `paper_b5c446c7067dd511`
**Question:** How can triplet excitation connect to the lowest singlet excited state S1 in the four supplied molecules at the level of molecular electronic evidence, and how does aromatic substitution affect that account?

---

## 1. Direct answer

**Triplet excitation can connect to S1 in all four molecules through a ladder of states that share the same orbital parentage.** At each molecule's own S0 reference geometry, the vertical energies are:

| molecule | S1 (eV) | T1 (eV) | T2 (eV) | S1−T1 (eV) | S1−T2 (eV) | T2−T1 (eV) | f(S1) |
|---|---|---|---|---|---|---|---|
| Ph-mP | 3.546 | 2.765 | 3.212 | 0.781 | 0.334 | 0.447 | 0.9715 |
| Na-mP | 3.494 | 2.773 | 2.922 | 0.721 | 0.572 | 0.149 | 0.7775 |
| An-mP | 3.133 | 2.019 | 2.873 | 1.114 | 0.260 | 0.854 | 0.0661 |
| Py-mP | 3.160 | 2.269 | 2.797 | 0.891 | 0.363 | 0.528 | 0.6935 |

Three electronic facts constitute the connection:

1. **Shared orbital pair.** In every molecule, S1's leading natural-transition-orbital pair is HOMO→LUMO with occupation n = 0.96–1.00 (a clean single-pair excitation), and T1's leading TDA configuration is the *same* HOMO→LUMO pair, with weights 0.83 (Ph), 0.60 (Na), 0.51 (An), 0.47 (Py). An and Py mix a strong secondary HOMO-1→LUMO component (0.45/0.44) — the same acceptor orbital with a more delocalized donor.
2. **A near-degenerate higher triplet.** T2 lies **0.26–0.57 eV below S1** in all four molecules and carries the same HOMO/LUMO-parentage character (e.g. Na T2 ≈ 0.375 HOMO-1→LUMO plus HOMO→LUMO components). The T2–T1 spacing varies widely (0.15 eV for Na to 0.85 eV for An). This triplet ladder (T1, T2) terminating just below S1 is the energetic neighborhood relevant to a triplet-to-singlet account — stated as electronic support only, with no rate or dominance claim.
3. **El-Sayed-like orbital character.** T1 and S1 involve the same orbital pair, so their connection does not require a change of orbital character; the HOMO donor is 73–100 % on the shared core+linker scaffold in all four molecules, so the relevant orbitals are spatially co-located on the phenanthrimidazole chromophore.

**How aromatic substitution affects the account** (fragment decomposition: shared 36-heavy-atom scaffold vs. appended PAH atoms, defined a priori by RDKit MCS):

| molecule | appended group | LUMO var-share | S1 acceptor var-share | S1 donor var-share | linker torsion (°) |
|---|---|---|---|---|---|
| Ph-mP | phenyl | 0.000 | 0.000 | 0.000 | 35.9 |
| Na-mP | naphthyl | 0.158 | 0.158 | 0.021 | 54.5/56.6 |
| An-mP | anthracenyl | 0.578 | 0.578 | 0.267 | 79.1/101.1 |
| Py-mP | pyrenyl | 0.492 | 0.489 | 0.191 | 53.0/55.4 |

Two coupled channels operate:

- **(i) Acceptor migration and T1 lowering.** Growing the appended ring transfers 0 % → 15.8 % → 57.8 % → 49.2 % of the LUMO (hence of the S1 acceptor NTO) onto the appended group, while the fused core always keeps the largest single acceptor share (99.5 %, 83.7 %, 42.1 %, 50.6 %). T1 falls from 2.765 eV (Ph) to 2.019 eV (An) — up to 0.75 eV.
- **(ii) Planarity gating.** The appended-group torsion at the linker (36°, 55°, 79–101°, 53°) modulates S1 brightness (f = 0.97, 0.78, **0.066**, 0.69) and the S1–T1 gap (0.78, 0.72, **1.11**, 0.89 eV). **An-mP breaks any monotonic size rule**: it has the largest pendant but, being nearly orthogonal to the core, the darkest S1 (its brightness moves to S2 at 3.378 eV, f = 0.316, which shares S1's leading HOMO→LUMO NTO pair) and the largest S1–T1 gap. Conversely, planar Na-mP barely changes T1 (2.773 vs 2.765 eV) despite four extra ring atoms.

Fine energy orderings between roots of *different* molecules (<0.1 eV) should not be over-read given the ~0.15–0.2 eV method uncertainty; the qualitative relationships above are robust to it.

---

## 2. What was done (action sequence, software, parameters)

All computations ran through the managed Chemistry MCP layers (native ORCA jobs via `submit_native_job`; analyses via `submit_analysis_program` with `JobContext`).

### 2.1 Structure generation — RDKit (runtime `core`)
`code/gen_structures.py`: 3D structures from the public mapped SMILES (`data/*-mP_identity.json`) with ETKDGv3 (`useRandomCoords`, seed 0xF00D) + MMFF94 relaxation (2000 steps). Formulas verified against the identity files → `outputs/structures_dir/*_3d.sdf`; converted to XYZ by `code/sdf_to_xyz.py`.

### 2.2 S0 reference geometries — ORCA 6.1.1 native jobs
`code/pilot_opt_Ph.inp`, `code/opt_{Na,An,Py}.inp`:

```
! B3LYP def2-SVP def2/J RIJCOSX TightSCF TightOpt
%pal nprocs 12 end   %maxcore 8000
%scf maxiter 200 end  %geom maxiter 120 end
* xyzfile 0 1 <mol>_3d.xyz
```

All four optimizations ended with `THE OPTIMIZATION HAS CONVERGED`:
E(S0) = −1417.738191826 (Ph), −1571.172430475 (Na), −1724.601826608 (An), −1800.748494032 (Py) Eh → `outputs/structures_dir/{mol}_mP_S0opt.xyz`.

### 2.3 Vertical excited states — ORCA 6.1.1 TDA/TDDFT with NTOs
`code/tddft_{Ph,Na,An,Py}.inp` at each own S0 geometry (gas phase, charge 0, multiplicity 1):

```
! B3LYP def2-SVP def2/J RIJCOSX TightSCF
%tddft nroots 20 triplets true tda true maxdim 5
       DoNTO true NTOThresh 1e-4 end
%pal nprocs 12 end   %maxcore 8000
```

Each job: 20 singlet + 20 spin-adapted triplet roots, all converged, ⟨S²⟩ = 0.000000 / 2.000000, NTO blocks for all 20 singlet roots, length-gauge oscillator strengths. Extracted stdout sections: `outputs/tddft_{mol}_{singlets,triplets,nto,spectrum}.txt`.

### 2.4 MO export — orca_2json
`{"MOCoefficients": true, "Basisset": true, "1elIntegrals": ["S"], "JSONFormats": ["json"]}` → `outputs/mo_json_{Ph,Na,An,Py}.json` (HOMO indices 120/133/146/152).

### 2.5 Fragment and spatial analysis — managed Python program
- `code/prototype_fragments.py`: RDKit `rdFMCS` defines the shared 36-heavy-atom scaffold (phenanthrimidazole + methylphenyl + linker ring) vs the variable appended group (0/4/8/10 heavy atoms for Ph/Na/An/Py) → `outputs/frag_maps.json`. RDKit heavy-atom order verified identical to ORCA xyz order.
- `code/state_spatial_analysis.py` (job `6429c10df1834838b34c02523e2fd2ad`): Mulliken gross populations of frontier and NTO-pair MOs on the two fragments (overlap-matrix block structure validated: def2-SVP C/N = 14, H = 5 AOs per atom, 624 AOs for Ph); NTO-occupation-weighted donor/acceptor fragment shares of S1 (leading pairs ≥99.5 % of summed occupation); T1 configurations from printed TDA excitation vectors → `outputs/state_spatial_analysis.json`, `outputs/state_spatial_table.csv`.
- Linkage dihedrals from the optimized geometries → `outputs/linkage_dihedrals.json`.

**Method notes / validation:** before production, H₂O smoke tests validated the native interface, TDA-triplet + DoNTO keywords, and output parsing (`FINAL SINGLE POINT ENERGY −76.321089344785` Eh). State identity was assigned from NTO/configuration character, not root number; the S2 identification in An-mP is anchored by its shared HOMO→LUMO NTO pair with S1 and its neighboring-state energies.

---

## 3. Key intermediate results

- **State tables** (20 S + 20 T roots each) per molecule: `outputs/tddft_{mol}_singlets.txt`, `_triplets.txt`; fosc summaries in `outputs/singlet_fosc_summary.json`.
- **T1 configurations** (weights ≥0.01): Ph 120a→121a 0.83; Na 133a→134a 0.60 + 132a→134a 0.15; An 146a→147a 0.51 + 145a→147a 0.45; Py 152a→153a 0.47 + 151a→153a 0.44.
- **S1 NTO character**: leading HOMO→LUMO pair n = 1.00 (Ph), 0.98 (Na), 0.96 (An), 0.97 (Py).
- **Frontier-MO fragment shares** for all of HOMO-1…LUMO+1 and every retained NTO-pair MO: `outputs/state_spatial_analysis.json`.
- **KS gaps**: 3.851 / 3.832 / 3.451 / 3.432 eV (Ph/Na/An/Py) — track the S1 trend.
- **Dihedrals**: fused PAH pendants internally planar (~0/180°); distal-ring↔linker torsions as in §1.

---

## 4. Traceability

- All 26 managed jobs are under `outputs/execution_jobs/<job_id>/` (input decks, native stdout, status); the report's numbers parse these logs reproducibly via `code/state_spatial_analysis.py`.
- Job IDs for the main chain: optimizations `job_fbfc…` (Ph), `job_e2dd…` (Na), `job_baee…` (An), `job_fc1a…` (Py); TDDFT `job_006f…`/`job_42de…`/`job_4d18…`/`job_a4c2…`; MO export `job_5166…`/`job_7bd6…`/`job_08a9…`/`job_d452…`; spatial analysis `job_6429c10df1834838b34c02523e2fd2ad`.
- Resources: 25 454 s total wall time over 26 jobs; 84.6 allocated core-hours (Σ duration × requested cores).
- Every artifact's SHA-256 is recorded in `report/results.json`; failed/withdrawn attempts (e.g. the keyword-syntax smoke failure, job `5781223f…`, ORCA INPUT ERROR exit 4) are kept distinct from final claims in `failure_report`.

## 5. Scope and limitations (honest accounting)

Computed: **vertical** TDA/B3LYP/def2-SVP states in the gas phase at each molecule's own S0 minimum, isolated-molecule limit (THF 1e-5 M treated as measurement context, not a computational solvent). **Not computed / out of scope:** relaxed (adiabatic) excitation energies and excited-state geometries; full (non-TDA) TDDFT; triplet-root NTOs (triplet character from printed TDA vectors, weights ≥0.01); explicit spin-orbit coupling; vibronic coupling; any RISC/ISC rate, kinetic-dominance or quantum-yield statement — these are explicitly excluded by the task scope and are **not** claimed. No Hessian verification of the four minima (convergence by TightOpt criteria only). Mulliken shares are partition-scheme-dependent (normalized, cross-checked). One conformer per molecule; the twisted An pendant may have unsampled conformers. Numerical uncertainties: ~0.15–0.2 eV on energies, semi-quantitative on oscillator strengths.

**Bottom line:** the electronic evidence supports a same-parentage T1/T2/S1 ladder in every molecule, and aromatic substitution reshapes that ladder quantitatively — moving the acceptor onto the appended PAH, lowering T1, and gating S1 brightness and the S1–T1 gap through pendant planarity — but not monotonically with PAH size.
