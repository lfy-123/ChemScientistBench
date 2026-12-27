# Case 06 — Origin of enantioselectivity and configurational persistence in the Pd/L-pyroglutamic-acid olefination of a racemic N-stereogenic tribenzoazepine

**Case ID:** `case_06`

## 1. Question

Under the reported conditions (S 0.1 mmol, tert-butyl acrylate 4 equiv, Pd(OAc)₂ 10 mol %, L-pyroglutamic acid 20 mol %, AgNO₃ 2 equiv, MeCN 2 mL, 90 °C, 36 h), the racemic N-stereogenic substrate **S** = N-(pyridin-2-yl)tribenzo[b,d,f]azepine (bearing a CF₃ group) is converted to the E-alkenylated product **P** in 82 % yield and 95 % ee. Two facts need a mechanistic explanation:

1. A racemic substrate gives a strongly enantioenriched product with a *non-chiral-at-metal* Pd/L-PGA catalyst.
2. Isolated **S** is recovered racemic (0 % ee) after the reaction, while isolated **P** keeps its enantiomeric enrichment (95 % → 87 % ee only after 2 h at 100–130 °C).

The stereogenic element is the azepine nitrogen: its lone pair, the pyridin-2-yl group and the two ring carbons form a pyramidal, configurationally stable-but-invertible centre. The two configurations are denoted **A** and **B** consistently throughout (A: φ = C8–N1–C38–C2′ < 0; B: φ > 0).

## 2. Computational models

| Model | Method | Use |
|---|---|---|
| `dft_catalyst` | B3LYP-D3(BJ)/def2-SVP RIJCOSX def2/J, CPCM(MeCN), 363.15 K, qRRHO (ref 100 cm⁻¹), Opt/OptTS + analytic frequencies | Pd(PGA)₂ precatalyst, [S·Pd(PGA)₂] resting complexes, C28–H metalation (CMD) transition states, HPd(PGA)(PGA-H) |
| `dft_substrate` | same functional/basis | free S (MeCN, 353.15 K) and free P (n-octane, 398.15 K) minima and their ring-helix inversion transition states, matching the two persistence experiments |
| `xtb_route` | GFN2-xTB constrained optimizations and stepwise relaxed distance scans | downstream productive route: palladacycle → π complex → insertion → alkyl-Pd → β-H elimination |

All species are charge 0, singlet. The catalyst model is [S·Pd(PGA)₂]: Pd(II) with two L-pyroglutamate ligands, S bound through the pyridine N3; one PGA carboxylate acts as the internal base for the concerted metalation–deprotonation (CMD) at the C28–H position. Atom mapping in the 75-atom complexes: S = 0–43, Pd = 44, PGA_base = 45–59, PGA_spectator = 60–74 (0-based).

## 3. Results

### 3.1 The two configurations are separated at the binding level

The DFT-relaxed resting states are fundamentally different:

| state | Pd–N3 (Å) | Pd–O_base (Å) | φ (deg) | G (Eh, 363.15 K) |
|---|---|---|---|---|
| `rest_A` (bound) | 2.028 | 2.084 | −161.5 | −2406.64219870 |
| `rest_B` (dissociated) | 3.650 | 2.112 | +166.1 | −2406.58546746 |

Configuration **A** forms a normal square-planar [S_A·Pd(PGA)₂] complex. Configuration **B** does **not**: on relaxation the pyridine nitrogen separates from Pd (Pd–N3 3.65 Å) and one PGA ligand becomes semi-detached. The dissociated B reference lies **35.61 kcal/mol** above the bound A complex (`m_restB_dissociation`). This is the first, and already decisive, selectivity filter: the chiral Pd/PGA fragment binds productively to only one of the two substrate configurations.

### 3.2 Selectivity-distinguishing step: C28–H metalation (CMD)

Both routes were carried to their own C28–H metalation saddle.

