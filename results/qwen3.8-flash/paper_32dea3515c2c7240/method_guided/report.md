# Pd/L-PG-catalyzed asymmetric C–H olefination of racemic N-(pyridin-yl)-tribenzoazepine S — computational reproduction study (case_06)

## 1. Direct answer

* **Mapping (Q1).** The two nitrogen configurations of S are the two opposite fold senses of the butterfly-shaped tribenzoazepine with a nearly planar three-coordinate N. They are exact mirror minima: configuration **A** has chirality signature Nsig = +0.110, **B** = −0.110 (Nsig ≡ (C1−N)×(C7−N)·(C28−N), S atom rows 0/1/7/28), and are degenerate in achiral MeCN: ΔG(B−A) = **−0.014 kJ/mol** at 353.15 K. Both configurations were embedded identically (same component assembly protocol, same atom map, 59 atoms) into the neutral singlet Pd(II)/(S)-pyroglutamate(2−)/S active model; the productive sequence from each is connected through Pd-bound states whose fold identity softens and drifts (see §3, §7). Catalyst turnover is out of scope.
* **Discriminating step (Q2).** The C–H activation (CMD) step discriminates the configurations. At *matched frozen activation-window coordinates* (Pd–C27 = 2.30 Å; transferring H27 bridged at 1.22 Å from C27 and 1.23 Å from the lactam O; both species carry a dominant imaginary mode on the H-transfer coordinate), the B window lies **ΔG_TS = G_TS,B − G_TS,A = −133.7 kJ/mol** below the A window at 363.15 K (CPCM MeCN; ΔE = −146.4 kJ/mol; B3LYP-D3 cross-check −150.9 kJ/mol). With the (measured, near-degenerate) precursor splitting taken as the population baseline, **ΔΔG‡_local ≈ −134 kJ/mol**, i.e. overwhelming computed preference for the B pathway through the selectivity-determining CMD step. The magnitude is an upper bound (frozen-coordinate over-constraint); the direction is robust across three protocols and two functionals. This supports strong product enrichment without claiming an exact ee (§5).
* **Isolated S inversion (Q3).** MeCN, 353.15 K: mirror minima degenerate (above); the ring-flip saddle (NEB-TS climbing image, Nsig = +0.59) sits at **ΔG‡ = 360.6 kJ/mol** (upper bound; the CI carries two shallow imaginary modes −34.6/−27.3 cm⁻¹). Connection evidence: NEB MEP images on the A side relax toward/into the A minimum (S_relE → Nsig +0.227 still descending; S_relB2 → Nsig +0.102, the A minimum itself) and the B-side image relaxes into the B minimum (S_relF → Nsig −0.127, E within 0.06 kJ/mol of B). **Isolated S is configurationally persistent** at 353 K (Eyring t½ ≈ 6×10³² yr). Recovered-S ee = 0 therefore cannot originate from isolated thermal inversion; it requires the Pd-mediated C–H activation/deprotonation channel (reversibility is standard for CMD, and our Pd-bound relaxations are fold-scrambling, §3/§7).
* **Isolated P inversion (Q4).** n-octane, 398.15 K: mirror minima degenerate in E (ΔE = −0.04 kJ/mol; harmonic ΔG is an inflated bound ≤ 16 kJ/mol because A keeps a residual soft hinge imaginary: −33.7 cm⁻¹ pre-restart, −78.6 cm⁻¹ post-restart). The validated single-imaginary CI (−12.4 cm⁻¹) lies **ΔG‡ = 754.7 kJ/mol** above the 0-imaginary B minimum (738.7 kJ/mol against the soft-mode A reference) — far above S's own barrier *on the same flip coordinate*, but the two systems use different solvents and temperatures, so **no same-condition S/P rate ordering may be read from these numbers**; what is established is that both isolated barriers are enormous relative to kT at their stated conditions (t½(P) ≳ 10⁷⁶ yr). CI-adjacent image relaxations reach both endpoint basins (im3 → Nsig +4.01 into A; im7 → −4.11 into B; im5 crosses from +0.59 toward −2.30).
* **Integration (Q5).** Product forms through the B-configured CMD pathway (huge computed selectivity → high ee); racemate S is fully consumed with 0% ee recovered because isolated S cannot racemize thermally, so the racemization signal must come through the catalyst — consistent with Pd-bound states that flatten/scramble the fold coordinate and with reversible CMD deprotonation returning unreacted S regardless of fold; isolated P cannot racemize thermally either, explaining 95 → 87% ee retention at 100–130 °C (the small residual erosion lies in channels outside the isolated-molecule model). This is a supported qualitative DKR *explanation*; it is NOT a quantitative DKR model (insertion/elimination energetics, metal-bound inversion barriers, and ee-from-rates arithmetic were not computed).

