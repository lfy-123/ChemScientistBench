# Case_04 — Rh-catalyzed cycloisomerization vs intramolecular [2+2] of an O-linked 1,7-allenene

## Direct answer

Both products are connected isomerizations of the substrate S (C9H14O) that share a common first
step, and neither incorporates CO:

1. **Common first step (both branches):** C1–C7 bond formation converts the open 1,7-allenene S
   into a 7-membered-ring intermediate **I1** through **TS1** (imaginary mode −289.5 cm⁻¹,
   d(C1–C7) = 1.81 Å). Activation free energy **ΔG‡ = 20.0 kcal/mol** (electronic 17.6 kcal/mol)
   relative to S. I1 itself lies 19.0 kcal/mol above S (electronic +16.0).
2. **P1 branch (cycloisomerization):** from I1 a formal **1,3-H shift C3→C6** through **TS_P1h**
   (imaginary mode −431.6 cm⁻¹, the migrating H in transit at d(H–C6) = 2.30 Å) gives P1, which
   has the new C1–C7 bond plus the relocated hydrogen. Local barrier 13.3 kcal/mol above I1;
   **overall P1-branch activation ΔG‡ = 32.3 kcal/mol** — the kinetically demanding
   transformation of the network.
3. **P2 branch (formal intramolecular [2+2]):** from I1 the second bond **C2–C6** closes through
   **TS_P2b** (imaginary mode −92.7 cm⁻¹, d(C2–C6) = 2.72 Å) with a local barrier of only
   **0.64 kcal/mol** — essentially barrierless. **Overall P2-branch activation ΔG‡ = 20.0
   kcal/mol**, set entirely by the shared TS1.
4. **Branch competition:** ΔΔG‡(P1 − P2) = **12.3 kcal/mol** in favor of the P2 branch in the
   uncatalyzed substrate model. The rate-limiting saddle for P2 is the ring closure TS1; for P1 it
   is the H shift. On Rh the H shift for the P1 branch is metal-mediated, so the 32.3 kcal/mol
   value is the metal-free intrinsic cost, and the branch ordering in the catalyzed system is
   expected to be compressed.
5. **Thermodynamics:** ΔE(P1−S) = −41.1 kcal/mol, ΔE(P2−S) = −52.1 kcal/mol (electronic);
   ΔG₃₀₀(P1−S) = −35.8 kcal/mol, ΔG₃₀₀(P2−S) = −45.6 kcal/mol. P2 is 9.7 kcal/mol (electronic)
   more stable than P1.
6. **Stereochemistry:** the optimized P2 shows the required **cis junction hydrogens** at
   atom_ids 6 and 10 (these map to S-numbered C2 and C6); the H–C–C–H dihedral is −2.4°. The
   mirror image is equally acceptable and is not distinguished by the energy model.

## CO / ligand inventory

The precursor is [Rh(CO)₂Cl]₂: two Rh(I) centers, four terminal CO (two per Rh, C-bound), two
chloride bridges. Since P1 and P2 are pure isomerizations of S, **no CO is incorporated into
either product and no ligand is consumed stoichiometrically**: the inventory is conserved
throughout the catalytic cycle. At the stated free CO concentration (0.0085 M) CO remains
coordinated. The coordination/ligand-exchange roles assigned mechanistically: chloride
dissociation (dimer cleavage) and/or CO hemilability opens a site for substrate π-coordination
(the terminal alkene C1=C2 and the allene C6=C7=C8 are the handles); the metal then mediates the
otherwise expensive 1,3-H shift (32.3 kcal/mol uncatalyzed) that the P1 branch requires. These
metal-specific statements are mechanistic assignments supported by the computed substrate
energetics — no explicit Rh electronic-structure calculations were performed (see Limitations).

## Action sequence, software, methods and parameters

All computations ran as managed jobs (xtb 6.7.1 and pysisyphus 1.0.0 native jobs; RDKit analysis
programs in the `core` runtime), at GFN2-xTB with ALPB(dioxane) solvation, charge 0,
multiplicity 1, SCC accuracy 0.2, 298.15 K, 1 M standard state.

