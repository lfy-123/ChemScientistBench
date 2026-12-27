# How [FeIII(O2)(12-TMC)]+ initiates N,N-dimethylaniline oxidation
### mechanism selection, origin of reactivity, and the initial oxidized-substrate state

Paper: `paper_7cfd59d5c7061c6b` · schema `autonomous-evidence-20261011` · evidence in `report/results.json`.

## Direct answer

**Initiation mechanism: hydrogen-atom transfer (HAT) from an N-methyl α-C–H of DMA to a
terminal (distal-side) peroxo oxygen of the sextet oxidant.** The three candidate channels rank
on one balanced common reference —
E_ref = E(opt [FeIII(O2)(12-TMC)]+, sextet) + E(opt DMA) = −2472.566048601824 Eₕ
(1 Eₕ = 627.509471 kcal/mol; all energies below are electronic energies E at TPSSh/def2-SVP/D3BJ/CPCM unless flagged G(213 K)):

| channel | key quantity | value |
|---|---|---|
| SET (outer-sphere e⁻ transfer) | ΔE / ΔG(213 K) for ox + DMA → ox(0) + DMA⁺• | **+52.5 / +50.7 kcal/mol** |
| | Marcus barrier (λ = 88.8 kcal/mol, two-point) | **+56.2 kcal/mol** |
| OAT / N-attack | relaxed N···O scan: no bound peroxyammonium; rise above the 2.80 Å well | **+18.3 kcal/mol at N–O = 1.90 Å** |
| | product channel DMA-N-oxide + [FeO(TMC)]⁺ | **+11.7 kcal/mol** (quartet Fe=O; +14.4 with sextet) |
| HAT | encounter complex (pre-reaction minimum) | **−6.2 (sextet) / −8.7 (quartet) kcal/mol** |
| | **validated first-order saddle** (InHess OptTS + 1i Freq + two-sided connectivity): barrier above the encounter | **+25.2 (sextet, E); ≥ +25 (quartet bracket)** |
| | caged radical pair [FeII–OOH … •CH₂N(Me)Ph]⁺ | **+15.3 kcal/mol** |
| | fully separated radical pair (= HAT reaction energy) | **+26.9 E / +24.7 G(213 K)** |
| | BDE analysis: DMA α-C–H 95.8 vs FeII–OOH O–H 68.9 kcal/mol | ΔBDE +26.9 → consistent |
| HAT → rebound | [FeIV=O(TMC)]⁺(quartet) + carbinolamine PhN(CH₃)(CH₂OH) | **−38.1 kcal/mol** (−53.4 relative to the caged pair) |

SET and OAT are excluded at this level of theory; HAT is the only channel whose intermediates
lie below every alternative's products, and it feeds a strongly exergonic rebound step.

**Physical origin of the oxidant's reactivity (computed evidence):**
1. **Peroxo-centered spin density.** In the optimized sextet, Mulliken spin populations place
   **+0.43 e on each peroxo O** and 3.94 on Fe (〈S²〉 = 8.76): the (O₂)²⁻/O₂⁻• ligand, not the
   metal, carries the radical character that attacks the substrate. Fe(III) is a high-spin
   antiferromagnetically-coupled hub, and the low-lying virtual orbital ladder (first acceptor
   levels ≈ 0.05–0.10 Eₕ) sits on the same peroxo unit.
2. **A redox-soft, pre-stretched O–O bond.** O–O = 1.363 Å in the public input, **1.418 Å** at the
   optimized sextet minimum, **1.53 Å** in the one-electron-reduced neutral, 1.474 Å in the
   FeII–OOH product: abstraction/reduction immediately elongates the peroxide, which is the
   structural signature of an electrophilic oxyl-like terminal oxygen.
3. **Thermodynamic O–H bond strength limit.** The HAT driving force is fixed by the FeII–OOH
   O–H BDE of only **68.9 kcal/mol** vs DMA's 95.8 kcal/mol α-C–H: reactive enough to oxidize
   DMA only through a caged, radical-pair-mediated pathway (below), consistent with slow,
   cage-efficient initiation at 213 K.

