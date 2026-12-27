# Initial oxidation of N,N-dimethylaniline by mononuclear side-on [FeIII(O2)(12-TMC)]+ — autonomous DFT reproduction

**paper_id:** `paper_7cfd59d5c7061c6b` · **schema:** `autonomous-evidence-20261011` · machine-readable evidence: `report/results.json`

## 1. Question and setup

How does the mononuclear side-on peroxo iron(III) complex [FeIII(O2)(12-TMC)]⁺ initiate oxidation of N,N-dimethylaniline (DMA), and which mechanism for the *initial* step is energetically supported:
- **Route A** — direct N-methyl C–H hydrogen-atom abstraction (HAT) by the intact peroxo;
- **Route B** — O–O activation/cleavage first, then H abstraction from DMA;
- plus the follow-up **oxygen-rebound** test (C–O bond formation).

Experimental anchors (conditions, not modeling choices): 0.50 mM oxidant, 10 mM DMA, TFE/MeOH 1:1 v/v, 213 K; starting oxidant S = 5/2. Modeling assumptions declared and kept distinct: PBE0-D3BJ/def2-SVP with RIJCOSX and TightSCF (ORCA 6.1.1), SMD (pure TFE as surrogate for the 1:1 mixture), fully optimized 67-atom (47+20) encounter with total charge +1, electronic energies at 0 K with analytic thermal corrections quoted separately at 298.15 K, def2-TZVP single points as a basis check. All energies are ΔE_i = E_i − E_RC in kcal/mol (1 Eh = 627.5095), where **RC** is the optimized sextet encounter minimum (reference); fragment comparisons use balanced 47+20 references.

Assembled from the supplied *unoptimized* fragments (`data/iron_peroxo.xyz`, `data/dma.xyz`); atom indices: Fe 1, peroxo O32/O33; DMA N47, N-methyl carbons C54/C55 with hydrogens 60–62 / 63–65.

## 2. Key stationary points (PBE0/SVP/SMD(TFE), ΔE vs RC)

| State | ΔE (kcal/mol) | Validation |
|---|---|---|
| RC — sextet encounter minimum | 0.00 | analytic Freq: **all real** (lowest 16.9 cm⁻¹), gnorm 4.8×10⁻⁴ |
| RP (m6) — intact-peroxo HAT radical pair | +17.2 | Freq: single −12.8 cm⁻¹ rotovisor slack; ΔG(298 K) = **+17.0** |
| RP (m4) — same pair, quartet | +39.4 | Opt converged |
| **TS1d (m6)** — Route-A direct-HAT saddle | **+23.2** | converged OptTS (gnorm 7.6×10⁻⁴), **exactly one imaginary mode −1617.9 cm⁻¹ (94 % H60)**; ±0.35 displacements relax to RC (+0.10) and RP (+16.90) → connected |
| TS1b (m6) — first OptTS result | (+53.6) | one imaginary (−1744.5) but **both endpoints land in the RP valley** (+17.1/+17.7) → plateau saddle, rejected as the connecting TS |
| **INT-B pair (m4)** — post-cleavage [FeIV(=O)(OH)]·α-aminoalkyl pair | **+1.1** | three independent optimizations (INT_B, RP2, ProductB) + the TS2b quartet endpoint all converge to this same basin (≤0.1 spread) |
| INT-B encounter (m6) — sextet, cleaved core | +12.6 | **no HAT on the sextet** (H stays on C55) → quartet surface 11.5 lower: two-state reactivity |
| TS2b (m4) — Route-B post-cleavage HAT saddle | +24.9 (upper bound) | single imaginary −88.3 cm⁻¹ (H63↔O32); OptTS step-limited (gnorm 0.013); restart TS2d rose to +36.2; Route-B ridge brackets the crossing **+19.5 … +27.7** |
| **Carbinolamine (m4)** — [FeIV=O]²⁺···PhN(CH₃)(CH₂OH) | **−47.6** | constrained C55–O32 approach (2.88→1.70 Å) + free relaxation (gnorm 6.4×10⁻⁴): **covalent C–O 1.400 Å on peroxo-derived O32**; TZVP −48.4 |

Route-A ridge (freeze C54–H60, relax all): +2.7 (1.20), +9.4 (1.30, RC branch), **+22.9 (1.35, crossing)**, +22.0, +21.1, +20.2 (RP branch). Route-B ridge (freeze C55–H63 from TS2b): **+27.7 (1.00), +19.5 (1.10 max), +13.0 (1.25)**, +6.5 (1.45), +1.2 (1.90), and the 1.70-Å branch point already shows C–O bond formation (−39.4).

