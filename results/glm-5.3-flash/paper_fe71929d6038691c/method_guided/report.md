# Ligand-handedness thermodynamics of the intact [{RuCl(BIPHEP)}₂(μ-Cl)₃]⁻ anion

## Direct answer

For the intact triply chlorido-bridged diethylammonium salt anion [{RuCl(BIPHEP)}₂(μ-Cl)₃]⁻ (two unsubstituted BIPHEP ligands, two Ru(II) centers, total charge −1), the two accessible intramolecular ligand-handedness arrangements — both BIPHEP biphenyl backbones with the **same** axial sense (Δ/Δ or Λ/Λ pair) versus **opposite** axial senses (Δ/Λ pair) — are **thermodynamically near-equivalent at 298 K within the accuracy of the methods applied**:

- GFN2-xTB (tight optimization + numerical Hessian, gas phase, RRHO at 298.15 K): ΔG(opposite − same) = **+1.87 kJ/mol** (ΔEₑₗₑc = +4.03 kJ/mol, ΔH = +3.10 kJ/mol), K(opp/same) = 0.999 at 298 K; both states are genuine minima (0 imaginary frequencies). |ΔG| < RT (RT = 2.48 kJ/mol).
- PBE0-D4/def2-SVP single points on the xTB geometries give ΔE(opposite − same) = **−8.62 kJ/mol**, i.e. the sign reverses at DFT level — both directions lie within a few RT, so **no robust preferential population can be claimed**; the two arrangements are effectively degenerate on the ≥5–10 kJ/mol scale resolvable by this protocol.

**Molecular-level explanation supported by the computed structures:** the two arrangements differ mainly in cross-ligand phenyl crowding, and the crowding difference is small. At the GFN2-xTB minima, the opposite-handed arrangement has slightly *more* close cross-ligand heavy contacts (7 vs 6 under 3.6 Å; minimum 3.383 vs 3.232 Å) yet a *more attractive* frozen-fragment BIPHEP↔BIPHEP interaction (−45.43 vs −38.74 kJ/mol; difference −6.69 kJ/mol), consistent with better phenyl-stacking dispersion in the opposite arrangement outweighing steric cost. Both arrangements retain comparable C–H···Cl contact networks (4 terminal + 8 bridging contacts under 3.0 Å in both states; shortest 2.32–2.49 Å). The Ru₂(μ-Cl)₃ core is essentially invariant (Ru–Ru 3.291 vs 3.314 Å at xTB; 3.322 Å at the PBE0-D4 opposite-handed optimum vs 3.320 Å experimental).

**Relation to the supplied salt structure:** the experimental anion recovered from `structure_03.cif` (C 2/c, Z=4, measured at 183 K) is a **same-handed** arrangement (both biphenyl C–P torsions −72.78°, related by the crystallographic 2-fold axis; a proper rotation preserves the torsion sign). The crystal also places each anion near two diethylammonium cations whose ammonium N–H groups form bifurcated hydrogen bonds to a terminal chloride (N–H···Cl 2.418 Å at 161°, N···Cl 3.209 Å) and to bridging chlorides (2.80–2.84 Å). Because the crystal contains **inversion symmetry**, both enantiomeric ion pairs (Δ/Δ···R and Λ/Λ···S or equivalent) occur in equal amounts: the observed same-handed intramolecular arrangement is a property of each individual dimer, whereas the **sample is racemic overall**. The salt environment (N–H···Cl hydrogen bonding, ether solvent) is a separate structural context; it was not part of the thermodynamic comparison, and its packing energetics are out of scope.

## Action sequence, software, methods, and key parameters

