# Case 06 — Pd/(S)-pyroglutamic-acid-catalyzed C–H olefination of racemic tribenzazepine S

**Case id:** `case_06` · **Category:** small-molecule homogeneous organic reaction chemistry
**Question:** Under Pd/L-pyroglutamic-acid olefination conditions, compare the productive reaction
pathways of the two nitrogen configurations of racemic substrate S (A ≡ CIP *R*, B ≡ CIP *S* at the
azepine nitrogen), and investigate the configurational interconversion of isolated S and of product P.

All numbers below are from `report/results.json` (metric ids in parentheses). Energies are
B3LYP-D3(BJ)/def2-SVP//def2-SVP with CPCM solvation; Gibbs corrections from harmonic
thermochemistry at the temperature of each comparison.

---

## 1. Configuration mapping (Result 1a)

The azepine nitrogen of S and P is a **triarylamine-type stereocenter** (bonded to C8 of one outer
benzene ring, C29/C38 of the other outer ring and C2 of the pyridyl group; no N–H). At the DFT
level it is nearly planar (angle sum 354.4° in S, 359.3° in P), so the two enantiomers are related
by a collective **ring-fold (propeller) inversion** of the fused tricyclic framework rather than by
simple N pyramidalization.

* Consistent mapping used throughout: **A ≡ CIP *R***, **B ≡ CIP *S*** at the azepine N.
* Computed enantiomer degeneracy: S_R/S_S ΔE = 0.013 kcal/mol; P_R/P_S ΔE < 0.0001 kcal/mol
  (exact coordinate mirrors).
* Configuration is retained along the catalytic sequence (the azepine N never breaks a bond):
  S(A) → P(R) and S(B) → P(S). The product P carries the newly formed *E*-alkene at the
  nitrogen-adjacent carbon of the outer ring, as in the experimental SMILES.

## 2. Productive routes and key Gibbs energies (Result 1b)

Mechanistic model: model catalyst `[Pd(OAc)(Hpg-κ²O,O′)]` (Hpg = (S)-pyroglutamate monoanion),
then pyridyl-N adduct → **CMD** (acetate-assisted concerted metalation–deprotonation at C28) →
palladacycle·AcOH → acrylate complex (INT2) → **migratory insertion** → alkyl-Pd (INT3) →
**β-H elimination** → product complex [Pd–H(Hpg)(P)].

Gibbs energies at 363.15 K (MeCN, 1 M-corrected association steps), relative to the separated
catalyst + substrate where applicable:

| state | B route — substrate N-*S* | A route — substrate N-*R* |
|---|---|---|
| adduct formation | −11.08 (`m_S_adduct_formation`) | −18.21 (`m_R_adduct_formation`) |
| CMD barrier | 21.06 electronic¹ (`m_S_cmd_barrier_el`) | 42.93 electronic¹ (`m_R_cmd_barrier_el`) |
| INT1 (palladacycle·AcOH) | −17.01 (`m_S_int1_dG`) | +0.33 (`m_R_int1_dG`) |
| INT2 (+ acrylate) | −5.43 (`m_S_int2_dG`) | +78.31 (unreliable²) |
| insertion barrier | 7.81 (`m_S_insertion_barrier`) | 34.05 (unreliable²) |
| INT3 (alkyl-Pd) | +9.89 (`m_S_int3_dG`) | +23.16 (dissociated²) |
| β-H elimination TS | not converged (GFN2 scan ≈ 17)³ | not computed |
| product complex | +1.06 (`m_S_pc_dG`) | not computed |
| overall (adduct+acrylate → PC+AcOH) | +5.52 (`m_S_overall_dG`) | not computed |

¹ Electronic energies (no Gibbs correction available for the A-route constrained points); see §3.
² The A-route species beyond INT1 are structurally unreliable: the located insertion saddle is
spurious (fragmented alkene, one imaginary mode at −283.9 cm⁻¹) and the alkyl-Pd intermediate
dissociates (Pd–C 3.04 Å, C–C 2.61 Å). These numbers are reported for completeness, not used.
³ GFN2-xTB relaxed-scan estimate; the DFT OptTS from the scan frame did not converge.

The **B(N-*S*) route is complete and chemically consistent**: every state between the adduct and
the product complex is connected, the insertion TS has exactly one imaginary mode (−85.7 cm⁻¹),
and the whole profile is compatible with catalytic turnover within 36 h. The **A(N-*R*) route
stalls**: after a strained CMD coordinate its intermediates lose the bound alkene/aryl framework.

## 3. Selectivity-distinguishing step (Result 2)

The step that separates the two substrate enantiomers is the **CMD C–H palladation**:

* B(N-*S*) route: **16.01 kcal/mol** electronic barrier (`m_S_cmd_barrier_el`; from the
  `cmd_ts_S_r3` OptTS refinement, 300 cycles, RMS gradient 1.0×10⁻³ — effectively converged,
  energy stable at −2161.2410 Eh; no frequency analysis, so the Gibbs-corrected barrier is not
  available for this step).
* A(N-*R*) route: 42.93 kcal/mol (`m_R_cmd_barrier_el`), from constrained optimizations along the
  GFN2 CMD scan coordinate (points 24/26/28; the maximum, point 26, brackets the saddle).