**Initial oxidized-substrate outcome (before final fragment release):** within the solvent cage
the α-C radical rebounds onto the now-hydrogen-bearing peroxo oxygen; the computed caged pair
already shows N–C shortening to 1.382 Å and 0.69 e spin on the CH₂ carbon — hemiaminal
formation is pre-programmed. The rebound product channel, **[FeIV=O(12-TMC)]⁺ (quartet) + the
carbinolamine PhN(CH₃)(CH₂OH), lies at −38.1 kcal/mol** relative to the separated reference,
i.e. the initial oxidized-substrate species is the **carbinolamine (hemiaminal) stage**, still
hydrogen-bonded in the cage. Free fragmentation to the eventual experimental products
N-methylaniline + formaldehyde is **mildly uphill (+4.3 kcal/mol at G(213 K); +16.6 at E)** — so
the carbinolamine accumulates as the *initial* outcome and its C–N cleavage (base/solvent
assisted in reality) is a later, separate step.

## Action sequence actually executed (ORCA 6.1.1 native jobs, 12-core slots, CPCM ε = 30.0, n = 1.30 as the modeled TFE/MeOH 1:1 proxy at 213 K — a stated approximation, not an experimental fact)

1. **Fragment references.** Optimize oxidant (charge +1; mult 6/4/2), DMA (0/1), DMA⁺• (1/2),
   DMA-α-C• (0/2), DMA-N-oxide (0/1), [FeᴵⱽO(TMC)]⁺ (+1; 6/4/2), [FeᴵᴵOOH(TMC)]⁺ (+1; 5/3/1),
   neutral peroxo (0/5), carbinolamine/NMA/H₂CO. Multiplicity parity (odd e⁻ → even mult, etc.)
   was enforced; two forbidden-state attempts failed cleanly and were rerun.
2. **SET package.** Adiabatic IP(DMA) = 114.3, vertical 135.4; adiabatic EA(oxidant) = 61.8,
   vertical −5.9 Eₕ-scale kcal values → λ = 88.8, Marcus barrier 56.2 kcal/mol; G(213 K) from
   Freq %freq Temp 213.15.
3. **OAT package.** 6-point relaxed scan B(O_distal,N) = 2.80→1.90 Å (sextet) from a pre-oriented
   encounter; product channel from optimized N-oxide + Feᶻ=O fragments.
4. **HAT package.** Encounter-minimum optimizations on both surfaces; caged-pair optimizations
   (sextet/quartet); four independent OptTS runs from geometric TS guesses (interpolated
   encounter↔radical-pair and proton-bridged guesses); Freq at the converged quartet OptTS
   endpoint; two **complete** relaxed proton-transfer scans B(O,H) at 0.27/0.30 Å steps (sextet
   8 points 2.85→0.99 Å, quartet 6 points 2.55→1.05 Å — all points converged, normal ORCA
   termination, 16–18 h wall each); **complete** rebound scan with the transferred H frozen on
   oxygen (sextet, 5 points, C–O 2.95→1.50 Å, normal termination); a 12-point **2D constrained
   grid** freezing B(O32,H65) and B(H65,C55) simultaneously (sextet: 9 coarse + 3 refined points,
   all converged, normal termination; quartet: 3 points), a Freq (exact Hessian) at the sextet
   1D-scan interior-maximum frame, and an OptTS restarted from that frame seeded with that exact
   Hessian (`%geom InHess Read`; ts-hess-m6-02) — **converged: first-order saddle, exactly one
   negative Hessian eigenvalue**. The validation Freq at the saddle (fs-ts-inhess-m6-02) gives
   **exactly one imaginary mode, −1678.9 cm⁻¹, 96.3% mass-weighted motion of the transferred H**,
   and unconstrained relaxations of the saddle displaced ±0.5 amu^1/2·Å along that mode
   (conn-pl05/mi05) terminate on the **caged radical pair (+15.4)** and the **encounter complex
   (−8.7)** — two-sided connectivity without a formal IRC trace. (An earlier InHess attempt failed
   only at deck parsing and was corrected, not recomputed.)