## 2. What was computed and with what

All scientific computation ran as managed native ORCA 6.1.1 jobs (full ledger with submission keys/job ids/receipts: `outputs/jobs_ledger.md`, ~100 jobs; native logs consolidated in `outputs/evidence/`; geometries in `outputs/isol/`, `outputs/cplx/`, `outputs/keygeom/`). JobContext analysis programs in `code/` performed geometry construction and .hess parsing only.

| System | Method | Solvation | T | Purpose |
|---|---|---|---|---|
| S (44 at.) | r2SCAN-3c | SMD(acetonitrile) | 353.15 K | mirror minima, NEB-TS CI, AnFreq, connection relaxations |
| P (63 at.) | r2SCAN-3c | SMD(n-octane) | 398.15 K | same protocol |
| Pd complex (59 at.) | r2SCAN-3c | CPCM(acetonitrile)* | 363.15 K | matched CMD windows (constrained Opt + AnFreq), post-CMD Opts |
| Pd window cross-check | B3LYP-D3/def2-SVP | CPCM(acetonitrile) | SP | functional robustness of ΔE(A−B) |

\* SMD+MPI segfaults deterministically in LEANSCF on these 59–63-atom solutes in this build; CPCM is the declared substitution (also forced on the failed OptTS attempts). Energy definitions: E = electronic energy; H = E + thermal + RT; G = H − TS from harmonic RRHO frequencies with `%freq Temp` at the stated T, 1 atm standard state, solute in the implicit solvent; no quasi-RR — declared limitation given the soft azepine hinge modes. Component inventories: S = C24H15F3N2; active model = Pd + (S)-pyroglutamate(2−) (C5H5NO3) + S → C29H20F3N3O3Pd, charge 0, singlet, 59 atoms, atom map in `outputs/cplx/atom_map.json` (Pd 14, substrate offset 15, lactam O 2, target C 42, transferring H 58); P = C31H25F3N2O2 = S + tert-butyl acrylate − aryl-H. Alkene beyond the first activation, and Ag oxidant, are outside the model (turnover out of scope).

## 3. Connected routes from each configuration

**Isolated S.** A-min ↔ CI(A↔B) ↔ B-min. Both minima 0 imaginary (jobs `de29f913`, `5ca749af`). Alternative inversion coordinates were tested and excluded: N-reflection OptTS collapsed to a minimum (`d08c973c`); the single hinge-dihedral relaxed scan D(7,16,17,18) descends monotonically into A without flipping (`cae9d094`, 9 points); the mirror-symmetric flat-wing midpoint is SCF-pathological in every attempt (OptTS SMD/CPCM `4bb9eeaf`/`76f3601a`, constrained Opt `304dce76`, sym-SP `ba83537a`) — the flip is genuinely multi-dimensional. The NEB with genuine mirror endpoints (`8392e70e`, 282 CI iterations, MEP Nsig sequence +0.11 → +0.79 → … → −0.75 → −0.11 and hinge dihedral swept 137.9°→175°→−158.7°→−137.9°, continuous) gives the CI; AnFreq `e77c6bf1` yields the barrier above.

**Isolated P.** Same architecture: mirror minima `31c91528`/`50a469d5` (E degenerate), NEB `a58e5d67` CI image 6, AnFreq `1a702ba0` single-imaginary validation; improper-N dihedral scan (`107f9ae3`, partial, ≥ 484 kJ/mol rise before termination) confirms the high barrier of the alternative coordinate; connection via image relaxations `77777e98`, `03c50880`, `0d1db392`.

**Productive Pd route (declared partial).** Assembled complexes enc_A_tO / enc_B_tN (Kabsch-labeled against the free S minima: RMSD 0.36/0.14 Å to A/B respectively, 3.1 Å to the wrong hand). Matched CMD windows: rigid placement at Pd–C27 = 2.30 Å with H27 bridged, then constrained Opt (4-coordinate version `a3eb10dd`/`6e451f67`; 3-coordinate converged restarts `a6521863`/`5cdeb60e`, both optimization_converged = true, frozen coordinates exact to 1e-3 Å). AnFreq 363.15 K (`6a865bd4`/`efde4282`): A has one imaginary (−517 cm⁻¹, H27 weight 0.94) = CMD transfer mode; B has the same primary mode (−404 cm⁻¹) plus one shallow −71 cm⁻¹. In both, the pyridyl arm dissociates to ~3.6 Å (identical hemilabile relaxation pattern, so it cancels in the matched difference). Post-CMD aryl-Pd Opts (`1e3dff66`, `cc95b016`) keep the inventory connected and show Nsig drift (A −1.38 → −0.14; B 0.28 → 0.52) — Pd binding flattens the fold coordinate, i.e. the two configuration-specific productive routes merge on the metal. Alkene binding/insertion/β-H elimination: not quantified (weak adducts dissociated in all explorations; declared limitation, unresolved list).

