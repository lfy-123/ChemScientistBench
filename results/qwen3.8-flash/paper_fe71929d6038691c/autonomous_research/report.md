# Ligand-handedness (axial atropisomerism) in [{RuCl(BIPHEP)}₂(μ-Cl)₃]⁻

**System.** Intact ruthenium dimer monoanion [{RuCl(BIPHEP)}₂(μ-Cl)₃]⁻, C₇₂H₅₆Cl₅P₄Ru₂, two Ru(II), face-sharing bioctahedral Ru₂Cl₅ core (3 μ-Cl + 2 terminal Cl), two unsubstituted BIPHEP (C₃₆H₂₈P₂) ligands; temperature of interest ≈ 298 K. Public input: `data/inputs/crystal_structures/structure_03.cif` (C 2/c, Z = 4, diethylammonium counterion, 4 butanol excluded from the molecular comparison).

**Question.** Are the stereochemically accessible ligand-handedness arrangements of the intact anion thermodynamically equivalent, or preferentially populated; why; and how does this relate to the experimental salt structure?

---

## 1. The anion recovered from the crystal

Symmetry expansion of the asymmetric unit (8 C 2/c operations, covalent-radius bond graph, Ru–Cl ≤ 2.80 Å filter to block lattice contacts) reproduces exactly one intact anion per crystallographic molecule: 139 atoms, C₇₂H₅₆Cl₅P₄Ru₂, Ru–Ru = 3.320 Å, each Ru CN = 7 (2 P, 2 terminal/mu-Cl sets as expected), each BIPHEP chelating a single Ru through both P (`outputs/stereo/expand_meta.json`, job `job_d61c9776127d452bbaa594fc99a4021d`).

Stereochemical descriptors of the **crystal anion**:

| descriptor | ligand 1 | ligand 2 | interpretation |
|---|---|---|---|
| axial torsion (°) | +72.78 | +72.78 | equal signs → **homochiral (Rₐ,Rₐ)-type** |
| metal helicity det (Å³) | −12.4 | −12.4 | **matched** Δ/Δ-type configurations |
| half-to-half superposition | 66/66 atoms under a **proper C2**; 4/66 under inversion | | ligand halves are **C2-related, not inversion-related** → chiral, C₂-symmetric anion |

Because C 2/c is centrosymmetric and the anion occupies a general position, the **crystal necessarily contains both anion enantiomers in a 1:1 ratio (racemate)**. The diethylammonium counterion binds the anion through N–H···Cl contacts (2.418 Å to terminal Cl3, 2.797 Å to μ-Cl4).

## 2. Candidate space (composition- and framework-preserving)

Applying half-space-group operators at one Ru — σ (twist flip of one ligand, P anchors fixed), κ (metal-configuration flip via terminal-Cl reflection), ρ = κσ (both) — generates all (ligand handedness) × (metal configuration) combinations (jobs `job_fd8f991d49054705bed788afedf47aad`, `job_9ddfb598664f4e1d84bba8fce1cdcfbe`, `job_1cd4ee815745431280e93af96ab8bd1b`, `job_6d3d1882b4bf4ca4aa15ed2827eec179`). Kabsch tables on the constructed starts confirm the intended identities (σ/κ operators act exactly; mirrors are exact enantiomers, improper RMSD ≈ 0).

## 3. GFN2-xTB energies of the intact-anion surface

All candidates optimized at GFN2-xTB (charge −1, multiplicity 1, strict electronic-state check; batches `xtb-opt-cands-1`, `xtb-opt-ME-2`, `xtb-opt-Y-1`):

