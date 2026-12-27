# Case 09 — TfOH/HFIP-promoted adamantylative cyclization of an E-alkenoic acid vs an E-alkenyl sulfonamide

## Direct answer

Both supplied trans products are reachable by a computation-supported sequence in which 1-adamantanol is converted (via the HFIP ether) to the 1-adamantyl cation, which adds to the alkene and is captured intramolecularly by the substrate's own O or N nucleophile, followed by deprotonation. The computed quantities (all Gibbs energies at 293.15 K, B97-3c/SMD electronic energies on GFN2-xTB geometries with GFN2 thermal corrections, 1 atm gas standard state within the thermal term; solvent model SMD(2,2,2-trifluoroethanol) as the declared surrogate for HFIP):

| Quantity | Value |
|---|---|
| Ether formation: AdOH + HFIP → Ad–O–CH(CF₃)₂ + H₂O | **+0.92 kcal/mol** |
| Ether ionization: Ad-ether + TfOH → Ad⁺ + OTf⁻ + HFIP | **−2.16 kcal/mol** |
| Local cyclization (acid): Ad⁺ + (E)-hex-3-enoic acid → protonated trans lactone (+1) | **+5.76 kcal/mol** |
| Local cyclization (amide): Ad⁺ + tosyl alkenyl amide → protonated trans pyrrolidine (+1) | **−18.60 kcal/mol** |
| **ΔΔG (local cyclization, acid − amide, compatible separated-fragment reference)** | **+24.36 kcal/mol** |
| Deprotonation: oxonium + OTf⁻ → lactone + TfOH | **−15.93 kcal/mol** |
| Deprotonation: ammonium + OTf⁻ → pyrrolidine + TfOH | **+8.44 kcal/mol** |
| **Net reaction (acid):** AdOH + (E)-hex-3-enoic acid → trans lactone + H₂O | **−11.42 kcal/mol (−47.8 kJ/mol)** |
| **Net reaction (amide):** AdOH + tosyl alkenyl amide → trans pyrrolidine + H₂O | **−11.41 kcal/mol (−47.7 kJ/mol)** |

Local bond-forming events: the C(Ad)–C(alkene) formation is **barrierless** in relaxed GFN2-xTB scans for both substrates (monotonic descent from the separated Ad⁺ + substrate reference; the loose acid encounter saddle is 1.5 kcal/mol below the separated fragments at B97-3c/SMD and its IRC reverts to separated fragments, confirming the separated reference). Intramolecular capture is downhill for both (acid O-capture electronic barrier ≈ 0.5 kcal/mol above the C-C-formed geometry; amide N-capture ≈ 3.8 kcal/mol, endpoints 16.4 and 47.9 kcal/mol below their C-C-formed starting points). The large computed contrast between the two substrates is therefore **thermodynamic within the local cyclization step** (24.4 kcal/mol), not a large difference in local barriers; it is largely compensated in the deprotonation steps, leaving the two **net reaction free energies essentially equal (≈ −11.4 kcal/mol each)**. Both reactions are thermodynamically downhill (driven by C–C bond formation and water release), which is distinct from — and here complementary to — the barrierless local kinetic accessibility.

## Action sequence, software, methods, and key parameters