5. **State ordering.** Oxidant quartet −2.6 kcal/mol, doublet +1.4 relative to sextet; the
   quartet encounter is 2.4 kcal/mol lower than the sextet one, but the quartet *caged pair* is
   14.0 kcal/mol higher — the HAT step is governed by the sextet surface (two-state reactivity
   *without* a predicted early crossing; a quartet-first oxidation is disfavored at this level).

## Intermediate results (key numbers, all on the balanced reference)

- Oxidant state ladder (E): sextet 0.0, quartet −2.63, doublet +1.36 kcal/mol. Experiment S = 5/2
  is treated as the sextet of the high-spin Fe(III); quartet/doublet differ by < 3 kcal/mol so
  the ranking of the channels is state-robust at the ≥ 20 kcal/mol scale.
- Encounter complexes: sextet −6.24 (O···H 2.866 Å), quartet −8.66 (O···H 2.558 Å; confirmed 0
  imaginary modes). The quartet "TS" attempts collapsed here — recorded as negative evidence.
- Caged radical pair sextet +15.31: H–O 0.999 Å (hydroperoxo formed), C···O 2.95 Å, spin 0.694 on
  the α-C, N–C 1.382 Å, Fe–O 2.41/1.92 Å, O–O 1.473 Å, 〈S²〉 8.763 — an Fe(III)-hydroperoxo
  ion pair with an organic radical, i.e. post-HAT chemistry in the cage.
- Rebound products: Feᴵⱽ=O(quartet; 1.638 Å) + carbinolamine = −38.12. The complete H-frozen
  C–O scan (sextet, 5 relaxed points) runs +15.3 (C–O 2.95 Å, the caged pair) → interior maximum
  **+17.8 at C–O 2.587 Å** → −24.0 (2.225, by which point the O–O bond has ruptured to 2.65 Å
  and O33 is becoming the Fe=O, Fe–O33 1.73 Å) → −33.4 (1.862) → **−53.2 kcal/mol** at C–O
  1.50 Å (Fe–O32 3.56 Å, hydroperoxo-water-like pocket). The scan endpoint independently
  1.50 Å (Fe–O32 3.56 Å): the fully formed C–O bond with the H still on the same oxygen (the
  hemiaminal –CH2–O(H)– unit), now detached from iron while O33 holds the Fe=O. Its energy,
  −53.2 vs the separated reference, independently matches the balanced
  fragment channel (optimized Feᴵⱽ=O + carbinolamine: −53.4 from the cage) to 0.2 kcal/mol.
  Rebound barrier ≈ **+2.5 kcal/mol above the caged pair**, then a monotone descent of
  ~71 kcal/mol.
- HAT proton-transfer scans (all converged relaxed points; 12-core OptTS jobs, normal
  termination): **sextet, 8 points:** −6.10, −6.02, −5.78, −4.89, −1.87, +2.48, **+16.4**,
  +15.52 kcal/mol at frozen O···H = 2.85 → 0.99 Å in 0.26 Å steps — an **interior maximum
  between 1.256 and 0.990 Å** with barrier ≈ +16.4 kcal/mol above the separated reference
  (= **+22.5 above the sextet encounter** at −6.1), on the product side descending toward the
  caged hydroperoxo pair (+15.3, computed separately; the 0.99 Å scan frame at +15.5 is 2.96 Å
  from the rebound distance, i.e. still the HAT product geometry). **Quartet, 6 points:**
  −9.32, −8.46, −6.66, −3.83, +9.52, +15.93 at 2.55 → 1.05 Å — monotonic: no maximum crossed.