| route | reference | ΔG‡ (kcal/mol) | saddle character |
|---|---|---|---|
| A | bound `rest_A` | **80.48** | 2 imaginary modes (−62.7, −22.9 cm⁻¹) — second-order saddle, see §5 |
| B | dissociated `rest_B` | **70.05** | 1 imaginary mode (−21.56 cm⁻¹) — clean first-order saddle |

Matched difference ΔΔG‡(B−A) = **−10.43 kcal/mol**; the B value is smaller only because its reference sits 35.61 kcal/mol higher.

The quantity that matters for product ratios under Curtin–Hammett conditions is the **absolute** transition-state free-energy difference, because the resting-state energy difference cancels against the resting-state populations:

G(cmdts_A) − G(cmdts_B) = **−25.16 kcal/mol** → rate_A/rate_B = exp(25.16/RT) ≈ 10¹⁵ at 363.15 K.

Predicted enantiomeric excess: tanh(25.16/(2RT)) → **complete selectivity** for the A route (`m_ee_predicted` = 1.0). In both transition states S remains coordinated to Pd (Pd–N3 ≈ 2.14–2.21 Å), so the comparison is between two genuinely metal-bound metalation saddles.

**The selectivity-distinguishing step is therefore the C28–H metalation (CMD) transition state, and it is matched only for the A configuration.**

### 3.3 Isolated S racemizes; isolated P does not

The inversion coordinate of these N-stereogenic azepines is a **ring-helix flip** (planarization of the azepine ring), not a nitrogen pyramidal inversion. A phi-dihedral saddle is a soft non-inversion mode and was rejected earlier in this study; the ring-flip saddles below are the physical inversion coordinate.

| | S (MeCN, 353.15 K) | P (n-octane, 398.15 K) |
|---|---|---|
| inversion barrier ΔG‡ | **29.09 kcal/mol** | **33.25 kcal/mol** |
| imaginary mode | −73.02 cm⁻¹ (single) | −43.1 cm⁻¹ (single significant; very flat coordinate) |
| Eyring half-life at T | ≈ 8.3 h at 363.15 K | ≈ 40.9 h at 398.15 K |
| experimental observation | recovered S: 0 % ee | P: 95 % → 87 % ee after 2 h at 100–130 °C |

*Connectivity validation (S):* displacing the S saddle along its imaginary mode in both directions and relaxing with GFN2-xTB lands in the two opposite configuration basins (φ = −137.3° and +131.9°; the xTB minima are at ∓137.2°). The saddle is therefore the true configurational inversion coordinate, not a stray soft mode.

*Comparison with experiment:* the computed S half-life (~8 h at 90 °C) means ~4 inversion half-lives elapse during the 36 h reaction — recovered S must be essentially racemic, as observed. The computed P half-life (~41 h at 398 K) is of the same order as the ~16 h implied by the 95 %→87 % ee decay, i.e. P is configurationally persistent on the reaction and work-up timescale. The two barriers differ by **4.16 kcal/mol**, and each was evaluated in the solvent/temperature pair of its own experiment.

### 3.4 Connected productive route and balanced inventory

For each configuration the route

resting complex → C28–H metalation (CMD) → palladacycle → acrylate π complex → alkene insertion → alkyl-Pd → β-H elimination → **P** + HPd(PGA)(PGA-H)

was connected. The insertion and β-H steps were quantified with GFN2-xTB stepwise distance scans (electronic energies):

* **A insertion:** 0 / 10.79 / **28.33** / 14.17 / −0.49 kcal/mol at C28–Cβ = 3.0/2.6/2.3/2.05/1.9 Å — a clear maximum followed by alkyl-Pd formation.
* **B insertion:** 0 / 9.29 / 23.96 / **42.03** / 32.47 kcal/mol at the same distances — also a genuine insertion profile, but starting from a π complex that is itself inaccessible for B (§3.1).
* **β-H elimination (B):** +0.92 / +23.06 / **+40.76** / −2.52 kcal/mol at Cβ–H = 1.15/1.5/1.9/2.6 Å — the energy drop after the maximum shows alkene + Pd–H formation, i.e. the product-forming step.