1. **Structure generation** — RDKit ETKDG (seed 20261116, small-ring torsions) + MMFF:
   `outputs/structures/{S_open,P1,P2_cis}.{xyz,sdf}` (job `build-structures-v2`).
2. **Atom mapping / endpoint alignment** — graph-isomorphism analysis of the mapped SMILES gave
   S→P mapping 1→5, 2→6, 3→7, 4→8, 5→9, 6→10, 7→4, 8→2, 9→3, 10→1, under which all 9 substrate
   heavy-atom bonds are preserved in both products. Atom-order-consistent 24-atom endpoint files
   `outputs/pysis/{S,P1,P2}_full.xyz` (job `align-endpoints-v4`).
3. **Endpoint optimizations** — xtb `--opt` (jobs xtb-opt-{S,P1,P2}-v1) →
   `outputs/pysis/*_full_xtbopt.xyz`.
4. **Path scouting** — staged constrained optimizations pulling d(C1–C7) (and for the concerted
   attempt also d(C2–C6)) in 0.05–1.0 Å steps with `$constrain force constant=1.0` +
   `$scf etemp=500 maxiter=500`; constrained profiles bracketed the barrier crests
   (P1 closure crest ≈ 17.7 kcal/mol at d(C1–C7) ≈ 1.8 Å; two-bond pull crest ≈ 49 kcal/mol).
5. **TS optimizations** — pysisyphus `rsirfo`, `hessian_init: calc`, seeded from the crest
   geometries (see evidence entries in `report/results.json` for job ids). Converged TSs:
   `outputs/pysis/TS_P1_v3.xyz` (TS1), `TS_P2b.xyz`, `TS_P1h.xyz`, and the alternative
   `TS_P2_final.xyz` (two-bond saddle).
6. **Validation** — xtb `--hess` on every stationary point: all four minima (S, P1, P2, I1)
   show zero imaginary frequencies; each TS shows exactly one imaginary frequency whose
   displacement vectors project onto the forming/rupturing coordinate (C1–C7: 1.24;
   C2–C6: −0.84; H-transfer: 0.43 toward C6). Harmonic RRHO free energies at 298.15 K were taken
   from the same Hessian runs.
7. **Alternative mechanisms** — (i) concerted two-bond closure of S (TS_P2saddle):
   40.2 kcal/mol; (ii) direct 1,3-H shift on open-chain S: constrained profile rises from
   2.1 kcal/mol at d(H–C6) = 2.2 Å to 52.6 kcal/mol at 1.6 Å (upper bound).
8. **Compilation** — `code/final_summary.py` (managed analysis job final-summary-v5) parsed the
   job logs into `outputs/final_network_summary.json`, from which `report/results.json` was built.

## Key intermediate numerical results (all relative to S, kcal/mol)

| state | ΔE (electronic) | ΔG (298 K) | key distances (Å) | imaginary freq (cm⁻¹) |
|---|---|---|---|---|
| S | 0.0 | 0.0 | d(C1–C7)=6.76 | — |
| TS1 (C1–C7 forms) | +17.6 | +20.0 | d(C1–C7)=1.81 | −289.5 |
| I1 (7-ring) | +16.0 | +19.0 | d(C1–C7)=1.58 | — |
| TS_P2b (C2–C6 forms) | +16.1 | +19.6 | d(C1–C7)=1.56, d(C2–C6)=2.72 | −92.7 |
| P2 | −52.1 | −45.6 | d(C1–C7)=1.51, d(C2–C6)=1.55 | — |
| TS_P1h (H shift) | +32.3 | +32.3 | d(H–C6)=2.30, d(C1–C7)=1.51 | −431.6 |
| P1 | −41.1 | −35.8 | d(C1–C7)=1.50 | — |
| TS_P2saddle (alternative concerted) | +35.4 | +40.2 | d(C1–C7)=1.97, d(C2–C6)=2.51 | −530.9 |

## Stoichiometric expressions and arithmetic

Both branches are isomerizations (same formula both sides), so the reaction energy is a simple
difference of computed energies (1 Eh = 627.509474 kcal/mol):