1. **Structure generation** (`code/gen_structures.py`, runtime `core`, job `job_f27880e5e8ec4832856c0a646101893d`): RDKit ETKDGv3 embedding of all 13 supplied/derived species from SMILES, explicit hydrogens, MMFF pre-relaxation; trans products built from explicit stereoisomer candidates and selected by geometric ring-face signs; the 1-adamantyl cation was built by embedding neutral adamantane and deleting one bridgehead H from graph and coordinates (RDKit cannot embed the tricoordinate cation directly).
2. **xTB optimization** (`xtb --gfn 2 --opt tight`, 13 native jobs): all minima converged; GFN2-xTB electronic energies recorded (`outputs/xtb_opt/*.xyz`).
3. **Local cyclization scans** (pysisyphus `scan_reaction_coordinates`, backend `pysisyphus`, GFN2-xTB, charge +1):
   - acid Ad⁺–C4 bond 3.5→1.55 Å (`job_22cca8b4913246cc9e28f7f865fbffe5`), 13/13 points, monotonic descent;
   - amide Ad⁺–C4 bond 3.5→1.55 Å (`job_524dc9d879424862a49d31a3b8ee36f9`), 13/13 points, monotonic descent;
   - acid O8–C3 ring closure 3.4→1.5 Å from the C-C-formed endpoint (`job_9467fed93925400e9c8fa23c59002319`), endpoint = oxonium lactone;
   - amide N–C3 ring closure 3.9→1.55 Å (`job_4ebf5c3cf62e4f28b1bce42a5c4881fe`), endpoint = ammonium pyrrolidine.
4. **TS/IRC checks**: RSPRFO TS optimization on the acid encounter geometry (`job_c4c067e7454a414a99c9c7afede8512b`) → 1 imaginary mode at −44.8 cm⁻¹; IRC (EulerPC, both directions, `job_9ee7a2771e1841e7945c8f3484459a19`) returns to separated fragments on both sides, establishing the separated Ad⁺ + substrate state as the local reference. The acid O-capture TS candidate retained **two** imaginary modes (`job_8733552a663a4055aeb774b0346a52f6`), so the O-capture barrier is quoted from the scan, not from a validated saddle.
5. **ORCA refinement**: B97-3c single points with `SMD(2,2,2-trifluoroethanol)`, TightSCF, on all GFN2-xTB geometries (15 species + encounter complex; ORCA 6.1.1, all SCF-converged with normal termination).
6. **Thermochemistry**: standalone `xtb --gfn 2 --hess` on each optimized geometry (xTB 6.7.1 silently skips `--hess` when combined with `--opt`; see `outputs/logs/*_hess.log`); all minima show 0 imaginary frequencies. Corrections assembled in a managed program (`job_139bede140ac4c93bf54942c7bbe8583`).
7. **Route assembly** (`code/final_analysis.py`, `job_9fefb2ca758a4814b3d340749aeff8d5`): balanced stage inventories and net reactions.

Energy convention: `G_i(293.15 K) = E_ORCA,B97-3c/SMD(geometry) + [G_xtb,hess(293.15) − E_xtb,opt]`, i.e. `G_i = E_refined,solution + Gcorr_geometry` with the *same* geometry and molecular state in both terms, exactly as specified in `computational_route.md`. The enthalpy correction was not mixed in. Thermal corrections use xTB's internal 293.15 K, 1 atm convention; a 1 atm→1 M concentration correction was not applied (it would shift multi-fragment stages similarly and is stated as a simplification).

## Stoichiometric expressions and arithmetic

Component-inventory stages (per `computational_route.md`), acid route, with explicit cancellation of regenerated TfOH/HFIP:

```
Initial:   AdOH + s_acid + TfOH + HFIP
Ether:     Ad-ether + s_acid + H2O + TfOH            ΔG = +0.92 kcal/mol
Ionized:   Ad+ + s_acid + OTf- + H2O + HFIP          ΔG = -2.16 kcal/mol
Cyclized:  [acid_oxonium]+ + OTf- + H2O + HFIP       ΔG = +5.76 kcal/mol
Final:     p_acid + TfOH + H2O + HFIP                ΔG = -15.93 kcal/mol
Sum of stages = -11.42 kcal/mol
Net:  AdOH + s_acid → p_acid + H2O                  ΔG_rxn = -11.42 kcal/mol (-47.8 kJ/mol)
```

Arithmetic (Eh, from `outputs/thermo_table.csv`):
`G(p_acid) + G(H2O) − G(AdOH) − G(s_acid) = (−773.976360537) + (−76.406332852) − (−465.530909165) − (−384.833579974) = −0.018204 Eh × 627.509 = −11.42 kcal/mol`.