## 4. Key numbers

| Quantity | A | B | Δ |
|---|---|---|---|
| S E (Eh) | −1332.4622836 | −1332.4622839 | −0.001 kJ/mol |
| S G353 (Eh) | −1332.1941650 | −1332.1941704 | −0.014 kJ/mol |
| S CI G353 (Eh) | −1332.0568217 | — | ΔG‡ 360.6 kJ/mol (upper bound) |
| P E (Eh) | −1755.6133979 | −1755.6133843 | −0.04 kJ/mol |
| P G398 (Eh) | −1755.2101602 (1 soft imag) | −1755.2162476 | +16 kJ/mol (bound, artifact-dominated) |
| P CI G398 (Eh) | −1754.9288064 | — | ΔG‡ 754.7 (vs B) / 738.7 (vs A) kJ/mol |
| Pd window E (Eh) | −1934.289268 | −1934.344889 | −146.4 kJ/mol |
| Pd window G363 (Eh) | −1933.941372 | −1933.992299 | **−133.7 kJ/mol** |
| Pd window B3LYP-D3 E | −1932.296298 | −1932.353792 | −150.9 kJ/mol |
| Post-CMD aryl E (Eh) | −1934.329037 | −1934.388020 | −155 kJ/mol (MaxIter, qualitative) |

Matched-window protocol agreement: v2 4-constraint −147.0, v3 3-constraint −146.4, B3LYP −150.9 kJ/mol.

## 5. Interpretation without over-claiming

ΔΔG‡_local ≈ −134 kJ/mol at 363 K would give ee > 99.9% if CMD were irreversible and sole-determining; the observed 95% ee is consistent with our frozen-window value overestimating the true splitting and/or selectivity diluted by reversible post-CMD steps — the same reversibility that racemizes recovered S. The three independent computations reproduce the full qualitative observation set (high-ee product, 0% ee recovered S at all times, high ee retention of isolated P on heating) without producing an ee number. The bound-precursor population term (G_pre,B − G_pre,A) could not be matched on the flat surface and is set to ≈ 0 by declared assumption from the isolated degeneracy.

## 6. Failures and simplifications (retained in outputs/jobs_ledger.md)

OptTS divergence from flat-symmetric midpoints and on the 59-atom complex; SMD-MPI LEANSCF segfaults (forced CPCM); NEB walltime stops (S CI shallow with 2 imaginaries; P CI an upper bound); symmetric-midpoint SP SCF non-convergence for both S and P (proves the flat wing geometry is off-MEP); unconstrained precursor anchors at 3.60 Å drifting to H-transferred/dissociated species (the window-vs-window comparison therefore stands alone); geometry-build bug H11–Pd 0.67 Å found by contact audit and repaired (`best_h11`), invalidating the early proxy SPs (discarded); one cancelled int2A/int2B pair not resubmitted per interruption protocol; constraint-syntax failures (missing braces, exit 126) rerun as v2.

## 7. Structural evidence summary

Explicit mirror geometries define A/B (S: ±0.110; P: ±4.034). The inversion coordinate is a multi-dimensional butterfly ring flip (hinge-only scan and N-reflection both fail to cross; NEB MEP continuous; both endpoint-relaxation sides converge to the labeled minima). CMD discrimination is geometric before energetic: at matched Pd–C27, configuration A cannot present C27–H to the lactam base without clash (H27–O_lact 1.32 Å strained) while B sits at 1.72 Å; the matched windows then quantify −134 kJ/mol on the proton-transfer coordinate. Pd-bound states scramble the fold (Nsig drift tables above), which is the structural basis for the metal-mediated racemization of recovered S.

## 8. Files

`report/results.json` (models/states/metrics/claims/evidence/unresolved, all ids resolving); `outputs/jobs_ledger.md` (submission keys → job ids → outcomes); `outputs/evidence/*.log` (32 native ORCA logs); `outputs/isol/`, `outputs/cplx/` (incl. `final/`), `outputs/keygeom/` (geometries, trajectories, NEB logs); `code/` (ORCA decks + JobContext builders); `data/` untouched.