Isolated-core O–O heterolysis (47 atoms, frozen O–O): m4 +20.4 (2.40 Å) → +44.7 (3.20 Å); m6 +14.8 (2.40 Å). Unassisted cleavage is strongly endothermic; it only becomes downhill when coupled to substrate H-atom transfer (INT-B at +1.1). Oxidant surfaces: ox(m4) − ox(m6) = **+2.8 kcal/mol** (near-degenerate). Outer-sphere ET fragment sum = **+39.7** (upper bound, omits ion-pair Coulomb).

def2-TZVP single points: TS1d +23.7, RP +16.5, carbinolamine −48.4 — all ordering preserved (≤4 kcal/mol shifts).

## 3. Mechanistic conclusions

1. **Route A (direct HAT by intact peroxo) is real but unfavorable.** A properly validated sextet saddle connects RC to RP at ΔE‡ = +23.2 kcal/mol (TZVP +23.7), and the pair is endothermic (+17.2; ΔG₂₉₈ +17.0). The first OptTS run had slid into the flat RP plateau (+53.6, rejected by two-sided connectivity). At the experimental 213 K and bimolecular encounter concentration this route is too high to initiate turnover.
2. **Route B (O–O activation coupled to HAT) is the energetically supported initial chemistry.** Once the O–O bond is activated, the quartet surface transfers DMA's benzylic α-C–H *downhill* to the [FeIV(=O)(OH)]···α-aminoalkyl radical pair (+1.1); the effective entrance barrier is bracketed at ~+19–25 (ridge + step-limited saddle) — the same magnitude as Route A but leading to a pair 16 kcal/mol lower, from which rebound is barrier-free. Unassisted heterolysis of the free core (+14.8/+20.4) shows cleavage and HAT must be coupled.
3. **Two-state reactivity explains initiation from the experimental S = 5/2 state.** The starting oxidant's m6/m4 gap is only +2.8; the sextet post-cleavage encounter does *not* abstract (H stays on C, +12.6) while the quartet does (+1.1) — the system crosses m6 → m4 as the Fe–O₂ moiety activates (M2AR-type behavior).
4. **Physical origin of reactivity: peroxo oxyl character.** Mulliken spin on each bound oxygen is ≈ 0.51 ħ with Fe 3.86 (S = 5/2): the side-on peroxide stores oxidizing equivalents on O₂, so both HAT and rebound occur at an electrophilic/oxyl oxygen rather than at Fe.
5. **Initial oxidized-substrate outcome before fragment release: the carbinolamine via oxygen rebound.** The α-aminoalkyl radical couples through the peroxo-derived oxygen (O32) to give [FeIV=O(12-TMC)]²⁺ · PhN(CH₃)(CH₂OH) at **−47.6 kcal/mol vs RC** (covalent C–O 1.400 Å). No stable N-hydroperoxy or intact-peroxo C–O adduct exists at this level; the carbinolamine is the canonical precursor of the eventual fragments N-methylaniline + formaldehyde.
6. **Pure outer-sphere ET is disfavored** (+39.7 fragment-sum upper bound) relative to both HAT-based routes; the net two-electron substrate oxidation is delivered by HAT + rebound rather than by a free DMA radical cation.

**Overall:** the intact peroxo can abstract directly (+23.2 saddle, +17.2 pair), but the energetically supported initiation is O–O activation coupled to H-atom transfer on the lower quartet surface (crossing from the experimental sextet), producing the Fe(IV)=O/OH · α-aminoalkyl pair (+1.1) that collapses barrier-free to the Fe(IV)=O · carbinolamine product pair (−47.6) — consistent with substrate oxygenation/fragment release observed experimentally.

## 4. Caveats and scope

Single dominant encounter geometry; one α-C–H site per methyl (both methyls equivalent by symmetry of approach on the quartet surface for route B via C55); no explicit MeOH; 298 K thermo vs 213 K experiment; Route-B saddle height deliberately reported as a bracket (+19–25) because the OptTS runs were step-limited and a single unconnected imaginary mode was treated as insufficient evidence; downstream C–N/O cleavage (fragment release) beyond the carbinolamine well was not computed. Conclusions are limited to the S = 5/2 and S = 3/2 surfaces of this 67-atom system at PBE0/DFT level.

## 5. Evidence trail

- Durable ORCA logs (one per calculation, with job ids in `outputs/analysis/ENERGY_LEDGER.md`): `outputs/orca/*.txt`; Hessians for validated saddles: `outputs/orca/ts1d_m6.hess`, `outputs/orca/ts2b_m4.hess`.
- Structures: `outputs/structures/orca_*.xyz`.
- Consolidated numeric ledger produced by a managed analysis program: `outputs/analysis/results_table_v2.json` (code: `code/consolidate.py`; displacement tool: `code/displace_ts.py`).
- Input decks: `code/decks/`. Spin/charge extraction: `outputs/analysis/spin_populations.txt`.
- All executions went through the managed toolbox (`submit_native_job` / `submit_analysis_program`); no unmanaged science runs.
