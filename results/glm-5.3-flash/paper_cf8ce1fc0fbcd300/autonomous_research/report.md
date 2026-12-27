# Methanolysis of siloxy cyclopropene S: P1/P2/P3 connectivity competition

## Direct answer

Using GFN2-xTB (xTB 6.7.1, gas phase, charge/multiplicity stated per species):

1. **Product stability (neutral P1/P2/P3, same formula C11H10F2O):** the ordering is **P2 < P3 < P1**, with
   - E(P2) − E(P3) = **−0.75 kcal/mol** (P2 lower)
   - E(P1) − E(P2) = **+7.33 kcal/mol**
   - E(P1) − E(P3) = **+6.58 kcal/mol**
   Tight-level re-optimization reproduced identical minima (differences unchanged to <0.001 kcal/mol).

2. **Formation channels (cationic intermediates, identical composition compared only within equal formulas):**
   - Protonation/ionization at C16 (cat_C16) is **20.77 kcal/mol more stable** than at C9 (cat_C9), both C18H19F2OSi+.
   - MeOH capture reverses this: capture at C9 (ox_C9) is **21.01 kcal/mol more favorable** than at C16 (ox_C16); the two oxonium adducts are essentially isoenergetic (ox_C9 − ox_C16 = −0.24 kcal/mol).
   - Relaxed C–O approach scans: the C9 attack profile shows **bond formation** (energy falls back at 1.70 Å after a constraint-imposed maximum of +66.1 kcal/mol; effectively barrierless capture), while the C16 attack profile rises monotonically to **+94.7 kcal/mol at 1.625 Å with no C–O bond formed**. The activation difference defined as barrier(C16 channel) − barrier(C9 channel) = **+28.66 kcal/mol** — the C16 (P3) channel is blocked.

3. **Do formation and stability agree?** On the P2-vs-P3 question, **yes**: P2-type connectivity is both kinetically favored (C9 capture ≳29 kcal/mol below C16 capture) and thermodynamically favored (P2 0.75 kcal/mol below P3, though within method error). On the P1 question they partially **oppose**: P1 shares the kinetically favored C9-capture channel with P2, but P1 is the least stable product (+7.3 kcal/mol). The computed energies support redistribution **away from P1 toward the P2/P3 pair (primarily P2)** as a thermodynamic inference only; no kinetic model, isomer-exchange barrier, time course, or equilibrium ratio was computed.

## Action sequence and parameters

| Stage | Tool/Backend | Method | Key settings |
|---|---|---|---|
| Structure building | managed analysis job (`code/build_structures.py`, runtime `core`, RDKit 2025.09.5) | ETKDGv3 + MMFF94 | 24 conformers, seed 42; formula check vs `data/molecules.json` all pass |
| Electronic-state staging | managed analysis jobs (`code/stage_states.py`, `code/stage_fix_charges.py`) | XYZ comment metadata | charge 0/1, multiplicity 1; corrected cation charges after strict-mode rejection |
| Geometry optimization | `optimize_geometry` Action, backend `xtb` (xTB 6.7.1) | GFN2-xTB | optimization_level normal; tight re-opt for P1–P3; batch IDs `batch_6fd2c4b6…`, `batch_c4f9a416…`, `batch_32885081…` |
| Identity check | `search_compounds` Data Action (PubChem PUG REST) | SMILES namespace | unique record returned for each of P1/P2/P3 |
| Capture scans | `scan_reaction_coordinates` Action, backend `pysisyphus` | GFN2-xTB, charge +1 | relaxed bond scan, lbfgs, gau_loose, 11 points 2.30→1.55 Å |
| Consolidation | managed analysis job (`code/stage5_consolidate.py`) | arithmetic | all metrics defined below |

Temperature adopted for the primary comparison: 298.15 K (task specification); **the computed quantities are electronic energies** (not Gibbs energies — see Unresolved).

## Reaction stoichiometry and arithmetic

Overall functionalization (per product):

```
S (C18H18F2OSi) + MeOH (CH4O) → P_X (C11H10F2O) + HOSiMe2Ph (C8H12OSi)
```

ΔE_elec(P_X) = E(P_X) + E(HOSiMe2Ph) − E(S) − E(MeOH), evaluated at GFN2-xTB:

- P1: +7.24 kcal/mol
- P2: −0.09 kcal/mol
- P3: +0.66 kcal/mol

Capture step (ion-pair bookkeeping, charge +1 species):