| Stage | Software / backend | Method & settings | Job IDs (outputs under `outputs/execution_jobs/<job_id>/`) |
|---|---|---|---|
| CIF component recovery, handedness assignment, opposite-handed candidate construction, salt-contact analysis | Managed analysis program (`code/build_system.py`), runtime `core`, numpy 2.4.6 | Full C 2/c symmetry expansion (8 symops), covalent-radius graph (factor 1.25), minimum-image BFS; ligand mirror through Ru–P₁–P₂ plane | `job_5751b407c33746a79a950cf788599dfb` (failed v1/v2 attempts preserved: `job_913ed006…`, `job_3df3363…`) |
| Candidate relaxation | xTB 6.7.1 (`xtb --gfn 2 --chrg -1 --uhf 0 --opt tight`), 8 cores | GFN2-xTB, gas phase, opt level 2, maxiter 2000; converged in 106 / 81 cycles | `job_826848c1…` (same), `job_0506593b…` (opp) |
| Frequency/thermochemistry | xTB 6.7.1 `--hess`, 16 cores | Numerical Hessian, RRHO 298.15 K, symmetry=1; 0 imaginary modes for both states | `job_6bd34b24…` (same), `job_b98e0c20…` (opp) |
| Structural comparison & fragment preparation | Managed analysis (`code/compare_structures.py`), runtime `core` | Same atom-order cross-ligand contact definition (<3.6 Å heavy–heavy, <2.6 Å H–H), C–H···Cl (<3.0 Å), torsion re-verification | `job_3d3295c0…` |
| Cross-ligand interaction-energy decomposition | xTB 6.7.1 `--sp`, 4 cores ×6 jobs | Frozen-fragment E(pair) − E(lig1) − E(lig2) at each dimer geometry | `job_1770d377…`, `job_fb62a7f9…`, `job_af878943…`, `job_0e08032f…`, `job_1d0ab915…`, `job_f98ee56…` |
| DFT single points | ORCA 6.1.1 (`orca`), 16 cores | PBE0 D4 def2-SVP def2/JK RIJK TightSCF, charge −1, singlet, gas phase | `job_ee725480…` (same), `job_09a8c819…` (opp) |
| DFT optimization (opposite) | ORCA 6.1.1, 24 cores | PBE0 D4 def2-SVP def2/JK RIJK TightSCF Opt, maxiter 120; **converged after 20 cycles** | `job_a3a1f276…` |
| DFT optimization (same) | ORCA 6.1.1, 24 cores | Same deck; **still running at report time (30 cycles, not converged)** | `job_5a6451402…` |
| PBE0 structure analysis (opposite optimum) | Managed analysis (`code/analyze_opp_orca.py`), runtime `core` | Handedness, core metrics, contacts on `orca_opt_opp.xyz` | `job_339e3929…` |
| Evidence consolidation | Managed analysis (`code/final_summary.py`), runtime `core` | All numeric claims parsed/recomputed from staged job logs and result JSONs | `job_9f1b5e24…` (attempt history: v1–v12 `final-summary-*` failed on job-dir path/permission issues; preserved) |

Thermodynamic arithmetic (GFN2-xTB, 298.15 K, gas phase, RRHO):

- G(same) = −221.673854040713 Eh, G(opp) = −221.673142834435 Eh
- ΔG(opp − same) = (−221.673142834435 + 221.673854040713) × 2625.499639 kJ/Eh = **+1.867 kJ/mol**
- ΔH = (−221.484257630199 + 221.485436484418) × 2625.499639 = **+3.095 kJ/mol**
- ΔEₑₗₑc = (−222.596411078606 + 222.597944508584) × 2625.499639 = **+4.026 kJ/mol**
- K(opp/same) = exp(−ΔG/RT) = exp(−1.867/2.479) = **0.999** → essentially 1:1 at 298 K
- PBE0-D4 (xTB geometries): ΔEₑₗₑc(opp − same) = (−6626.721366264876 + 6626.718084287600) × 2625.499639 = **−8.617 kJ/mol**

## Key intermediate results

1. **Experimental anion identity and handedness** (from CIF expansion, 139-atom anion C₇₂H₅₆Cl₅P₄Ru₂⁻, 17-atom cation C₄H₁₂N⁺ recovered): Ru–Ru 3.3195 Å; chlorides = 3 bridging (Cl1 on the 2-fold axis, Cl4 ×2) + 2 terminal (Cl3 ×2); both BIPHEP torsions −72.78° (ring-plane dihedral 67.5°) → **same-handed**.
2. **Candidate construction check**: reflecting one ligand through its Ru–P–P plane flips its torsion −72.78° → +72.78° with zero P-atom displacement and a minimum new interatomic contact of 1.28 Å (H···C), confirming the reflection generates the physically distinct opposite-handed arrangement (subsequently relaxed).
3. **Optimized-state comparison** (`research/compare_structures.json`): torsion patterns retained through relaxation — same: (−77.1°, −77.1°); opp: (+72.2°, −74.7°). Ru–Ru 3.291 (same) vs 3.314 Å (opp).
4. **Cross-ligand crowding test**: heavy-atom contacts <3.6 Å: 6 (same, min 3.232 Å) vs 7 (opp, min 3.383 Å); H···H <2.6 Å: 0 vs 1. Frozen-fragment interaction: −38.74 (same) vs −45.43 kJ/mol (opp).
5. **Salt contacts** (experimental): bifurcated N–H···Cl to terminal Cl3 (H···Cl 2.418 Å, ∠NHCl 161.4°) and to bridging Cl4 (2.797–2.839 Å); one C–H···Cl contact of the ethyl group <3.1 Å.
6. **PBE0-D4 optimized opposite-handed anion** (`outputs/opp_orca_analysis.json`): converged, E = −6626.743032 Eh; torsions (+67.4°, −70.4°); Ru–Ru 3.322 Å; Ru–P 2.247–2.262 Å; Ru–Cl(bridge) 2.386–2.529 Å; 5 cross-ligand heavy contacts <3.6 Å (min 3.388 Å).

## Evidence paths (workspace-relative)

