# SiN + isoprene -> C5H7NSi (ring target) + H: formation mechanism investigation

## Direct answer

**The specified C5H7NSi silicon–nitrogen ring target is a genuine minimum on the computed surface and the SiN + isoprene → target + H channel is atom-balanced and strongly exoergic at 0 K (E0 = −334.6 kJ/mol), but a complete formation mechanism through the observed atomic-H-loss channel could NOT be fully established.** The entrance (barrierless Si-end-first addition across the isoprene C=C, −155.7 kJ/mol), the bond reorganization to a fused Si–N–C–C adduct (−378.1 kJ/mol, continuous on an 81-point relaxed 2D scan), and a 1,2-H shift from the vinyl carbon to nitrogen (N–H adduct, −487.8 kJ/mol) are computed and connected. The **exit step is unresolved**: the relaxed N–H stretch scan reroutes the departing H to Si (Si–H 1.45 Å) instead of releasing it, and no route from any adduct to the separated target + H asymptote was found. In addition, the computed channel E0 (−334.6 kJ/mol) disagrees with the measured channel energy (−162 ± 27 kJ/mol) far beyond the experimental uncertainty, so the supplied target graph cannot be confirmed as the unique experimental product assignment.

All energies: ORCA 6.1.1 **B97-3c** (def2-mTZVP orbital basis with D3BJ dispersion and gCP corrections), gas phase, **0 K E0 = electronic energy + zero-point vibrational energy**.

## The action sequence

| Stage | Software / backend | Method / parameters | Output |
|---|---|---|---|
| Structure building | Managed analysis program (`code/build_structures.py`, runtime `core`) | Planar hexagon + radial H placement, 8 initial guesses | `outputs/structures/xyz_*.xyz` |
| Stationary points (8 species) | ORCA 6.1.1 native (`submit_native_job`) | B97-3c Opt Freq, PAL 4–8, maxcore 1000–1800 MB, restarts with `%geom maxiter 150–200`, `%scf Guess PAtom` where the default MINAO guess crashed | `outputs/execution_jobs/<job_id>/` |
| Entrance-path evidence | ORCA 6.1.1 `%geom Scan` | 2D relaxed scan: N–C4 1.40–3.80 Å × Si–C1 2.60–3.40 Å, 81 points, all converged (job_9b23758ec6bc46bc88892dc2bcacdead, 18.7 h) | `outputs/analysis/int2a_scan_grid.csv` |
| Exit-path evidence | ORCA 6.1.1 `%geom Scan` | 1D relaxed N–H scan from int3a2, r = 1.02–2.30 Å, 13 points (job_4708601d5c7041ed99f62e58fd7a5770, 3.2 h) | `outputs/analysis/int3a2_NH_scan.csv` |
| E0 ledger + atom mapping | Managed analysis program (`code/analyze_energies.py`) | Regex extraction of FINAL SINGLE POINT ENERGY / ZPE / imaginary modes from the collected logs with cross-checks; 1 Eh = 2625.499638 kJ/mol | `outputs/analysis/e0_ledger.json`, `e0_table.csv`, `atom_map.json` |
| Connectivity audit | Managed analysis program (`code/audit_bonds.py`) | Distance cutoffs 2.1 Å (heavy–heavy) / 2.2 Å (with H) | `outputs/analysis/bond_audit.csv` |

Charge/spin states were strict throughout: SiN neutral doublet, isoprene neutral singlet, H neutral doublet, target neutral singlet, all adducts neutral doublets (59-electron channel inventory, 15 atoms).

## The channel and the stoichiometric arithmetic

SiN (X²Π-like doublet) + C₅H₈ (isoprene, ¹A) → C₅H₇NSi (specified ring target, singlet) + H (²S), 15 atoms, 59 electrons on both sides.

Reference E0 (separated optimized reactants):

```
E0_ref = E0(SiN) + E0(isoprene)
       = (−344.024501782820 + 0.00262332) + (−195.142605301287 + 0.10579571)
       = −344.021878462820 + (−195.036809591287) = −539.058688054107 Eh
```

Channel E0:

```
ΔE0 = [E0(target) + E0(H) − E0_ref] × 2625.499638 kJ/mol/Eh
    = [(−538.797198183245 + 0.11034586) + (−0.499278405714) − (−539.058688054107)] × 2625.499638
    = (−538.686852323245 − 0.499278405714 + 539.058688054107) × 2625.499638
    = (−0.127442674852 Eh) × 2625.499638 = −334.60 kJ/mol
```