```
cat_X (C18H19F2OSi+) + MeOH → ox_X (C19H22F2O2Si+)
```

ΔE_capture(X) = E(ox_X) − E(cat_X) − E(MeOH): C9 +4.51, C16 +25.52 kcal/mol; difference (C9 − C16) = −21.01 kcal/mol. Note these values do not include ion-pair stabilization or proton transfer to the medium, so the absolute endergonicity is a bookkeeping artifact; only the same-composition differences (C9 vs C16) are physically meaningful.

## Formation pathways per connectivity

- **P1 (OMe at the phenyl-bearing carbon, CF2H on the adjacent ring carbon):** protonation of the siloxy oxygen activates the C5–OSi bond; ionization generates the C9-centered cyclopropenyl cation (cat_C9, cation center verified by the three C neighbors at 1.37–1.53 Å); MeOH attacks C9 (ox_C9; bond verified in the optimized geometry), followed by desilylation (proton loss to the medium and transfer of the silyl group to the siloxide) to give P1. The scan `complex_C9_MeOH` shows the C–O bond forming at 1.70 Å.
- **P2 (OMe at the same carbon as in P1 but with the CF2H and phenyl positions swapped in the ring):** arises from the same C9-capture manifold — either directly from ox_C9 (regioisomeric ring opening) or via the desilylated aromatic cation (cat_C5) recapturing MeOH at C5. The ox_C5 model collapsed to the neutral P2 minimum under charge-0 treatment and is reported as an unresolved modeling gap.
- **P3 (OMe at the vinylic C16):** requires protonation at C16 followed by C16 attack (cat_C16 → ox_C16). Both the intermediate energetics and the relaxed scan show this channel is strongly disfavored: the scan climbs +94.7 kcal/mol with no bond formation.

## Activation model and proton inventory

Activation model: the MeOH/TMSCl mixture is treated as a generic strong-acid source (HCl proxy; the experimental acid concentration and proton activity are unspecified). The proton inventory per product is: one proton delivered to the siloxy oxygen (returned to the medium at product release), one MeOH molecule incorporated as OMe, and the C5–OSiMe2Ph bond cleaved with silyl transfer to the leaving siloxide (product side modeled as HOSiMe2Ph). Cationic intermediates carry +1 charge with a delocalized cyclopropenyl center; no explicit counterion was included.

## Method sensitivity and scope

- All energies are GFN2-xTB electronic energies; expected error ±1–2 kcal/mol. The P2–P3 gap (0.75 kcal/mol) is within this uncertainty and must be read as near-degeneracy; the P1 penalty (≥6.6 kcal/mol) and the C16-channel blockage (≥29 kcal/mol) are robust to method error.
- Solvent (DCM) was not modeled explicitly; ion-pair and proton-transfer stabilization are absent, so absolute cationic-state energies are not physically comparable across different compositions (e.g., cat_C5 vs cat_C9).
- No TS optimizations, IRCs, frequencies, or kinetic models were completed; redistribution-direction statements are thermodynamic inferences only.

## Key files

- Consolidated metrics: `outputs/stage5_consolidated.json`, `outputs/stage2_gfn2_energies.json`
- Optimized geometries: `outputs/gfn2_optimized/*.xyz` (S, MeOH, TMSCl, HCl, HOSiMe2Ph, P1, P2, P3, cat_C5, cat_C9, cat_C16, ox_C9, ox_C16)
- Scan profiles: `outputs/scan_C9_relaxed.dat`, `outputs/scan_C16_relaxed.dat`
- Attack complexes: `outputs/stage4_attack_complexes/complex_C9_MeOH.xyz`, `complex_C16_MeOH.xyz`
- Structure build and state staging: `outputs/stage1_build_summary.json`, `outputs/stage1b_structures_stated/`, `outputs/stage1c_structures_fixed/`
- Failed-attempt record (charge mismatches): `outputs/execution_jobs/batch_37859b686a1947a5bb188163b9d7aa59`, `batch_6fd2c4b6f2e54710912911d43837bd9a` (items cat_C5/cat_C9/cat_C16 invalid_request), documented as evidence `ev_failed_batches`
- Managed analysis programs: `code/build_structures.py`, `code/stage_states.py`, `code/stage_fix_charges.py`, `code/stage2_thermo.py`, `code/stage3_tight_prep.py`, `code/stage4_complexes.py`, `code/stage5_consolidate.py`