| candidate | core after opt | axial torsions (°) | metal helicity | ΔE vs A (kJ/mol) |
|---|---|---|---|---|
| **A (crystal type, homochiral C2)** | intact | +77.5 / +77.5 | matched | **0.0** |
| Y (independent κκ start) | intact | +77.2 / +77.4 | matched | +0.1 (same minimum) |
| mirror-A | intact | −76.4 / −76.4 | matched | +0.4 (enantiomer noise) |
| **B (heterochiral, matched metals)** | intact | +75.3 / −72.0 | matched | **+4.3** |
| mirror-B | intact | −75.3 / +72.0 | matched | +4.3 |
| C, D | **ring-opened** (2 μ-Cl, Ru–Ru 3.579 Å) | — | — | +59.7 / +59.8 |
| E | 2 μ-Cl | — | mismatched | +82.5 |
| D6 | 1 terminal detached | — | mismatched | +97.3 |
| M / mirror-M (ρ meso) | distorted μ-Cl 2.585 Å | — | mismatched | +161.7 / +163.1 |

Only the homochiral family (A) and the heterochiral family (B) survive relaxation with the intact face-sharing Ru₂(μ-Cl)₃ core. **Both are true minima**: Hessians give 417 real modes, **zero imaginary frequencies** for each (jobs `job_4b9e4532fe67405992dc087d5fc4e565`, `job_cd12ebc009974d6e83fa72f42dfa192e`), so the 4.3 kJ/mol gap is a genuine diastereomer gap. Kabsch: B vs A proper/improper = 3.41/4.04 Å (distinct diastereomers); A vs mirror-A improper 0.11 Å; B vs mirror-B improper 0.01 Å (exact enantiomer pairs).

## 4. DFT confirmation (r2SCAN-3c, ORCA 6.1.1)

- Single points on the GFN2 geometries: B − A = **+0.33**, mirror-A − A = **+0.61** kJ/mol → at this geometry level the two diastereomers are close, and the mirror splitting defines the numerical noise floor (~0.5 kJ/mol).
- Full Loose re-optimizations (jobs `job_d26b81240ef64d1db6cb94e922dd6687` = A, `job_9301845cccfa4564a6f65731f6303ca0` = B, 24 cores, ~2.1 h and ~3.4 h): both keep the intact core and their character (A: torsions +72.2/+72.2, C2; B: +69.9/−66.6, C1; proper RMSD DFT-A vs xtb-A = 0.18 Å). **Relaxed DFT gap B − A = +2.27 kJ/mol**, i.e. the homochiral minimum remains the lower one at both levels.

## 5. Free energy and populations at 298 K

Harmonic RRHO from the xTB Hessians (identical formula/mass; translational terms cancel; symmetry numbers σ = 2 for C₂-A vs 1 for C₁-B; `outputs/stereo/final_stereo.json`):

- GFN2-xTB: ΔE = +4.28 → **ΔG₂₉₈ = +4.43 kJ/mol**, K(B/A) = 0.17 → **~86% homochiral**.
- r2SCAN-3c (xTB thermal corrections): ΔE = +2.27 → **ΔG₂₉₈ ≈ +2.4 kJ/mol**, K ≈ 0.38 → **~73% homochiral**.

The accessible arrangements are therefore **not thermodynamically equivalent**, but the preference is modest: the equilibrium population favors the crystal-type homochiral diastereomer roughly **3:1 down to ~7:3**, while each diastereomer's own enantiomers remain exactly degenerate (a racemic sample either way).

## 6. Molecular origin of the preference

- **Steric fit of the phenyl walls** (`outputs/stereo/contacts.json`): in B the two propeller-like ligands pack tighter — minimum inter-ligand H···H **2.728 Å (B) vs 2.968 Å (A)** and **14 vs 8** H···C contacts below 3.2 Å.
- **Distortion/interaction decomposition** (frozen fragments, GFN2-xTB; `outputs/stereo/frag.json`): the ligand strain difference B−A is only +5 kJ/mol but the **Ru₂Cl₅ core must distort 12.1 kJ/mol more** in B (μ-Ru–Cl spread 2.36–2.47 Å vs 2.41–2.42 in A); the somewhat better ligand→core interaction in B (−11.4 kJ/mol) offsets most of the +15.7 kJ/mol strain penalty, netting the observed +4.3 kJ/mol.
- **Meso (Ci) arrangements are excluded**: the ρ-meso optimization ring-opens/distorts the core (+162 kJ/mol, no clean minimum), and the ideal Ci construction on the relaxed B template forces a 1.08 Å donor–ligand contact; both tight and crude optimizations abort (`job_1681614553704e149b9c73101a6a0b49`, `job_3a3e87073b3b4ba18a0b0c78c1095c2e`). Matching both metal configurations while inverting one ligand twist is geometrically incompatible with an intact face-sharing bioctahedron here.