Amide route, same bookkeeping: stages +0.92, −2.16, −18.60, +8.44 → sum −11.41 kcal/mol; net `AdOH + s_amide → p_amide + H2O` = −11.41 kcal/mol (−47.7 kJ/mol). Stepwise sums match the reduced net expressions exactly for both routes (verified in `ev_bookkeeping`), which is the explicit cancellation check of the regenerated TfOH and HFIP.

The cation-generation reaction free energy (ether ionization, −2.16 kcal/mol) is reported as a reaction quantity and is **not** an activation barrier; the charged local cyclization stages (+5.76 / −18.60) are heights above the **separated Ad⁺ + substrate** reference, not above the neutral alcohol-based starting inventory — both distinctions per the route document.

## Important intermediate results

- All 15 optimized minima have **0 imaginary frequencies** (GFN2 Hessians, `outputs/logs/*_hess.log`).
- Relaxed C–C scans: `outputs/scans/acid_cc_scan.dat`, `outputs/scans/amide_cc_scan.dat` (monotonic descent; endpoint C–C = 1.550 Å in both).
- Ring-closure scans: `outputs/scans/acid_ring_scan.dat` (barrier ≈ 0.5 kcal/mol above start; endpoint O8–C3 = 1.500 Å, lactone ring closed, O–H proton retained on the ring oxygen), `outputs/scans/amide_ring_scan.dat` (barrier ≈ 3.8 kcal/mol; endpoint N–C3 = 1.550 Å, pyrrolidine ring closed, N–H retained).
- Endpoint identity checks from the actual geometries: lactone ring C3–C4–C5–C6–O8 all bonded; pyrrolidine ring N–C3–C4–C5–C6 all bonded; proton located on ring O / N at 0.98 / 1.02 Å.
- Trans verification from optimized product geometries (signed ring-face displacements): p_acid face signs [−1, +1], p_amide [−1, +1] → **trans** in both (one enantiomeric representative each; mirror images equally valid per task).
- Loose acid encounter complex: B97-3c/SMD association energy −1.46 kcal/mol; its Hessian has one imaginary mode (−44.8 cm⁻¹) and the IRC reverts to separated fragments — the separated reference is the correct local precursor definition.

## Paths to evidence

- `outputs/thermo_table.json` / `outputs/thermo_table.csv` — per-species G₂₉₃ assembly (job `job_139bede140ac4c93bf54942c7bbe8583`).
- `outputs/route_energies.json` / `outputs/route_energies.csv` — stage and net energies (job `job_9fefb2ca758a4814b3d340749aeff8d5`).
- `outputs/xtb_opt/*.xyz` — optimized geometries (15 species + 2 cyclization intermediates).
- `outputs/scans/` — relaxed scan data and trajectories; `outputs/ts_acid_cc.xyz`, `outputs/irc_acid_cc/` — encounter saddle and IRC.
- `code/orca_inputs/*.inp` — ORCA input decks; `outputs/logs/` — ORCA and xTB native logs.
- `outputs/structures/` — initial embedded structures; `outputs/precursor_index_maps.json` — atom-index mapping between fragments.

## Scope, method sensitivity, and supported inference

- The comparison temperature 293.15 K is a model convention; experimental room temperature was not assigned an exact value.
- The SMD library has no HFIP entry; 2,2,2-trifluoroethanol is the closest surrogate. Absolute solvation energies of charged fragments carry the largest model uncertainty; relative contrasts between the two substrates are computed at the same level.
- Barriers for the capture steps are quoted on relaxed-scan electronic energies at GFN2-xTB (no Gibbs-consistent single-mode TS was obtained; the acid O-capture TS candidate had two imaginary modes). The barrierless C–C assignment rests on computed profiles with the defined separated reference plus the IRC/encounter evidence, not on an assumed concertedness.
- Excluded by scope: cis pathways, the complete 1,1/1,2 network, exact yields, and a robust ranking from marginal product energies (the two net values differ by only 0.01 kcal/mol and should be treated as equal within model error).