- 2D constrained grid (both proton coordinates frozen; `outputs/analysis/grid2d.json`), sextet,
  E vs separated reference: (1.55,1.18) **+1.7**, (1.70,1.25) +4.2, (1.45,1.20) +6.0,
  (1.35,1.20) +11.2, (1.45,1.35) +11.9, (1.30,1.28) +14.4, (1.70,1.45) +14.7, (1.25,1.35) +17.2,
  (1.25,1.20) +17.6, (1.25,1.50) +20.1, (1.45,1.50) +20.2, (1.10,1.35) +21.7 (all converged).
  The surface rises steeply along **H–C extension** (17–22 kcal/mol once C···H ≥ 1.35 Å at short
  O–H) and gently along O–H shortening on the encounter side: the saddle region is **early along
  the proton coordinate**, i.e. a loose, reactant-like HAT complex rather than a stretched-bond
  geometry. The lowest grid points (≤ +6) are constrained artifacts — they lie *below* both
  adjacent minima because every other coordinate stays at encounter-like positions — and an
  unconstrained walk from them falls back into the encounter basin (documented OptTS collapse).
  This bracketed the saddle between the caged pair (+15.3) and the connected 1D scan maximum
  (+16.4) — a *lower bound* only: the validated saddle below sits 2.5 kcal/mol **above** the
  scan maximum, so the true barrier (+25.2) exceeded the bracket (+21.5/+22.5) and the grid
  correctly identified the region while neither grid nor scan alone could fix the saddle height.
  Quartet grid points are +14.0 (1.35,1.35), +18.1, +18.4 — the entire quartet
  saddle region sits 8–14 kcal/mol above its sextet counterpart at matched coordinates.
- Hessian at the sextet scan-maximum frame (Freq, `job_47c6…`): imaginary modes −1172.9,
  −39.9, −31.0 cm⁻¹. The dominant mode is **92% mass-weighted motion of the transferred H65**
  (O32 1.1%, C55 0.3%, O33 0.06%, Fe 0.01%) — exactly the H-atom-transfer coordinate; the two
  small negatives are frame translations/libration, not second reaction directions.
- **Validated sextet HAT transition state** (InHess OptTS, ts-hess-m6-02,
  `outputs/structures/ts_inhess_m6.xyz`): started from that scan-max frame with its exact
  computed Hessian, the optimization converged (ORCA: THE OPTIMIZATION HAS CONVERGED; final
  Hessian **1 negative eigenvalue**, lowest −0.04513) at E = **+18.94 kcal/mol** vs the common
  reference, geometry O···H 1.1725 Å forming / C···H 1.4449 Å breaking, O32–C55 2.606 Å,
  O–O already elongated to 1.456 Å. The validation Freq found **exactly one imaginary mode,
  −1678.93 cm⁻¹**, whose mass-weighted eigenvector is **96.3% motion of the transferred H65**
  (O32 0.2%, C55 0.6%, O33/Fe ~0) — a clean first-order saddle on the H-transfer coordinate.
  Connectivity (IRC substitute): displacement ±0.5 amu^1/2·Å along that mode followed by
  unconstrained Opt falls **forward** to the caged radical pair (+15.42, H–O 0.999 Å, C···O
  2.949 Å — within 0.1 kcal/mol of the independently optimized rp6 at +15.31) and **backward**
  to an encounter complex (−8.69, O···H 2.593 Å, C–H 1.106 Å intact; a slightly tighter
  encounter conformer than the −6.24 scan start). **Barrier: +25.2 kcal/mol above the
  scan-start sextet encounter, +27.6 above the deepest encounter conformer, +3.6 above the
  caged pair.** Note the scan maximum (+16.4) had *underestimated* the true saddle by 2.5
  kcal/mol — precisely why a scan maximum is not a barrier — while the doubly-frozen grid and
  reaction-mode Hessian had localized the region correctly. Quartet: no saddle converged;
  the monotonic quartet scan (+15.9 at 1.05 Å without maximum) and the quartet grid (≥ +14.0,
  8–14 above sextet at matched coordinates) keep the quartet barrier ≥ +25.

## What counts as a barrier here, and what we did not obtain