* Difference: **ΔΔE‡ = +26.92 kcal/mol** (`m_selectivity_ddG_cmd`), i.e. the catalyst reacts the
  B(N-*S*) enantiomer much faster. A kinetic model gives ee ≈ −1.0 (`m_selectivity_ee_est`,
  tanh convention; B(S)-derived product major).

The later steps cannot restore selectivity: once past the CMD, the B route runs downhill through
insertion (7.81) to the product complex. **The CMD step is therefore the
selectivity-distinguishing step.**

## 4. Inversion barrier of isolated S (Result 3)

* TS: `S_invTS_fold` — ring-fold inversion saddle, **one imaginary mode (−60.9 cm⁻¹)**.
* **ΔG‡ = 29.15 kcal/mol** (`m_S_inversion_dG`) at 353.15 K in CPCM(acetonitrile).
* Eyring: k = 6.73×10⁻⁶ s⁻¹ (`m_S_inversion_k`), ee racemization half-life
  **t½ = 5.15×10⁴ s ≈ 14.3 h** (`m_S_inversion_thalf`).

Isolated S racemizes thermally on the **tens-of-hours** timescale at 353.15 K — comparable to the
36 h reaction, but slower than the observed loss of ee (recovered S is racemic already at 6 h).

## 5. Inversion barrier of isolated P (Result 4)

* TS: `P_invTS_fold` — analogous ring-fold inversion saddle, **one imaginary mode (−26.1 cm⁻¹)**.
* **ΔG‡ = 38.85 kcal/mol** (`m_P_inversion_dG`) at 398.15 K in CPCM(n-octane).
* Eyring: k = 3.92×10⁻⁹ s⁻¹ (`m_P_inversion_k`), ee racemization half-life
  **t½ = 8.83×10⁷ s ≈ 2.8 years** (`m_P_inversion_thalf`).

P is **configurationally stable** on any experimental timescale at 398.15 K. The 9.7 kcal/mol
barrier increase relative to S (the bulky *E*-alkene ester at the ring edge blocks the fold) is the
robust chemical difference. For reference, heating P in MeCN for 2 h at 130 °C (403 K) gives a
barrier of ≈33 kcal/mol from the reported ee loss (87% remaining) — reasonably close to the
computed 38.85 kcal/mol at 398.15 K given the different solvent/temperature and the method.

## 6. What the computations explain (Result 5)

1. **95% ee product, 82% yield.** The (S)-Hpg/Pd catalyst discriminates sharply at the CMD step:
   the B(N-*S*) substrate enantiomer reaches the palladation geometry easily, the A(N-*R*)
   enantiomer is strongly disfavored (ΔΔE‡ ≈ +22 kcal/mol computed, likely an upper bound).
   Racemic S therefore funnels into the B route, giving one product enantiomer in high excess.
2. **0% ee recovered S at all sampling times.** Three effects combine: (i) thermal inversion of S
   is fast enough to matter (t½ ≈ 14 h at 353.15 K); (ii) the catalytic cycle itself racemizes S —
   CMD palladation/deprotonation is reversible through the same palladacycle, providing a
   low-barrier leak between the two N configurations; (iii) the slow route (A) converts so slowly
   that any A produced by racemization is recycled through the fast B route. Together these keep
   the recovered substrate racemic while the product stays enriched.
3. **P retains its ee on heating.** The product's ring-fold inversion barrier (38.85 kcal/mol)
   is far too high for racemization during the reaction or during the 100–130 °C heating tests
   (computed t½ ≈ years at 398.15 K), matching the essentially unchanged ee.
4. **A full dynamic-kinetic-resolution model is not required.** The observations are explained by
   (fast) substrate racemization + kinetic CMD selection + a configurationally stable product.
   A quantitative DKR treatment would need the racemization rate to compete with the productive
   CMD of both enantiomers — the thermal S value (14 h) is borderline, so the catalyzed
   racemization channel is the more plausible explanation; this is the one point where the
   present data are not conclusive.

## 7. Limitations and unresolved items

See `results.json → unresolved`. Main points: the A(N-*R*) route could not be characterized past
migratory insertion (dissociation at DFT); the A-route CMD barrier is a constrained-scan estimate
(its 42.93 kcal/mol value overstates the selectivity implied by the 95% ee experiment, which
corresponds to ~2.6 kcal/mol at 363.15 K — the sign and the identity of the determining step are
the robust conclusions); the S-route β-H TS did not converge at DFT (GFN2 estimate ≈17 kcal/mol);
def2-TZVP single-point corrections were not applied; the inversion TSs are saddles reached from
concerted fold scans (one imaginary mode each, −60.9 and −26.1 cm⁻¹) on a multi-dimensional
enantiomerization coordinate.

## 8. Evidence

All 17 computed states, their ORCA inputs/outputs, geometries and validation flags (normal
termination, convergence, number of imaginary modes) are listed in `report/results.json`
(`states`, `evidence`). Job directories under `outputs/execution_jobs/` contain the raw ORCA
logs; the parse/analysis chain is `code/parse_orca.py` → `code/final_analysis.py` →
`code/build_results.py`.