## 7. Relation to the experimental salt structure

Three levels must be distinguished, and the evidence separates them cleanly:

1. **Intramolecular relative handedness**: the crystal anion is homochiral (Rₐ,Rₐ, matched metals) — and this is exactly the **global intact-core minimum** computed for the isolated anion. The configuration seen crystallographically is consistent with intrinsic molecular energetics.
2. **Sample enantiomeric composition**: C 2/c (centrosymmetric, Z = 4, general position) ⇒ **racemate** — the sample contains equal amounts of both homochiral enantiomers. This is a crystallographic necessity, not an energetic selection, and it is distinct from the diastereomer preference (which acts on relative handedness, not absolute).
3. **Salt environment**: the diethylammonium N–H···Cl hydrogen bonds (2.418/2.797 Å) anchor chlorides that are present in both diastereomers' shells with the same donor set; nothing in the documented first-shell salt contacts discriminates A from B. Quantitative packing-energy comparison of the two diastereomeric salts was deliberately not attempted (out of scope; would require periodic lattice-energy methods and the excluded butanol network).

## 8. Honest uncertainties

- The gap is method-sensitive: 4.3 (GFN2) vs 2.3 (r2SCAN-3c) kJ/mol → homochiral fraction 73–86%. Direction robust, magnitude ±2 kJ/mol.
- No solvent/counterion in the QM model; populations are gas-phase equilibrium estimates.
- Kinetics of atropisomer interconversion not computed (out of scope per task); thermodynamic preference may or may not be expressed if interconversion is slow.
- Conformer search is candidate-based (operator-driven), not exhaustive; a higher-lying heterochiral conformer below the homochiral one cannot be strictly excluded, though none was found among ~12 starts.
- Failed/invalid attempts preserved: CIF-parser iterations (`job_de64c6307fd3414ca2d42c3ea452c485` … `job_3755a2e1324343e39581f764560da90b`), odd-electron fragment state rejections (`job_cf11405e9cdb4c82bc1c02ae815a50fb`), pre-missed input paths (`batch_068515432d7b41af999c85508efd4ada`), meso aborts above.

## 9. Bottom line

> For the intact [{RuCl(BIPHEP)}₂(μ-Cl)₃]⁻ anion, ligand-handedness arrangements are **preferentially populated rather than equivalent**: the homochiral (Rₐ,Rₐ)/(matched-metal) C₂ arrangement found in the crystal is the lowest intact-core minimum, the heterochiral (Rₐ,Sₐ)/(matched-metal) C₁ diastereomer is a genuine second minimum +2.3 to +4.3 kJ/mol above it (≈73–86% homochiral at 298 K), inversion-related "meso" forms are inaccessible without core distortion, and the sample as crystallized is racemic by space-group symmetry — the diastereomer preference is intramolecular and steric (tighter phenyl-wall packing forcing a distorted Ru₂Cl₅ core in the heterochiral form), not a consequence of the counterion environment.

**Key artifacts**: `outputs/stereo/final_stereo.json` (all descriptors/energies/Kabsch/RRHO), `outputs/stereo/expand_meta.json`, `outputs/stereo/opt/*.xyz`, `outputs/stereo/contacts.json`, `outputs/stereo/frag.json`, job records under `outputs/execution_jobs/`, action results under `outputs/execution_results/`.