Measured channel reaction energy (from `data/observations.json`, collision energy 25 ± 1 kJ/mol): **−162 ± 27 kJ/mol**. The computed −334.6 kJ/mol is ~173 kJ/mol more exoergic — **outside** the experimental uncertainty. The measured value is a beam-derived quantity (collision energy minus maximum product translational energy), not an E0, so the comparison is indicative; but even so it prevents assigning the observed product uniquely to this target graph. Other C₅H₇NSi isomers were out of scope and not computed.

## Mechanism established by the calculations

**Stage 1 — Entrance (established).** Optimization of the Si-end-first guess converged to **int1a**: the SiN unit remains bonded (Si–N 1.757 Å) while both Si–C (2.007 Å) and N–C (1.328 Å) bonds to the isoprene alkene carbons are formed in one concerted addition. E0 = **−155.68 kJ/mol**, a true minimum (0 imaginary modes). At the supplied 25 kJ/mol collision energy this entrance is accessible; no entrance TS was localized, but the deep well is consistent with a barrierless addition.

**Stage 2 — Bond reorganization (established within the scanned domain).** The intended direct six-membered-ring closure did **not** materialize: optimization converged instead to **int2a**, a fused Si–N–C–C motif with Si–N shortened to 1.614 Å (multiple-bond character), Si–C1 1.988 Å and N–C4 1.400 Å newly bonded while N–C1 stays open (2.65 Å). E0 = **−378.08 kJ/mol**, true minimum. An 81-point relaxed 2D scan over N–C4 (1.40–3.80 Å) × Si–C1 (2.60–3.40 Å) — all points converged — connects this motif continuously to stretched-bond geometries, with an electronic-energy spread of ≤122.6 kJ/mol across the grid and no discontinuity within the sampled domain. The bond-reorganization region contains no barrier above the surrounding adduct wells in the sampled domain.

**Stage 3 — Hydrogen redistribution (established as endpoints; transfer path not).** A **1,2-H shift from the vinyl carbon C1 to nitrogen** gives the N–H adducts **int3a1** (−454.21 kJ/mol) and **int3a2** (−487.79 kJ/mol; the lower of two arrangements, N–H 1.010 Å, Si–N 1.771 Å, Si–C1 1.943 Å, N–C1 open at 2.72 Å). Both are true minima. The hydrogen bookkeeping closes exactly: the 8 isoprene hydrogens partition into the 7 retained in C₅H₇NSi — including the one now on N, per the target's `hydrogen_count: 1` on N — plus the 1 separated H atom. Heavy-atom correspondence along the route: isoprene C1→target C3 (Si-bonded ring carbon), C2→C4 (methyl-bearing), methyl C3→C7, C4→C5, C5→C6 (N-bonded), Si→Si2, N→N1.

**Stage 4 — Exit (NOT established).** The relaxed N–H stretch scan from int3a2 (13 points, r(N–H) 1.02→2.30 Å) rises monotonically to a **local saddle of ≈252 kJ/mol at r(N–H) = 1.66 Å** and then relaxes into a **Si–H-bound well** (Si–H 1.45 Å) 46.6 kJ/mol above int3a2 — the departing H reroutes to silicon instead of separating. This is an explicitly electronic-energy profile (no ZPE) on the sampled coordinate, distinct from the stationary-point E0 values. **No exit TS, IRC, or alternative dissociation coordinate was computed that reaches the separated target + H asymptote; the exit connection is reported as incomplete, not as a completed route.** This is the principal gap: an energetically compatible endpoint does not by itself establish formation.

**Note on the target's relation to the adducts.** The bond audit (`outputs/analysis/bond_audit.csv`) shows the target is a true closed six-membered ring (N–Si 1.790, Si–C 1.835, N–C4 1.353 Å, N–H 1.009 Å, bare Si), whereas int2a/int3a* have the N–C1 bond open (2.65–2.72 Å). Connecting the fused N–H adducts to the closed ring requires an additional rearrangement that was not computed — the second unresolved structural connection.

## Intermediate tool results (key numbers)