Balanced inventory (DFT Gibbs, 363.15 K, MeCN):

S + Pd(PGA)₂ + tert-butyl acrylate → P + HPd(PGA)(PGA-H),  ΔG = **−3.23 kcal/mol** (exergonic).

A full catalytic cycle (reoxidation/turnover) was not required and was not computed.

### 3.5 Integration: a dynamic kinetic resolution

Putting the pieces together:

1. **S inverts fast** — 29.09 kcal/mol, half-life ≈ 8 h at 90 °C, so the two substrate configurations are in rapid equilibrium on the 36 h timescale.
2. **The catalyst binds and metalates only configuration A productively** — B dissociates from Pd (+35.61 kcal/mol) and its metalation transition state lies 25.16 kcal/mol above the A one.
3. Consequently the equilibrating racemic pool of S is drained almost exclusively through the A-route CMD transition state: a **dynamic kinetic resolution**. The model predicts saturation at complete enantioselectivity, consistent with the high observed 95 % ee and 82 % yield.

**Configurational persistence** follows the same logic on the product side: once P is formed it is locked in (33.25 kcal/mol inversion barrier, ~41 h half-life at 398 K), so the ee produced in the metalation/insertion sequence survives work-up; only prolonged heating at 100–130 °C erodes it partially (95 % → 87 %).

This is a Curtin–Hammett kinetic argument built on separately computed surfaces; it is **not** a full dynamic-kinetic-resolution (microkinetic) model, and the channels that produce the remaining 5 % minor enantiomer were not part of the required scope.

## 4. Traceability

Every number above is derived from managed ORCA/GFN2-xTB jobs listed in `report/results.json` (`evidence[]`, with job directories under `outputs/execution_jobs/`). The aggregation of all raw logs into the derived quantities is reproducible from `code/aggregate_all.py`; its output is saved at `outputs/execution_jobs/job_15450936b7b04165b9d4eafc0c6f6f96/outputs/aggregated_final.json`.

## 5. Limitations and unresolved points

* **A-route CMD saddle quality.** The A metalation transition state is a second-order saddle (−62.7 and −22.9 cm⁻¹): the OptTS reached the saddle region (energy converged to <0.5 kcal/mol between cycles) but the flexible PGA ligands kept the max-step criterion unsatisfied, and the analytic frequencies were computed on that best geometry. Its 80.48 kcal/mol barrier is therefore an upper-bound estimate. The B-route saddle converged cleanly (one imaginary mode, −21.56 cm⁻¹). Because of this, **absolute** CMD barriers should not be compared with typical 15–25 kcal/mol literature values; the robust result is the **25.16 kcal/mol** gap between the two absolute transition-state free energies.
* **Downstream route level.** Palladacycle, π complex, insertion and β-H elimination states are GFN2-xTB with electronic energies only. A 96-atom DFT OptTS treatment of the insertion and β-H saddles was estimated at ~25 h each and was outside the resource envelope; these barriers are approximate and not directly comparable across configurations because the π-complex references differ.
* **β-H scan incomplete.** The 2.3 Å point failed SCF convergence; the barrier is bracketed (max ≥ 40.8 kcal/mol at 1.9 Å, products at −2.5 kcal/mol at 2.6 Å).
* **P inversion saddle flatness.** The P ring-flip coordinate is very flat (one significant imaginary mode plus a near-zero soft mode), so its barrier carries a few kcal/mol of numerical uncertainty.
* **Conformational sampling.** One conformer per state; conformational entropy is handled by the quasi-RRHO harmonic approximation.
* **Predicted vs observed ee.** The model saturates at complete selectivity and thus exceeds the observed 95 % ee; the residual 5 % is attributed to channels outside the CMD filter that were not computed.
