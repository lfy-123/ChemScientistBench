# SiN + isoprene → C5H7NSi (specified ring) + H — formation feasibility and mechanism

**Paper:** paper_9455a82229de2427 · **Schema:** open_research.batch3.v2 · **Date:** 2026-12-11

## Direct answer

**Yes.** The specified silicon–nitrogen ring target (neutral singlet C5H7NSi, a six-membered
N–Si–C=C–C(CH3)=C–N ring with divalent silylene silicon) can be formed from SiN and isoprene
through the observed SiNC5H7 + H atomic-H-loss channel at the supplied 25 kJ/mol collision energy.

- Computed 0 K channel energy (electronic + ZPE, common separated-reactant reference):
  **−206.83 kJ/mol** (supplied crossed-beam observation: −162 ± 27 kJ/mol; the experimental value is
  derived from collision energy minus maximum product translational energy and is not a thermal value).
- A connected, IRC-supported mechanism exists in which **every saddle lies below the separated-reactant
  asymptote**, so the exothermic addition chemistry (chemical activation) plus the collision energy covers
  all barriers.

## Method and software

| Item | Choice |
|---|---|
| Electronic structure | ORCA 6.1.1, `WB97X-D3BJ def2-TZVP`, RIJCOSX, DefGrid3, NoSym (the `WB97X-D` keyword was removed in ORCA 6; the first submission batch failed on it and was resubmitted) |
| Minima | Opt+Freq, TightSCF (0 imaginary modes required) |
| Transition states | OptTS+Freq with numerical initial Hessian (`Calc_Hess true`); exactly 1 imaginary mode required |
| Path evidence | ORCA IRC in both directions, Hessian read from the TS frequency calculation |
| Scans | Relaxed scans (ORCA `Scan` block): Si–C1 entrance, C1–H exit, d(N–H14) hydrogen transfer; GFN2-xTB 6.7.1 relaxed N–C5 scan used only to seed the ring-closure TS |
| Target verification | Singlet Opt+Freq after re-optimization along a shallow methyl-torsion mode; vertical triplet single point |
| Execution | All calculations via the managed toolbox (`submit_native_job`, `submit_analysis_program`); ~64 engine starts, ~632 core-hours |

## Key result: the 0 K channel energy (stoichiometry and arithmetic)

Reaction (15 atoms, 59 electrons incl. the departing H):

```
SiN (X²Σ+, gas) + isoprene C5H8 (singlet, gas) → C5H7NSi (specified ring, singlet) + H (²S, gas)
```

E0 = E_electronic + ZPE at wB97X-D3BJ/def2-TZVP, referenced to separated SiN + isoprene
(E0(ref) = −539.528337004527 Eh):

```
E0(target)        = −539.102086519 Eh
E0(H atom)        =   −0.505029146 Eh
E0(target) + E0(H)= −539.607115665 Eh

ΔE0 = [E0(target) + E0(H)] − [E0(SiN) + E0(isoprene)]
    = (−539.607115665) − (−539.528337005)
    = −0.078778660 Eh × 2625.4997 kJ/mol/Eh
    = −206.83 kJ/mol
```

## Mechanism (one connected route; all energies ΔE0 in kJ/mol vs separated reactants)