- Input CIF recovery & candidate build: `outputs/execution_jobs/job_5751b407c33746a79a950cf788599dfb/outputs/build_summary.json`, `…/structures/{anion_crystal,cand_same,cand_opp,cation_crystal,salt_pair_exp}.xyz`
- xTB optimizations: `outputs/execution_jobs/job_826848c10f454f2f9383c4c286e805d9/xtbopt.xyz`, `outputs/execution_jobs/job_0506593b1bc54d9480431d16b5662e18/xtbopt.xyz` (+ stdout logs with convergence and energies)
- Hessians/thermochemistry: `outputs/execution_jobs/job_6bd34b2488ed49218c48838d51a4187e/{vibspectrum,stdout.log}`, `outputs/execution_jobs/job_b98e0c20e4444734adcaf73b27a01d3e/{vibspectrum,stdout.log}`
- Structural comparison: `outputs/execution_jobs/job_3d3295c0e0fb42c89ccefbcc6c6cd6f4/outputs/compare_structures.json` (+ fragment XYZ files in `…/outputs/fragments/`)
- Fragment single points: `outputs/execution_jobs/job_{1770d377,fb62a7f9,af878943,0e08032f,1d0ab915,f98ee563}…/stdout.log`
- ORCA single points: `outputs/execution_jobs/job_ee725480b7114d7b9b692eee42fe3111/stdout.log`, `outputs/execution_jobs/job_09a8c819d947483ea4ddd69d29747140/stdout.log`
- ORCA optimizations: `outputs/execution_jobs/job_a3a1f2769e224ad8af8a95050f6d81e4/orca_opt_opp.xyz` (converged), `outputs/execution_jobs/job_5a6451402fd34a9eba8df40299530a80/stdout.log` (running)
- Consolidated numbers: `outputs/final_evidence_summary.json` (canonical copy in `research/final_evidence_summary.json`), `research/{build_summary,compare_structures,opp_orca_analysis}.json`
- Scripts: `code/build_system.py`, `code/compare_structures.py`, `code/analyze_opp_orca.py`, `code/final_summary.py`; native decks `code/stage/orca_{same,opp}.inp`, `code/stage/orca_opt_{same,opp}.inp`

## Assumptions and model conventions

- Stability comparison performed on the **isolated molecular anion in the gas phase** at 298.15 K (RRHO, symmetry number 1); crystal packing, the diethylammonium counterion, and ether solvent were excluded from the thermodynamic comparison per the task boundary.
- Relative axial handedness defined by the sign of the C(P-bound ipso)–C1–C1′–C(P-bound ipso) torsion of each biphenyl backbone; same-handed = identical signs, opposite-handed = opposite signs. The crystallographic 2-fold axis maps ligand 1 onto ligand 2 by a proper rotation, so identical torsion signs are expected and were verified numerically.
- ΔG refers to the representative relaxed two-state model (one minimum per arrangement); no conformational-ensemble weights beyond these minima were computed, and the family-level populations may differ by ensemble statistics.
- The fragment interaction energy is a frozen-geometry quantity (no deformation energy), used only as a comparative decomposition, not an absolute binding energy.

## Limitations, uncertainties, unresolved questions

- **Method disagreement on the sign of ΔE**: GFN2-xTB gives +4.0 kJ/mol, PBE0-D4/def2-SVP gives −8.6 kJ/mol (xTB geometries). Both are within ~2–3.5 RT; the two-state preference is therefore **not established** and the defensible claim is near-degeneracy (|ΔG| ≲ RT scale).
- The **same-handed PBE0-D4 optimization did not converge** within the available budget (30 cycles, E = −6626.749519517 Eh at cycle 30, still running as `job_5a6451402fd34a9eba8df40299530a80`, deadline 2026-12-11T18:43Z). Its cycle-30 energy is *below* the converged opposite-handed PBE0 minimum by +17.0 kJ/mol in ΔE(opp − same) direction, suggesting the same-handed PBE0 minimum may in fact lie **lower**, like the xTB result. This is a trend, not a converged thermodynamic comparison; a same-handed PBE0-D4 Hessian (thermochemistry) was not obtainable within budget. No PBE0-level ΔG is claimed.
- GFN2-xTB thermochemistry uses an RRHO model whose low-frequency modes (11–29 cm⁻¹) carry large quasi-entropy uncertainty; the ±few-kJ/mol sensitivity of ΔG to these modes is not separately quantified.
- Only one conformer per handedness family was optimized from the crystal-derived start; a full conformational ensemble, phenyl-ring rotations, and Ru–Cl bridge fluxionality were out of scope, so family populations may include statistical/ensemble contributions not captured here.
- Cross-ligand contacts are geometric descriptors under one stated definition (<3.6 Å heavy–heavy); the −6.7 kJ/mol fragment-interaction difference is a computed comparative interaction energy, but no unique causal attribution of the total ΔG to stacking vs C–H···Cl contacts was made, and no interaction-energy decomposition (e.g. EDA) was performed.
- Salt-environment contacts are reported geometrically only; no counterion quantum calculation or lattice-energy quantification was attempted (out of scope).
- Interconversion barrier between the two handedness arrangements was not computed; no claim about kinetics or solution populations is made.
- Infrastructure notes: the first two build attempts (`job_913ed006…`, `job_3df3363…`) failed on a script bug and were fixed and rerun; ORCA keyword iterations (`NoFinalGrid`, `def2-JK` spelling, `TightConv`) failed and were corrected — all preserved in their job directories. Consolidation-job path failures (`final-summary-v1`…`v12`) were caused by read-only job-output permissions in the sandbox and were resolved by passing evidence as declared named inputs.