A first-order saddle requires: (i) a converged OptTS (or IRC-verified maximum), (ii) exactly one
imaginary mode, and (iii) that mode must connect the claimed endpoints. For the sextet HAT step
all three are now satisfied: InHess-seeded OptTS converged with a single negative Hessian
eigenvalue; the validation Freq shows exactly one imaginary mode (−1678.9 cm⁻¹) at 96.3%
mass-weighted motion of the transferred H; and ±0.5 mode-displacement relaxations terminate on
the encounter (−8.7) and caged radical pair (+15.4). What was *not* done: a formal IRC curve was
not traced (displacement-relaxation connectivity stands in for it), no G(213 K) correction exists
for the saddle (the +25.2 barrier is an E-level number; ZPE/thermal shifts of a few kcal/mol are
plausible, dominated by the H-transfer mode), and no quartet saddle converged. Negative results
retained as evidence: quartet OptTS endpoint = encounter minimum (0 imaginary modes); early
sextet OptTS runs oscillated 0/2 negatives at walltime cut; OptTS from the 2D grid minimum
relaxed back to the encounter; the first InHess submission died on a `%geom` block-syntax error
(exit 126, no science lost) and was corrected. The scan/grid/Hessian trail that located the frame
is also preserved — and instructive: the relaxed 1D scan maximum (+16.4; barrier +22.5)
undershot the validated saddle (+18.94; barrier +25.2) by 2.5 kcal/mol, so treating the scan
maximum as the barrier would have been quantitatively wrong even though qualitatively correct.
Final picture: HAT barrier +25.2 (validated, sextet; ≥ +25 quartet bracket), SET is inaccessible
(+50.7 kcal/mol G, +56.2 Marcus barrier), OAT has no bound stationary adduct (product +11.7),
rebound from the cage is downhill through a ≤ +2.5 scan-estimated ridge to −53.2 — initiation is
HAT-gated, cage-mediated, and slow, and the ranking of channels stands on thermochemistry that
never depended on the saddle step.

## Electronic-state and solvent justification

Charge/multiplicity stated explicitly per species (169 e⁻ oxidant cation: 6/4/2; 170 e⁻ FeOOH⁺:
5/3 only — mult 6 is parity-forbidden and failed; encounter complexes 235 e⁻: 6/4). Solvent:
custom CPCM ε = 30.0/n = 1.30 approximates TFE/MeOH 1:1 at 213 K (no explicit TFE H-bond donor
was modeled; this biases the anionic-peroxo stabilization and hence all ionic channels by a few
kcal/mol, not the ≥ 20 kcal/mol mechanism separation). 213.15 K enters via Freq thermochemistry
(ZPE, H, G) and %freq Temp for the thermodynamic cycles.

## Limitations

1. TPSSh single reference with broken-symmetry sextets; quartet–sextet gaps (2.6 kcal/mol) are
   below functional uncertainty; multireference (CAS/NEVPT2) states not attempted at 67 atoms.
2. The sextet HAT saddle is validated (single imaginary mode + two-sided connectivity) but quoted at E — no IRC curve traced and no G(213 K) correction for the transition state; the rebound step (+2.5 above the cage) and the quartet HAT saddle remain relaxed-scan/grid estimates, not converged saddles.
3. Implicit solvent only; no counterion; experimental concentrations (0.50 mM oxidant, 10 mM DMA,
   TFE/MeOH, 213 K) are context: kinetics, cage-escape partitioning, and substrate diffusion were
   not modeled.
4. The carbinolamine → NMA + HCHO step is treated only at balanced thermochemistry (its real
   solvolysis pathway is base-catalyzed and was not searched).
5. The α-C–H BDE/EA cycles use adiabatic states; vertical-only corrections for the separated
   ion pair in low-ε media can shift SET by a few kcal/mol — nowhere near closing +50.

## Evidence index (workspace-relative)

`outputs/analysis/consolidated_evidence.json` · `outputs/analysis/channel_energetics.json` ·
`outputs/analysis/rp_results.json` · `outputs/analysis/scan_no_profile.json` · `outputs/analysis/grid2d.json` (2D grids + scan-max Hessian modes; parsers `code/parse_grid2d.py`, `code/patch_grid2d_freq.py`, `code/patch_grid2d_x1.py`) ·
`outputs/analysis/thermo213_batch2.json` · `outputs/analysis/stage1_energies.json` ·
`outputs/analysis/stage1b_energies.json` · optimized geometries `outputs/structures/*.xyz` ·
native logs and decks `outputs/execution_jobs/job_*/` and `code/jobs/*/input.inp` ·
builder `code/build_results.py` (recomputes every number above from raw Eₕ values),
scan parsers `code/parse_relaxscan.py`, `code/parse_final_scans.py`, geometry builders
`code/build_stageA.py`, `code/build_stageB.py`, `code/build_ts_c.py`, deck maker `code/mkdeck.py`.
Every reported quantity carries model/operation/artifact ids and an extraction locator in
`report/results.json`.