| Species | E_elec (Eh) | ZPE (Eh) | E0 (Eh) | ΔE0 vs reactants (kJ/mol) | imag. modes | job |
|---|---|---|---|---|---|---|
| SiN (doublet) | −344.024501782820 | 0.00262332 | −344.021878462820 | 0 (ref) | 0 | job_93e4d5f70e864bcc95687e9c7cca7ea7 |
| isoprene (singlet) | −195.142605301287 | 0.10579571 | −195.036809591287 | 0 (ref) | 1 (−7.74 cm⁻¹ torsion) | job_32406a4177974730b71e5886aa97cccb |
| H (doublet) | −0.499278405714 | 0 | −0.499278405714 | (added to products) | — | job_e4992e09ffc24006889253e9e7955b85 |
| target (singlet) | −538.797198183245 | 0.11034586 | −538.686852323245 | +976.25 (isolated target alone, **not** a channel) | 0 | job_510f2f57a67244b795cb79c56a488384 |
| int1a (doublet) | −539.228938798376 | 0.11095724 | −539.117981558376 | **−155.68** | 0 | job_e6c7a62d998f48ee8a352f8bbc36bf7a |
| int2a (doublet) | −539.320997419980 | 0.11830706 | −539.202690359980 | **−378.08** | 0 | job_89f9f7e7c0be4e719d4a99376f64d986 |
| int3a1 (doublet) | −539.350977583480 | 0.11928863 | −539.231688953480 | −454.21 | 0 | job_fdf7cefaa50048b5813f7e03e0bdd3c7 |
| int3a2 (doublet) | −539.363877502752 | 0.11940096 | −539.244476542752 | **−487.79** | 0 | job_3785d33f34894a96bfd9a2b6826ac0e2 |

The "+976.25 kJ/mol" entry for the isolated target is the E0 of the target molecule *alone* relative to the two separated reactants — it is not a channel energy and is listed to make the ledger transparent; the channel endpoint includes the separated H atom and is −334.6 kJ/mol.

## Collision-energy compatibility

At 25 ± 1 kJ/mol collision energy the entrance adduct (−155.7 kJ/mol) and every downstream well are accessible with large margins; nothing in the entrance or reorganization stages is inhibited by the available energy. The exit is the bottleneck in the *mechanistic* sense (no established route), and the N–H local saddle on the electronic profile (≈252 kJ/mol above int3a2) would be prohibitive for a purely thermal process, though beam chemistry with 25 kJ/mol collision plus the deep exoericity of the adduct wells is a different regime that this run does not resolve.

## Failed and partial calculations (preserved)

All 25 error-terminated jobs are retained under `outputs/execution_jobs/`:

- **Keyword errors** (rounds v1–v3): descriptive title text after `!` parsed as keywords ("SIN T", "ISOPRENE", "TARGET"), `OptFreq`/`SINGLE POINT` not recognized, `#` first-line comments rejected ("expect a '$', '!', '%', '*' or '['"), single-atom `opt freq` producing no SCF, and `guess huckel` not a valid keyword.
- **Numerical failures**: minimal-basis EHT initial-guess diagonalization crash (`qcrdiag2` error −5 in GUESS) for int2a and int3a1 — repaired with `%scf Guess PAtom`; default 50-cycle optimizer aborts for isoprene, int1a and int3a2 — repaired by restarting from the last geometry with `%geom maxiter 150–200`.

No incomplete connection is presented as a completed route: the exit step and the fused-adduct→target rearrangement are recorded as unresolved.

## Output-file index

- Optimized structures: `outputs/structures/{sin,isoprene,target,int1a,int2a,int3a1,int3a2}_opt.xyz`
- E0 ledger / table / atom map: `outputs/analysis/{e0_ledger.json, e0_table.csv, atom_map.json}`
- Bond audit: `outputs/analysis/bond_audit.csv`
- Scan profiles: `outputs/analysis/{int2a_scan_grid.csv, int3a2_NH_scan.csv}`
- Research record: `outputs/analysis/research_record.md`
- Raw ORCA logs: `outputs/analysis_raw/stdout_*.log` and full job directories `outputs/execution_jobs/<job_id>/`
- ORCA input decks: `code/orca_*.inp`; analysis programs: `code/{build_structures, analyze_energies, audit_bonds}.py`

## Uncertainty and limits

1. Single composite method (B97-3c/def2-mTZVP+D3BJ+gCP), no higher-level benchmark; ~30 kJ/mol estimated uncertainty on the computed reaction energy, which does **not** bridge the ~173 kJ/mol gap to the measured channel energy.
2. All connection claims rest on relaxed scans within explicitly sampled domains (N–C4 1.40–3.80 Å × Si–C1 2.60–3.40 Å; r(N–H) 1.02–2.30 Å); scan profiles are electronic-energy profiles, not E0, and no saddle point was optimized or verified by frequencies/IRC.
3. One formation route studied; branching fractions, other product isomers, all-isomer exclusion and interstellar rates are out of scope per the task definition.
4. The isoprene minimum retains a −7.74 cm⁻¹ methyl-torsion imaginary mode (treated as an effective minimum; its ZPE contribution is included as computed).
5. The supplied target graph was treated as a defined investigation object, not as a measured unique product assignment — and the computed evidence does not establish that assignment.