| Step | Stationary point | ΔE0 | Barrier from previous well | Evidence |
|---|---|---|---|---|
| Entrance | Si end of SiN adds to isoprene C1 → **i1a** | −19.66 | none (relaxed Si–C1 scan stays 44–63 kJ/mol below the asymptote) | scan `entrance_scan_profile.json` |
| Ring closure | **TS_ring2** (1 imag, −123.75 cm⁻¹) | −5.07 | 14.59 from i1a | OptTS + IRC (i1a ↔ i4) |
| Cyclic adduct | **i4** (Si=N, Si–C1 & N–C5 bonds, radical on Si) | −228.57 | — | Opt+Freq, 0 imag |
| H transfer | **TS_htransfer** (1 imag, −1741.73 cm⁻¹; transferring H 1.27 Å from both C5 and N) | −101.36 | 127.21 from i4 | relaxed d(N–H) scan (12 points i4→I5) + OptTS + IRC (i4 ↔ I5) |
| N–H intermediate | **I5** (N–H, Si–N single bond, silylene, allylic radical) | −356.09 | — | Opt+Freq, 0 imag |
| H loss (exit) | loose exit; competing C1→Si H-capture TS **TS_hloss5** (1 imag, −973.69 cm⁻¹) | −264.76 | 91.33 from I5 | OptTS + IRC (I5 ↔ Si–H capture); exit searches slide to the separated asymptote (loose exit) |
| Products | **target + H** | −206.83 | +149.26 endothermic from I5 (covered by I5's internal energy; exit is loose) | Opt+Freq, 0 imag |

**Hydrogen bookkeeping:** one isoprene C1 hydrogen departs as the observed H atom; one isoprene C5
hydrogen migrates to the SiN nitrogen (the target N–H); the methyl (3 H) and the remaining C1/C4/C5
hydrogens are retained. Accounted for at every stationary point along the route.

**Energetic feasibility at 25 kJ/mol:** the collision energy covers the only barrier above the entrance
adduct (ring closure, 14.59 kJ/mol). The later barriers (127.21 kJ/mol from i4; 91.33 kJ/mol from I5) sit
far below the reactant asymptote and are covered by the internal energy of the chemically activated
intermediates (i4 at −228.57, I5 at −356.09 kJ/mol).

**Excluded branch:** direct H loss from i1a before ring closure (i1a → open-chain silanimine i2 + H) has its
TS at **+132.04 kJ/mol** above the reactants — inaccessible at 25 kJ/mol. Notably the i2 + H channel
(−206.83 kJ/mol) is computed to be essentially degenerate with the target channel; branching was not
computed (out of scope).

**Target state:** the first target optimization converged to a planar conformation that is a shallow
methyl-torsion saddle (−110.0 cm⁻¹, 2.3 kJ/mol above the true minimum). Displacement along that mode and
re-optimization in both torsion directions gave degenerate true minima (0 imaginary modes) used here.
The triplet lies 275.4 kJ/mol above the singlet (vertical), confirming singlet silylene character.

## Failed / superseded calculations (preserved honestly)

- 11 ORCA jobs failed input validation on the removed `WB97X-D` keyword → resubmitted as `WB97X-D3BJ`.
- 3 TS jobs failed on an invalid `TS { mode 0 }` %geom line → replaced by `Calc_Hess true`.
- First entrance scan (TightSCF) cancelled as impractically slow; rerun with NormalSCF.
- First ring-closure TS search wandered to high energy → cancelled, reseeded from the xTB scan saddle.
- Exit TS searches (ts_exit, ts_exit2) did not converge to a compact saddle → retained as evidence of a
  loose exit (`op_ts_exit2` failure diagnosis in results.json).
- Target planar optimum identified as a shallow torsion saddle → re-optimized (2 non-converged 50-cycle
  attempts, then 2 converged restarts).
- An H-bridging-guess TS search gave a **second-order saddle** (TS_hshift, +103.55 kJ/mol, two imaginary
  modes) → superseded by the scan-based first-order TS_htransfer reported in the mechanism.

## Output paths

- `report/results.json` — full submission document (models, operations, artifacts with SHA-256, 14 results,
  3 hypotheses, 4 decisions, 6 claims, 4 validations, conclusion, resources)
- `outputs/analysis/final_energy_table.json` — complete E0 ladder (all species, ZPE, imaginary-mode counts)
- `outputs/analysis/{entrance_scan_profile,exit_scan_profile,nh_transfer_scan_profile,xtb_scan_nc5_profile}.json|.csv` — scan profiles
- `outputs/analysis/stationary_points.json` — first-pass minimum table (target entry superseded, see results.json)
- `outputs/structures/*.xyz` — all optimized geometries, TS geometries and guess structures
- `outputs/orca_inputs/*.inp`, `xtb_scan_nc5.cnf` — every input deck
- `outputs/execution_jobs/<job_id>/status.json` — execution record for every job (including failed ones)

## Limitations

- Single DFT method (wB97X-D3BJ/def2-TZVP); no higher-level correction — the channel energy carries an
  unquantified functional error (computed −206.8 vs experimental −162 ± 27 kJ/mol, a 1.7σ difference).
- The experimental channel energy is model-derived (collision energy minus maximum product translational
  energy), not an equilibrium measurement.
- The exit to target + H is characterized as loose (no compact exit saddle; competing Si–H capture well);
  rates, branching fractions and the other C5H7NSi regioisomer are outside the requested scope.
- One formation route is established; this does not by itself establish a unique product identity or
  branching fraction.
