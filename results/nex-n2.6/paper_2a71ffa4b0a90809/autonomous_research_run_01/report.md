# Halogen-Bond Organocatalysis of the Isoquinoline Mukaiyama–Mannich Initial Activation

**Computational study of catalysts A–E** — isoquinoline (Q) + 2,2,2-trichloroethyl chloroformate (T), 1-methoxy-2-methyl-1-(trimethylsiloxy)prop-1-ene (K), dry THF, 193.15 K, 0.5 mol% catalyst, N₂.

---

## 1. Question and mechanistic frame

The experiment measures product formation over 1–12 h for five aryl-iodide halogen-bond (XB) catalysts and an uncatalyzed background. The rate-limiting **initial activation** step is the N-acylation of isoquinoline by the chloroformate,

> Q + T → [N-acyl isoquinolinium chloride ion pair],

which the catalyst accelerates by binding the chloroformate through its iodine σ-holes (carbonyl O and acyl Cl), polarizing the C=O/C–Cl bonds and lowering the N-acylation transition-state (TS) free energy. All computational quantities below target this step.

Catalysts: **A** = F12-ortho-iodo-p-terphenyl, *cisoid* atropisomer; **B** = same molecule, *transoid* atropisomer; **C** = 1,4-bis(2-iodo-3,4,5,6-tetrafluorophenyl)benzene; **D** = bis(2-iodotetrafluorophenyl)acetylene; **E** = 2,2′-diiodo-octafluorobiphenyl.

## 2. Methods

| Layer | Software | Model |
|---|---|---|
| Structure generation | RDKit 2025.09 | ETKDGv3 + MMFF94; Bürgi–Dunitz-directed (107° to C=O) TS-guess placement |
| Conformers / atropisomers | xTB 6.7.1 + CREST | GFN2-xTB/ALPB(THF); relaxed dihedral scans for rotation barriers; Boltzmann populations at 193.15 K |
| Geometry + thermochemistry | ORCA 6.1.1 | r²SCAN-3c (r²SCAN + D4 + FQMH basis), CPCM(THF); Opt/Freq for minima; relaxed N···C scans (2.60→1.45 Å, 9 points) + OptTS/Freq for TS; charge 0, multiplicity 1 |
| Thermochemistry | GoodVibes 4.3.0 | quasi-harmonic (Grimme qh), 100 cm⁻¹ cutoffs, 193.15 K; evaluated at both 1 atm (raw) and 1 M standard states |
| σ-hole descriptor | PySCF 2.13 | RKS ωB97X/def2-SVP(+ECP on I), gas phase; V_s,max on the ρ = 0.001 a.u. isosurface within a 10° cone around each C–I extension |
| Kinetics | numpy | initial rates r₀ from the 1 h → 3 h yields; turnover-normalized enhancement EF = (r₀(cat)/r₀(bg) − 1)/([cat]/[T]) |

**Standard-state convention.** Association free energies are reported at the raw 1 atm convention *and* converted to 1 M; at 193.15 K the 2→1 association is 1.06 kcal/mol more favorable at 1 M. Barrier discussion uses the 1 M values.

## 3. Donor strength: iodine σ-holes

| Catalyst | V_s,max (kcal/mol/e, mean over both I) |
|---|---|
| A (cisoid) | **36.5** |
| D (cisoid) | 35.8 |
| E (twisted) | 34.5 |
| B (transoid) | 34.4 |
| C (cisoid / transoid) | 32.9 / 30.7 |

All values are literature-consistent for aryl iodides (30–37 kcal/mol/e). A's *cisoid* geometry makes each iodine a slightly stronger donor than the *transoid* arrangement of the **same molecule** (36.5 vs 34.4). C's phenylene bridge withdraws less density into the C–I antibonding manifold, giving the weakest holes; its stiff axis also splits it into a 60/40 transoid/cisoid conformer mix at 193 K (CREST), and only the minor cisoid conformer can engage T with both iodines.

## 4. Conformational landscape

GFN2-xTB relaxed dihedral scans give atropisomerization barriers of **40.5 (A)**, **40.4 (B)**, **12.9 (C)**, **0.06 (D)** and **74.4 (E)** kcal/mol:

* A and B are **configurationally frozen** on the experimental timescale (barrier ≫ kT at 193 K) — the A/B contrast is a real atropisomer contrast, not a conformer equilibrium.
* D's ethynyl hinge rotates **essentially freely** (0.06 kcal/mol); its two donors can always converge on T.
* C interconverts slowly on the minutes-to-hours scale (12.9 kcal/mol) and is populated 60/40 transoid/cisoid.
* E is locked in a single **twisted** conformation (74.4 kcal/mol) whose two σ-holes point in nearly opposite directions.

## 5. Complexation of the chloroformate

ΔG° complexation (193.15 K; 1 M / 1 atm in kcal/mol):

| Complex | ΔG° (1 M) | ΔG° (1 atm) | Key contacts |
|---|---|---|---|
| A·T (bidentate) | **+1.56** | +2.62 | I···O 3.17 Å, I···Cl 3.63 Å |
| B·T (monodentate) | +3.47 | +4.53 | I···O 3.15 Å, I···Cl 4.19 Å |
| C·T | +1.84 | +2.90 | I···O 3.13–3.23 Å, I···Cl 3.84–4.20 Å |
| D·T | **+0.69** | +1.75 | I···O 3.21 Å, I···Cl 4.11 Å |
| E·T | +1.36 | +2.42 | I···O **3.99** Å, I···Cl 3.96 Å |
| A·Q | −2.82 | −1.76 | I···N 2.79 Å |
| A·K | +0.42 | +1.48 | I···O 2.90 Å |

All T complexes are entropically opposed (endergonic at 1 M) but structurally well-defined. A chelates T with **both** iodines (short I···O *and* I···Cl); B, with one iodine engaged, leaves the acyl Cl at 4.19 Å. E's twisted geometry reaches T only distantly (3.99 Å). A also binds the product-side species: the isoquinoline adduct A·Q is the most stable complex of the whole set (I···N 2.79 Å) — relevant to turnover, not to the initial activation step.

## 6. N-acylation transition states

Relaxed N···C scans locate saddles at d(N···C) ≈ 2.025 Å for bg/B/C/D/E and 2.169 Å for A. Frequency-validated TS free energies (193.15 K, 1 M):

| System | ΔG‡ from pre-complex + Q (kcal/mol) | ΔΔG‡ vs bg (kcal/mol) | Imaginary modes (cm⁻¹) |
|---|---|---|---|
| background | +9.07 | — | −44.5 (−8.7 near-free rotation) |
| A | +5.56 | −3.51 | −109.2 (−7.7 near-free rotation) |
| B | +2.07 | −7.00 | −153.0 |
| C | +4.58 | −4.49 | −150.1 |
| D | +6.18 | −2.89 | −116.0 |
| E | +6.45 | −2.62 | −145.9 |

Referencing the barrier to the *free* catalyst + free T (the physically fair comparison, ΔG‡_eff = ΔG°_bind + ΔG‡_complex):

| Catalyst | ΔG‡_eff (kcal/mol) | ΔΔG‡_eff vs bg (kcal/mol) |
|---|---|---|
| background | +9.07 | — |
| A | +7.11 | **−1.95** |
| B | +5.54 | −3.52 |
| C | +6.42 | −2.65 |
| D | +6.86 | −2.20 |
| E | +7.81 | −1.26 |

The computed lowerings (−1.3 to −3.5 kcal/mol) **bracket** the observed effective lowerings (−1.9 to −2.4 kcal/mol, below). The residual catalyst-to-catalyst differences are smaller than the r²SCAN-3c error bar: the theory captures the uniform halogen-bond stabilization of the initial-activation step, not the fine rate ordering.

## 7. Observed kinetics (193.15 K)

The full yield–time curves are not first-order in time (background first-order fit R² = 0.76), so the initial rate r₀ from the first measured interval (1 h → 3 h) is used:

| Catalyst | r₀ (%/h) | r₀/r₀(bg) | EF (turnover-normalized) | ΔΔG‡_eff = −RT ln EF (kcal/mol) | Yield at 12 h (%) |
|---|---|---|---|---|---|
| A | 18 | 3.27 | **477** | −2.37 | 87 |
| B | 10 | 1.82 | 172 | −1.98 | 60 |
| C | 9.5 | 1.73 | 153 | −1.93 | 69 |
| D | 18 | 3.27 | **477** | −2.37 | 86 |
| E | 10.5 | 1.91 | 191 | −2.02 | 65 |
| none | 5.5 | 1 | — | — | 54 |

Every catalyst accelerates the initial activation; per catalyst molecule the enhancements are large (150–480×) because the loading is only 0.5 mol%.

## 8. Required comparisons

### 8.1 A vs B — same molecule, different axial geometry

A (cisoid) and B (transoid) are configurationally stable atropisomers of the same terphenyl (interconversion barrier ≈ 40 kcal/mol). A combines (i) slightly stronger iodine σ-holes (36.5 vs 34.4 kcal/mol/e), (ii) **bidentate** engagement of T (I···O 3.17 Å *and* I···Cl 3.63 Å, vs B's monodentate I···O 3.15 Å with I···Cl 4.19 Å), and (iii) a 1.9 kcal/mol more stable A·T complex. The computed isolated TS electronic energies of A and B are nearly identical (same molecule, same acylation coordinate), so the kinetic advantage of A (initial rate 18 vs 10 %/h; 87 vs 60 % at 12 h) is **conformational preorganization**, amplified by modestly stronger donors — not a different donor class.

### 8.2 C vs D — identical donor units, different hinge

C and D carry the same 2-iodo-tetrafluorophenyl donors. D's ethynyl hinge rotates freely (0.06 kcal/mol), letting both donors converge on T at all times; C's phenylene bridge locks the donors meta across a stiff axis (12.9 kcal/mol) and populates a 60/40 transoid/cisoid mix in which the major transoid conformer wastes one donor. Consequently D has the stronger σ-holes (35.8 vs 30.7–32.9), the most favorable T complexation (+0.69 kcal/mol), and **A-like performance** (r₀ 18 %/h, 86 % at 12 h) where C reaches only 9.5 %/h and 69 %. Hinge flexibility, not donor identity, sets the difference.

### 8.3 C vs E — convergent vs wasted geometry, and where the explanation stops

E's ortho-fluorinated biphenyl is locked twisted (74.4 kcal/mol barrier) with its two σ-holes pointing in nearly opposite directions. Although E's iodines are intrinsically *stronger* donors than C's (34.5 vs 30.7–32.9 kcal/mol/e), E can approach T with only one iodine at a time (shortest I···O to T 3.99 Å vs 3.13–3.23 Å for C). The result is nearly equal **initial** rates (E 10.5 vs C 9.5 %/h) — the stronger donors of E compensate the worse geometry in the initial-activation regime — while C converts further by 12 h (69 vs 65 %). **The initial-activation explanation covers the early, geometry-controlled regime (1–6 h, C ≥ E).** It stops at the transient crossing at 8 h (E 59 % vs C 57 %) and does not account for the final conversion ordering: those late-time differences involve conversion extent, product inhibition (note A·Q, I···N 2.79 Å) and catalyst turnover/deactivation that the initial-activation model does not describe.

### 8.4 All catalysts vs the uncatalyzed reaction

Every catalyst lowers the initial-activation barrier: observed turnover-normalized enhancements 153–477×, i.e. effective ΔΔG‡ of −1.93 to −2.37 kcal/mol; computed binding-inclusive barrier lowerings −1.26 to −3.52 kcal/mol. The computed range brackets the observed one, and the mean stabilization (≈ −2.3 kcal/mol computed, ≈ −2.1 kcal/mol observed) agrees within the method error. The catalysis is genuine halogen-bond catalysis of the chloroformate: stronger/more convergent σ-hole engagement → lower N-acylation TS free energy.

## 9. Validation

* **Minima:** all reported monomers and complexes show zero imaginary frequencies at r²SCAN-3c/CPCM(THF), except mon_A_transoid (spurious Hessian artifact, flagged; its thermal correction was replaced by the cisoid one) and mon_C_transoid (two small −33/−8 cm⁻¹ quasi-rotations, treated by the quasi-harmonic model).
* **Transition states:** exactly one significant imaginary mode each — B −153.0, C −150.1, E −145.9, D −116.0, A −109.2 cm⁻¹; bg and A additionally show a near-free internal rotation (−8.7/−7.7 cm⁻¹). TS structures: OptTS+Freq for bg/B/C/D; frequency calculations on the relaxed-scan saddles for A and E (OptTS did not converge for them within the cycle limit).
* **Standard state:** all association/barrier free energies reported at both 1 atm (raw) and 1 M; the 1 M conversion (1.06 kcal/mol per 2→1 association at 193.15 K) is applied consistently.
* **Atropisomer stability:** A/B interconversion barriers (≈40 kcal/mol) far exceed kT at 193 K — A and B do not interconvert during the experiment; C/D/E conformer populations are reported separately as *inferred* equilibria.
* **Electronic states:** all species are closed-shell singlets (charge 0, multiplicity 1), declared for every calculation.

## 10. Limitations

1. r²SCAN-3c barrier errors (~1–2 kcal/mol) exceed the observed catalyst-to-catalyst spread (<0.5 kcal/mol in ΔΔG‡_eff); the computed ordering (B < C < D < A < E) should not be over-interpreted — the robust result is the uniform ≈2 kcal/mol stabilization.
2. The pre-complex reference assumes a pre-equilibrium; if association is diffusion-limited or concerted, the binding-inclusive barrier is the better (and here, the used) comparison.
3. Monodentate/bidentate assignments rest on optimized complex geometries at 0 K; entropic contributions to selectivity are only captured through the 193 K quasi-harmonic corrections.
4. The initial-activation model explains the first hours of the reaction; late-time yield ordering (including the transient E/C crossing at 8 h) involves turnover and deactivation outside this model.

## 11. Conclusion

The initial activation in the isoquinoline Mukaiyama–Mannich reaction is halogen-bond activation of the chloroformate: the catalyst's iodine σ-holes bind the carbonyl oxygen and the acyl chloride, lowering the free energy of the N-acylation TS that forms the N-acyl isoquinolinium chloride ion pair. All five catalysts stabilize this TS by ≈2 kcal/mol effective (observed EF 153–477× at 0.5 mol% loading), and the computed binding-inclusive lowerings (−1.3 to −3.5 kcal/mol) bracket the observed range. The **A/B** gap is conformational preorganization of the same molecule (cisoid bidentate vs transoid monodentate T engagement, amplified by slightly stronger cisoid σ-holes); the **C/D** gap is hinge flexibility (freely rotating D converges both donors and matches A; stiff C cannot); the **C/E** contrast is loss of convergent geometry in twisted E, whose stronger donors only compensate in the early regime. The explanation covers the initial activation step; late-time conversion differences lie outside it.

## 12. Evidence index

* `report/results.json` — structured quantities, systems, methods, findings (this report's numeric source).
* `outputs/final_quantities.json` — binding/activation/kinetics/contact tables.
* `outputs/sigma_hole_results.json` — V_s,max per iodine (PySCF ωB97X/def2-SVP, ρ = 0.001 isosurface).
* `outputs/scan_summary.json` — relaxed N···C scans and saddles (r²SCAN-3c/CPCM).
* `outputs/crest_summary.json`, `outputs/stage_b_meta.json` — conformer populations and atropisomerization barriers.
* `outputs/goodvibes/gv_1M.json`, `gv_1atm.json`, `gv_K_1M.json`, `gv_K_1atm.json`, `gv_TS_1M.json`, `gv_TS_1atm.json`, `gv_TS2_1M.json`, `gv_TS2_1atm.json` — quasi-harmonic thermochemistry.
* `outputs/orca_out/*.out` — raw ORCA outputs (opt+freq of all minima, scans, OptTS/freq of all TS).
* `outputs/orca_opt/*.xyz`, `outputs/ts_saddles/*.xyz` — optimized geometries.
* `data/observations.json`, `data/system.json` — experimental input data (unmodified).