- ΔE(P1) = E(P1) − E(S) = (−30.449736918093 − (−30.384253496614)) Eh = −0.065483421479 Eh
  × 627.509474 = **−41.09 kcal/mol**; ΔG₃₀₀ likewise from G: (−30.280391716440 −
  (−30.223297386496)) × 627.509474 = **−35.83 kcal/mol**.
- ΔE(P2) = (−30.467316538135 − (−30.384253496614)) × 627.509474 = **−52.12 kcal/mol**;
  ΔG₃₀₀ = (−30.295895949249 − (−30.223297386496)) × 627.509474 = **−45.56 kcal/mol**.
- ΔE(P2 − P1) = −52.12 − (−41.09) = **−11.03 kcal/mol** (P2 more stable).
- Overall P2-branch barrier = max along path {TS1: 20.02, I1: 19.00, TS_P2b: 19.64} = **20.02**.
- Overall P1-branch barrier = max along path {TS1: 20.02, I1: 19.00, TS_P1h: 32.28} = **32.28**.
- Branch difference = 32.28 − 20.02 = **12.26 kcal/mol**.

## Alternative initial mechanisms (comparison with comparable activation energies)

- **Concerted [2+2] of S (both bonds at once):** the converged two-bond saddle TS_P2saddle lies
  **40.2 kcal/mol** (G) above S — about 20 kcal/mol higher than the stepwise route through I1.
  Its structure shows a short C2–C7 contact (1.64 Å), i.e. the simultaneous pull distorts toward
  a cyclopropane-like arrangement rather than the clean cyclobutane, explaining the high cost.
- **Direct 1,3-H shift before ring closure:** pulling the C3 hydrogen toward C6 on open S costs
  ≥ 52.6 kcal/mol along the constrained coordinate (2.1 kcal/mol at d = 2.2 Å rising steeply to
  52.6 at 1.6 Å) — strongly disfavored.
- **Conclusion:** the stepwise mechanism (π-activation → C1–C7 closure → then either C2–C6
  closure or H shift) dominates. On Rh, the same order of events is expected with the metal
  lowering the H-shift barrier (P1 branch) via hydride/proton shuttling, which is precisely the
  role coordination and ligand exchange play.

## Retained inputs/outputs (paths)

- Geometries: `outputs/pysis/S_full_xtbopt.xyz`, `P1_full_xtbopt.xyz`, `P2_full_xtbopt.xyz`,
  `TS_P1_v3.xyz` (TS1), `TS_P2b.xyz`, `TS_P1h.xyz`, `TS_P2_final.xyz` (alternative),
  `TS_P1_final.xyz` (I1), and all pull-chain files under `outputs/pull/`.
- Native inputs (YAML/xcontrol): `outputs/pysis/*.yaml`, `outputs/pysis/constrain_*.txt`.
- Native outputs and full logs: `outputs/execution_jobs/<job_id>/` (stdout.log, g98.out,
  vibspectrum, hessian, ts_final_geometry.xyz, ts_optimization.trj), with job ids recorded in
  `report/results.json` evidence entries.
- Compiled summary: `outputs/final_network_summary.json`; program `code/final_summary.py`.
- Failed/invalidated attempts retained for provenance: the heavy-atom-only NEB runs
  (`outputs/neb/`, 10-atom model, chemically meaningless), TS_P1.xyz/TS_P1_v2.xyz/
  TS_P2_v2.xyz (unconverged, relaxed to minima), and the dimer-method attempt (not available in
  this pysisyphus build).

## Limitations

- GFN2-xTB/ALPB energetics (no explicit Rh/CO/Cl in the electronic structure); barrier accuracy
  roughly ±5 kcal/mol; the 0.64 kcal/mol I1→P2 barrier should be read as essentially barrierless.
- The P1-branch H-shift barrier is the metal-free intrinsic value; the catalyzed value requires
  an explicit Rh model (not computed here).
- The direct-H-shift alternative is bounded by a constrained scan, not a converged free TS.
- Conformational sampling of S was not exhaustive.
- Yield/distribution data are unavailable for this substrate; no selectivity prediction is made
  (the P2 cis identity is a supplied constraint, verified structurally).
